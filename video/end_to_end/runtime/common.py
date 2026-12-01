import contextlib, fcntl, hashlib, json, os, re, shutil
from pathlib import Path

PACKAGE=Path(__file__).resolve().parents[1]
DIMS=[f'V{i}' for i in range(1,8)]
ASPECTS=['task_content','identity_continuity','temporal_visual_quality','physical_interaction','motion_quality','expressiveness','aesthetics']

def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def canonical(d):return json.dumps(d,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def digest_text(s):return hashlib.sha256(s.encode()).hexdigest()
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def observer_model():
    value=os.environ.get('EVAL_OBSERVER_MODEL','').strip()
    if not value:raise ValueError('Set EVAL_OBSERVER_MODEL')
    return value

def scorer_model():
    value=os.environ.get('EVAL_SCORER_MODEL','').strip()
    if not value:raise ValueError('Set EVAL_SCORER_MODEL')
    return value
def dump(p,d):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_name(p.name+'.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');tmp.replace(p)
def freeze(p,d):
    if Path(p).exists():
        if read(p)!=d:raise ValueError(f'Frozen input differs: {p}; use a new run directory')
    else:dump(p,d)
def check_stop(run):
    if (Path(run)/'STOP_REQUESTS').exists():raise RuntimeError('STOP_REQUESTS: no new request or preparation started')
def policy_hashes():
    names=['rubric.md','observer.txt','scorer.txt','contract_compiler.txt']
    return {n:sha(PACKAGE/'protocols/base'/n) for n in names}

@contextlib.contextmanager
def run_lock(run):
    run=Path(run).resolve();run.mkdir(parents=True,exist_ok=True)
    with (run/'RUN.lock').open('a') as f:
        try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise RuntimeError('Another process owns this run directory')
        try:yield run
        finally:fcntl.flock(f,fcntl.LOCK_UN)

def resolve(path,base,cache):
    """Copy a local input into the run's frozen source cache."""
    source=Path(path)
    source=source if source.is_absolute() else Path(base)/source
    source=source.resolve()
    if not source.is_file():raise FileNotFoundError(source)
    cache=Path(cache);cache.mkdir(parents=True,exist_ok=True)
    target=cache/(digest_text(str(source))[:24]+(source.suffix or '.bin'))
    source_sha=sha(source)
    if target.exists() and sha(target)!=source_sha:raise ValueError('Source changed since cached: '+str(source))
    if not target.exists():shutil.copy2(source,target)
    got=sha(target)
    freeze(target.with_name(target.name+'.source.json'),{'path':str(source),'sha256':got})
    return target

def load_manifest(path,run):
    path=Path(path).resolve();d=read(path)
    cases=d['cases'];seen=set();items=[]
    if not cases:raise ValueError('Manifest contains no cases')
    for c in cases:
        cid=c.get('id','')
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,95}',cid) or cid in seen:raise ValueError('Invalid or duplicate case ID')
        seen.add(cid)
        if bool(c.get('prompt'))==bool(c.get('prompt_path')):raise ValueError('Provide exactly one of prompt/prompt_path')
        if not c.get('video_path'):raise ValueError('Missing video_path: '+cid)
        prompt=c.get('prompt')
        if prompt is None:prompt=resolve(c['prompt_path'],path.parent,Path(run)/'source_cache').read_text(encoding='utf-8')
        if not isinstance(prompt,str) or not prompt.strip():raise ValueError('Empty prompt')
        items.append({**c,'prompt':prompt,'prompt_sha256':digest_text(prompt)})
    freeze(Path(run)/'INPUTS.json',{'cases':items,'protocols':policy_hashes(),'scope':'Video-only V1–V7; I/V reference scoring is a separate pass; audio and engineering delivery excluded'})
    return items,path.parent

def validate_contract(d,prompt):
    if d.get('prompt',prompt)!=prompt:raise ValueError('Contract prompt differs')
    groups=d.get('core_groups');assert isinstance(groups,list) and groups,'Missing source-only core groups'
    ids=[]
    for g in groups:
        assert isinstance(g.get('source_quote'),str) and g['source_quote'] and g['source_quote'] in prompt,'Core quote must be exact source text'
        assert g.get('importance')=='core';ids.append(g['id'])
    assert len(ids)==len(set(ids));assert d.get('support_policy') and isinstance(d.get('outside_scope'),list)
    return d

def validate_observer(d,cid):
    assert d['case_id'].upper()==cid.upper();d['case_id']=cid
    claims=d['claims'];ids=[x['id'] for x in claims]
    assert len(ids)==len(set(ids)) and claims
    assert {x['aspect'] for x in d['coverage']}==set(ASPECTS) and len(d['coverage'])==7
    for x in claims:
        assert 'score' not in x and x['aspect'] in ASPECTS
        assert x['type'] in ('direct_observation','interpretation') and x['confidence'] in ('high','medium','low')
        assert isinstance(x['observation'],str) and x['observation']
    return d

def validate_score(d,cid,observer,views,metadata):
    assert d['case_id']==cid and len(d['ratings'])==7 and {x['dimension'] for x in d['ratings']}==set(DIMS)
    allowed={'video_observer_report':{x['id'] for x in observer['claims']},'scorer_images':{x['id'] for x in views},'metadata':set(metadata)}
    for x in d['ratings']:
        assert x['status'] in ('scored','not_applicable','not_evaluable') and x['confidence'] in ('high','medium','low')
        if x['status']=='scored':assert type(x['score']) is int and 1<=x['score']<=5 and x['score'] in x['plausible_scores'] and x['evidence']
        else:assert x['score'] is None
        for e in x['evidence']:assert e['source'] in allowed and set(e['ids'])<=allowed[e['source']]
    assert d['human_validated'] is False
    return d
