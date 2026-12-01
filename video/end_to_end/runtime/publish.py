import collections,csv,html,json,shutil,statistics
from pathlib import Path
from urllib.parse import quote
from .common import *
from .validate import validate_observer_report, validate_base_score

NAMES={'V1':'Instruction Following','V2':'Temporal Consistency','V3':'Visual Quality','V4':'Physical Plausibility','V5':'Motion Naturalness','V6':'Expressiveness','V7':'Aesthetic Quality'}
CONF={'high':'High','medium':'Medium','low':'Low'}
def esc(x):return html.escape(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False,indent=2))
def uri(p):return quote(str(p),safe='/')
def label(x):return str(x['score']) if x['status']=='scored' else ('NE' if x['status']=='not_evaluable' else 'NA')
def mean(r):
    scores=[x['score'] for x in r['ratings'] if x['status']=='scored']
    return statistics.mean(scores) if len(scores)==7 else None
def num(x):return f'{x:.2f}' if x is not None else '—'

def publish(run):
    run=Path(run);inputs=read(run/'INPUTS.json');allcases=inputs['cases'];completed=[];pending=[]
    for c in allcases:
        cid=c['id'];pp=run/'prepared'/f'{cid}.json';sp=run/'scorer'/cid/'result.json';op=run/'observer'/cid/'result.json'
        if not (pp.exists() and sp.exists() and op.exists()):pending.append(cid);continue
        p=read(pp);r=read(sp);o=read(op)
        contract=read(run/p['contract'])
        validate_observer_report(o,p['alias'],contract['prompt'],p['metadata']['duration_seconds'])
        validate_base_score(r,p['alias'],o,p['views'],p['metadata'],contract)
        for v in p['views']:assert sha(run/v['path'])==v['sha256']
        assert sha(run/p['video_path'])==p['video_sha256']
        completed.append({'input':c,'prepared':p,'result':r,'observer':o,'dimension_mean':mean(r)})
    rates=[r for c in completed for r in c['result']['ratings']];counts=collections.Counter(r['status'] for r in rates)
    stats={}
    for d in DIMS:
        rr=[r for r in rates if r['dimension']==d];values=[r['score'] for r in rr if r['status']=='scored'];ss=collections.Counter(r['status'] for r in rr)
        stats[d]={'mean':statistics.mean(values) if values else None,'n':len(values),'NE':ss['not_evaluable'],'NA':ss['not_applicable'],'min':min(values) if values else None,'max':max(values) if values else None}
    metrics={'requested_cases':len(allcases),'completed_cases':len(completed),'pending_or_error':pending,'status_counts':dict(counts),'dimensions':stats,'confidence':dict(collections.Counter(r['confidence'] for r in rates)),'case_means':{c['input']['id']:c['dimension_mean'] for c in completed}}
    dump(run/'metrics.json',metrics);dump(run/'dashboard.json',{'cases':completed,'metrics':metrics})
    usage=[]
    for group in ['contract_compilation','observer','scorer']:
        for p in sorted((run/group).glob('*/response_*.json')):
            r=read(p);usage.append({'stage':group,'case_or_prompt_id':p.parent.name,'path':str(p.relative_to(run)),'model':r.get('model'),'usage':r.get('usage'),'run':r.get('_run')})
    dump(run/'usage.json',usage)
    for p in (PACKAGE/'protocols').rglob('*'):
        if not p.is_file():continue
        target=run/'protocols'/p.relative_to(PACKAGE/'protocols');target.parent.mkdir(parents=True,exist_ok=True)
        if target.exists():assert sha(target)==sha(p)
        else:shutil.copy2(p,target)
    parts=['<h1>End-to-End Evaluation Results</h1><p class="muted">Video observation → Seven-dimension scoring</p>',
    '<nav><a href="REPORT.md">Report</a><a href="protocols/base/rubric.md">Rubric</a><a href="usage.json">Actual usage</a><a href="scores.csv">Scores CSV</a></nav>',
    f'<div class="card">Completed {len(completed)} / {len(allcases)} videos · Numeric ratings {counts["scored"]} · NE {counts["not_evaluable"]} · NA {counts["not_applicable"]}<p>The seven-dimension mean equally weights all seven valid scores, without confidence weighting. Audio and exact correspondence to an unprovided reference are outside this evaluation scope.</p></div>',
    '<div class="scroll"><table><thead><tr><th>Case</th><th>Seven-dimension mean</th>'+''.join(f'<th>{d}<br>{NAMES[d]}</th>' for d in DIMS)+'</tr></thead><tbody>']
    for c in completed:
        cid=c['input']['id'];rr={r['dimension']:r for r in c['result']['ratings']}
        parts.append(f'<tr><td><a href="#{cid}">{esc(c["prepared"]["name"])}</a></td><td><strong>{num(c["dimension_mean"])}</strong></td>'+''.join(f'<td>{label(rr[d])}<span class="conf">Confidence {CONF[rr[d]["confidence"]]}</span></td>' for d in DIMS)+'</tr>')
    for cid in pending:parts.append(f'<tr><td>{esc(cid)}</td><td colspan="8">Incomplete or failed; unscored. See STATUS.json</td></tr>')
    parts.append('</tbody></table></div><h2>Dimension statistics</h2><table><tr><th>Dimension</th><th>Mean</th><th>Scored count</th><th>NE/NA</th></tr>')
    for d,s in stats.items():parts.append(f'<tr><td>{d} {NAMES[d]}</td><td>{num(s["mean"])}</td><td>{s["n"]}</td><td>{s["NE"]}/{s["NA"]}</td></tr>')
    parts.append('</table>')
    # All labels are for grouping/display; they are never sent to either judge.
    keys=sorted({k for c in completed for k in c['input'].get('labels',{})})
    for key in keys:
        parts.append(f'<h2>By {esc(key)} group</h2><div class="scroll"><table><tr><th>Group</th><th>Case count</th>'+''.join('<th>'+d+'</th>' for d in DIMS)+'</tr>')
        groups=collections.defaultdict(list)
        for c in completed:groups[str(c['input'].get('labels',{}).get(key,'Unlabeled'))].append(c)
        for value,cs in sorted(groups.items()):
            cells=[]
            for d in DIMS:
                rr=[r for c in cs for r in c['result']['ratings'] if r['dimension']==d and r['status']=='scored'];cells.append(f'<td>{num(statistics.mean(r["score"] for r in rr) if rr else None)} (n={len(rr)})</td>')
            parts.append(f'<tr><td>{esc(value)}</td><td>{len(cs)}</td>'+''.join(cells)+'</tr>')
        parts.append('</table></div>')
    for c in completed:
        p=c['prepared'];cid=p['id'];ob=c['observer'];claims={x['id']:x for x in ob['claims']};views={x['id']:x for x in p['views']}
        parts.append(f'<section id="{cid}"><h2>{esc(p["name"])}</h2><p class="pill">Seven-dimension mean {num(c["dimension_mean"])} / 5</p><video controls preload="metadata" src="{uri(p["video_path"])}"></video><details><summary>Source Prompt and frozen contract</summary><pre>{esc(read(run/p["contract"]))}</pre></details><details><summary>Video observation report</summary><pre>{esc(ob)}</pre></details><div class="grid">')
        for r in c['result']['ratings']:
            parts.append(f'<div><h3>{r["dimension"]} {NAMES[r["dimension"]]}</h3><span class="pill score">{label(r)}</span> Confidence {CONF[r["confidence"]]} · Plausible scores {esc(r["plausible_scores"])}<p>{esc(r["reason"])}</p><p class="muted">Uncertainty: {esc(r["uncertainty"])}</p><details><summary>Evidence used</summary>')
            for e in r['evidence']:
                if e['source']=='video_observer_report':
                    for claim in e['ids']:parts.append(f'<div class="claim"><strong>Observation {esc(claim)}</strong><pre>{esc(claims[claim])}</pre></div>')
                elif e['source']=='scorer_images':
                    for vid in e['ids']:parts.append(f'<p>{esc(vid)} · {esc(views[vid]["timestamps"])} s</p><a href="{uri(views[vid]["path"])}"><img class="evidence-img" loading="lazy" src="{uri(views[vid]["path"])}" alt="{cid} {esc(vid)}"></a>')
                else:parts.append('<pre>'+esc({k:p['metadata'][k] for k in e['ids']})+'</pre>')
            parts.append('</details></div>')
        parts.append('</div><details><summary>Raw scoring result and information conflicts</summary><pre>'+esc(c['result'])+'</pre></details></section>')
    template=(PACKAGE/'runtime/template.html').read_text();(run/'index.html').write_text(template.replace('<!--CONTENT-->','\n'.join(parts)),encoding='utf-8')
    with (run/'scores.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['id','name','seven_dimension_mean',*DIMS])
        for c in completed:w.writerow([c['input']['id'],c['prepared']['name'],num(c['dimension_mean']),*[label(next(r for r in c['result']['ratings'] if r['dimension']==d)) for d in DIMS]])
    report=f'# End-to-End Evaluation Results\n\nCompleted {len(completed)}/{len(allcases)} cases, numeric ratings {counts["scored"]} ratings, NE={counts["not_evaluable"]}, NA={counts["not_applicable"]}. Pending: {", ".join(pending) or "None"}.\n\nThe source-text contract is frozen before video observation; the observer provides evidence and the scorer rates seven dimensions.\n\n| Dimension | Mean | Scored count | NE | NA |\n| --- | ---: | ---: | ---: | ---: |\n'
    report+=''.join(f'| {d} {NAMES[d]} | {num(s["mean"])} | {s["n"]} | {s["NE"]} | {s["NA"]} |\n' for d,s in stats.items())
    report+='\nConfidence: '+json.dumps(metrics['confidence'],ensure_ascii=False)+'. See index.html for per-case rationales, evidence, and information conflicts.\n'
    (run/'REPORT.md').write_text(report,encoding='utf-8');return metrics
