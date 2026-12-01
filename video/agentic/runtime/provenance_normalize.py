"""Deterministic provenance adaptation; never changes scores or observations.

An elided quotation may contain multiple verbatim ordered source spans. R
subrecords can rely on the already cited dimension-level reference context;
this does not synthesize a more precise correspondence or add frame citations.
"""
import copy,re,collections

def quote_spans(quote,source):
    quoted=re.findall(r'“([^”]+)”',quote)
    if quoted:
        outside=re.sub(r'“[^”]+”','',quote)
        if not outside.strip(' 及和与、，,；;。\n\t'):
            quote='……'.join(quoted)
    if quote.strip() in source and quote.strip():
        start=source.index(quote.strip());return [(start,start+len(quote.strip()))]
    trimmed=quote.strip(' \t\n。；;，,')
    if len(trimmed)>=5 and trimmed in source:
        start=source.index(trimmed);return [(start,start+len(trimmed))]
    pieces=[s.strip(' \t\n。；;，,') for s in re.split(r'…+|\.{3,}|[；;\n]',quote)]
    pieces=[p for p in pieces if p]
    if len(pieces)<2 or any(len(p)<4 for p in pieces):return None
    spans=[];pos=0
    for p in pieces:
        start=source.find(p,pos)
        if start<0:return None
        spans.append((start,start+len(p)));pos=start+len(p)
    return spans

def normalize_quotes(j,payload):
    result=copy.deepcopy(j);changes=[];source=payload['user_prompt']
    fields=[('q3_profile.style_anchor.prompt_quote',result['q3_profile']['style_anchor'])]
    # L1 uses frozen requirement IDs rather than repeating Prompt quotes.
    for path,obj in fields:
        old=obj['prompt_quote'];spans=quote_spans(old,source)
        if spans and old.strip() not in source:
            new=source[spans[0][0]:spans[-1][1]];obj['prompt_quote']=new
            changes.append({'path':path,'original':old,'canonical_source_span':new,'verbatim_fragment_offsets':spans,
                            'reason':'Every elided fragment appears verbatim in original Prompt in order. Store the containing original source span; no score or observation change.'})
    return result,changes

def partition_reference_projection_errors(errors,j,table):
    retained=[];notes=[]
    eligible={}
    for d in ['R1','R2','R3','R4','R5','R6','R7']:
        v=j['dimensions'][d]
        main_roles={table[x]['role'] for x in v['evidence_ids'] if x in table}
        missing=[]
        if main_roles>={'REF','OUTPUT'}:
            for kind,items in [('subdimension',v['subdimension_checks']),('preservation',v.get('preservation_checks',[]))]:
                for i,item in enumerate(items):
                    ids=item['evidence_ids'];roles={table[x]['role'] for x in ids if x in table}
                    checked=(item.get('status') not in ['unknown','not_applicable']) if kind=='subdimension' else item.get('outcome') in ['preserved','deviation']
                    if checked and 'OUTPUT' in roles and 'REF' not in roles and all(x in table for x in ids):
                        missing.append({'record_kind':kind,'record_index':i,'output_ids':ids,
                          'dimension_reference_context':[x for x in v['evidence_ids'] if table[x]['role']=='REF']})
        eligible[d]=missing
    counts=collections.Counter(errors)
    for error in errors:
        d=error.split(':')[0]
        expected={f'{d}: subdimension finding requires REF + OUTPUT':'subdimension',
                  f'{d}: preservation finding requires actual REF + OUTPUT':'preservation'}
        kind=expected.get(error)
        candidates=[r for r in eligible.get(d,[]) if r['record_kind']==kind]
        if kind and len(candidates)==counts[error]:
            notes.append({'error':error,'classification':'shared_reference_context',
              'records':candidates,'note':'Dimension-level REF+OUTPUT remains directly cited; the subrecord uses that broad reference context. No new per-subrecord correspondence is asserted and no citation or score is altered.'})
        else:retained.append(error)
    return retained,notes
