"""Local interview records. Run from the project root."""
import argparse, csv, datetime, json, os, re, sys, tempfile
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
CAT = json.loads((PACKAGE/'references/questions.json').read_text())
D = {f'D{i:02}' for i in range(1,9)}
Q = {f'Q{i:02}.{j:02}' for i,n in enumerate([4,5,4,2,6,3,6,5],1) for j in range(1,n+1)}

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def fresh(key, demo):
    a = dict(id=key,schema_version=1,scope='Pending',environments=[],exclusions=[],
             language='en',updated_at=now(),domains=dict.fromkeys(sorted(D),'pending'),
             next_question_id='D01',status='active')
    s = dict(assessment=a,assets=[],dependencies=[],uses=[],actions=[],history=[])
    if demo:
        a.update(scope='Synthetic personnel API',environments=['lab'],updated_at='2026-01-01T00:00:00+00:00',next_question_id='D04')
        for i in ['D01','D02','D03']:
            a['domains'][i]='reviewed'
        for k,t,r in [('api','app','QSE_CANDIDATE'),('idp','vendor','VENDOR_REVIEW'),('vpn','network','CONFIG_REVIEW')]:
            s['assets'].append(dict(asset_id=k,name=k,environment='lab',category=t,owner_team=t,
                source_refs=['demo-2026-01-01'],scope_status='in',exclusion_reason='',criticality='pending',
                routes=[r],review_status='partial',priority='pending'))
        s['assets'][0].update(repository='tools-evaluations/quantum_safe/ibm/explorer/python',revision='demo',language='Python',compatibility='confirm support')
        for k,p in [('idp','issuance'),('vpn','transport')]:
            s['dependencies'].append(dict(from_id='api',to_id=k,purpose=p,operator=k,evidence_ref='demo'))
        for k,p,v,e in [('api','verification','RSA PKCS#1 v1.5 with SHA-256','verified'),('idp','signing','RSA','declared'),('vpn','key exchange',None,'unknown')]:
            s['uses'].append(dict(use_id=k,asset_id=k,purpose=p,answers=[dict(question_id='Q03.01',value=v,
                evidence_status=e,source_ref='tools-evaluations/quantum_safe/ibm/explorer/python/signature.py' if k=='api' else 'demo-interview',
                observed_at='2026-01-01',reviewed=k=='api',reason='synthetic example')]))
        s['actions']=[dict(action_id='A1',asset_id='vpn',gap='Q03.01',next_step='Request redacted profile',owner_team='network',status='open')]
    return s

def unique(rows, field):
    ids=[x[field] for x in rows]
    check(all(ids) and len(ids)==len(set(ids)),field+' duplicate or empty')
    return set(ids)

def validate(s,key):
    check(unique(CAT,'id')==D|Q,'incomplete catalog')
    a=s['assessment']
    check(a['id']==key and a['schema_version']==1 and set(a['domains'])==D,'ID, schema or domains')
    check(a['status'] in ['active','paused','complete'] and a['language'] in ['es','en'],'status/language')
    check(a['next_question_id'] in D|Q|{None},'next_question_id')
    for d,v in a['domains'].items():
        check(v in ['reviewed','pending'] or (v=='excluded' and a.get('reasons',{}).get(d)),d)
    ids=unique(s['assets'],'asset_id')
    unique(s['uses'],'use_id')
    unique(s['actions'],'action_id')
    for x in s['assets']:
        k=x['asset_id']
        check(x['environment'] in a['environments'] and x['review_status'] in ['pending','partial','complete'],k)
        check(x['scope_status']=='in' or (x['scope_status']=='excluded' and x.get('exclusion_reason')),k+' exclusion')
        check(set(x['routes'])<={'QSE_CANDIDATE','CONFIG_REVIEW','VENDOR_REVIEW','MANUAL_REVIEW'},k+' routes')
    for x in s['dependencies']:
        check({x['from_id'],x['to_id']}<=ids,'dependency missing asset')
    for x in s['actions']:
        check(x.get('asset_id') in ids or x.get('domain_id') in D,'action missing target')
        check(x['status'] in ['open','closed'],'action status')
    for u in s['uses']:
        k=u['asset_id']
        check(k in ids and unique(u['answers'],'question_id')<=Q,'use '+k)
        for b in u['answers']:
            q=b['question_id']
            e=b['evidence_status']
            check(e in ['verified','declared','unknown','conflicting','not_applicable'],q+' status')
            if e=='verified':
                check(b.get('source_ref') and b.get('observed_at') and b.get('reviewed') is True and b.get('value') is not None,q+' evidence')
                datetime.date.fromisoformat(b['observed_at'])
            if e=='not_applicable':
                check(b.get('reason'),q+' reason')
            if e=='unknown':
                check(b['value'] is None,q+' value')
            if e=='conflicting':
                check(isinstance(b.get('source_ref'),list) and len(set(b['source_ref']))>=2,q+' sources')
            if e in ['unknown','conflicting']:
                check(any(t.get('asset_id')==k and t['status']=='open' and q in t['gap'] for t in s['actions']),q+' open action required')

def ratio(n,d):
    return f'{n}/{d} ({100*n/d:.1f} %)' if d else 'N/A'

def report(s):
    a=s['assessment']
    assets={x['asset_id']:x for x in s['assets'] if x['scope_status']=='in'}
    rows=[]
    done=set()
    incomplete=set()
    for u in s['uses']:
        k=u['asset_id']
        if k not in assets:
            continue
        ans={b['question_id']:b for b in u['answers']}
        done.add(k)
        if set(ans)!=Q:
            incomplete.add(k)
        for q in sorted(Q):
            rows.append(dict(asset_id=k,use_id=u['use_id'],purpose=u['purpose'],**ans.get(q,dict(question_id=q,evidence_status='pending'))))
    n=sum(assets[k]['review_status']=='complete' for k in done-incomplete)
    metrics='Interview '+ratio(n,len(assets))+' · Evidence '+ratio(sum(b['evidence_status']=='verified' for b in rows),sum(b['evidence_status']!='not_applicable' for b in rows))
    detail=[]
    for title,values in [('Pending domains',[d for d,v in a['domains'].items() if v=='pending']),
                         ('Missing owner',[k for k,x in assets.items() if not x.get('owner_team')]),
                         ('Missing source',[k for k,x in assets.items() if not x.get('source_refs')]),
                         ('Exclusions',a['exclusions']+[x['asset_id']+' '+x['exclusion_reason'] for x in s['assets'] if x['scope_status']=='excluded']),
                         ('Dependencies',[x['from_id']+' → '+x['to_id'] for x in s['dependencies']]),
                         ('Review',[k+' '+','.join(x['routes']) for k,x in assets.items()])]:
        detail.append('**'+title+'** '+(', '.join(values) or '—'))
    template=(PACKAGE/'templates/summary.md').read_text()
    return template.format(scope=a['scope'],updated_at=a['updated_at'],metrics=metrics,detail='\n\n'.join(detail)),rows

def atomic(path,writer):
    with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,encoding='utf8',newline='',delete=False) as f:
        try:
            writer(f)
        except Exception:
            os.unlink(f.name)
            raise
    os.replace(f.name,path)

def cell(v):
    t='' if v is None else str(v)
    return "'"+t if t.lstrip().startswith(('=','+','-','@')) else t

def export(s,p):
    summary,rows=report(s)
    scope = []
    for asset in s['assets']:
        if asset['scope_status'] != 'in':
            continue
        key = asset['asset_id']
        dependencies = sorted({d['to_id'] for d in s['dependencies'] if d['from_id'] == key})
        actions = sorted(t['action_id'] for t in s['actions']
                         if t.get('asset_id') == key and t['status'] == 'open')
        scope.append(dict(asset, dependencies=' | '.join(dependencies),
                          open_actions=' | '.join(actions)))
    qse = [x for x in scope if 'QSE_CANDIDATE' in x['routes']]
    for name,fields,data in [
        ('assets','asset_id name environment category owner_team source_refs scope_status exclusion_reason criticality routes review_status priority rationale',s['assets']),
        ('crypto-inventory','asset_id use_id purpose question_id value unit evidence_status source_ref observed_at reason',rows),
        ('qscm-scope','asset_id environment category owner_team source_refs dependencies open_actions criticality priority rationale routes review_status',scope),
        ('qse-scope','asset_id repository revision language compatibility',qse),
        ('follow-ups','action_id asset_id domain_id gap next_step owner_team due_date status',s['actions'])]:
        def write(f):
            w=csv.writer(f,lineterminator="\n")
            w.writerow(fields.split())
            for x in data:
                w.writerow([cell(x.get(k,'pending' if name=='qse-scope' else '')) for k in fields.split()])
        atomic(p/(name+'.csv'),write)
    atomic(p/'summary.md',lambda f:f.write(summary))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=['init','resume','save','export','validate'])
    parser.add_argument('id')
    parser.add_argument('--demo',action='store_true')
    args=parser.parse_args()
    key=args.id
    check(re.fullmatch('[a-zA-Z0-9_-]+',key),'Invalid ID')
    p=Path('assessments')/key
    path=p/'state.json'
    check(not any(x.is_symlink() for x in [p.parent,p,path]),'symlink prohibited')
    if args.command=='init':
        s=fresh(key,args.demo)
        validate(s,key)
        p.mkdir(parents=True,exist_ok=False)
    else:
        s=json.loads(path.read_text(encoding='utf8'))
        if args.command=='save':
            new=json.load(sys.stdin)
            check(new['assessment']['updated_at']==s['assessment']['updated_at'],'reload state before saving')
            s=new
            s['assessment']['updated_at']=now()
        validate(s,key)
    if args.command in ['init','save']:
        atomic(path,lambda f:json.dump(s,f,ensure_ascii=False,indent=2))
    elif args.command=='export':
        export(s,p)
    elif args.command=='resume':
        print(report(s)[0], 'Next',s['assessment']['next_question_id'])
    print('OK',key)

if __name__=='__main__':
    try:
        main()
    except (ValueError,KeyError,TypeError,OSError) as err:
        sys.exit(str(err))
