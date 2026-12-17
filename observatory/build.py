"""Join notes.py with arXiv, Crossref and GitHub metadata. Network needed. Writes systems.json and a dated copy in snapshots/ (never overwritten)."""
import sys,os,json,time,subprocess,datetime,urllib.request,urllib.parse,xml.etree.ElementTree as E
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from notes import S,DOI
A='{http://www.w3.org/2005/Atom}'; X='{http://arxiv.org/schemas/atom}'; tx=lambda e:' '.join(e.text.split()) if e is not None and e.text else None
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-index/1.0'}),timeout=60).read()
ids=[v['arxiv'] for v in S.values() if v['arxiv']]; meta={}
for e in E.fromstring(get('https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(id_list=','.join(ids),max_results=100)))).findall(A+'entry'):
    i,v=e.find(A+'id').text.split('/abs/')[1].rsplit('v',1); a=[tx(x.find(A+'name')) for x in e.findall(A+'author')]
    meta[i]=dict(title=tx(e.find(A+'title')),authors=a,latest_version=int(v),first_posted=e.find(A+'published').text[:10],last_revised=e.find(A+'updated').text[:10],author_comment=tx(e.find(X+'comment')),journal_ref=tx(e.find(X+'journal_ref')),url=f'https://arxiv.org/abs/{i}v{v}')
out=[]
for k,v in S.items():
    r=dict(id=k,**v); p=meta.get(v['arxiv'])
    if k in DOI:
        c=json.loads(get('https://api.crossref.org/works/'+DOI[k]))['message']; p=dict(title=c['title'][0],authors=[f"{x.get('given','')} {x['family']}" for x in c['author'] if 'family' in x],latest_version=None,first_posted='-'.join(f'{x:02d}' for x in c['published']['date-parts'][0]),last_revised=None,author_comment=None,journal_ref=c['container-title'][0],url='https://doi.org/'+DOI[k])
    assert p,k; r['publication']=p; r['peer_review']='published in '+p['journal_ref'] if p['journal_ref'] else 'accepted, according to the authors: '+p['author_comment'] if 'accepted' in (p['author_comment'] or '').lower() else 'not confirmed'
    if v['repository']:
        h=subprocess.run(['git','ls-remote','https://github.com/'+v['repository'],'HEAD'],capture_output=True,text=True,timeout=60).stdout[:40]; r['code']=dict(repository='https://github.com/'+v['repository'],commit=h or None)
    else: r['code']=None
    del r['repository'],r['arxiv']; r['claims_are']='authors\' own'; r['reproduced_by_cain']=False; out.append(r)
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H%MZ'); d=dict(updated=now,schema=1,note='Null means not recorded yet, not absent from the paper.',systems=out)
open(H+'/systems.json','w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n'); open(f'{H}/snapshots/systems_{now}.json','x').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n'); print(len(out),'systems',now)
