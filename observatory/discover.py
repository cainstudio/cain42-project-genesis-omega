"""Look for new self-improvement research in six public sources. Network needed, no account. Writes snapshots/found_DATE.json (never overwritten).
Finds are leads, not endorsements: nobody has read them. A source that fails is recorded as failed, not as empty."""
import os,json,time,datetime,urllib.request,urllib.parse,re,xml.etree.ElementTree as E
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get('OUT',H+'/snapshots'); A='{http://www.w3.org/2005/Atom}'; now=datetime.datetime.now(datetime.timezone.utc); since=(now-datetime.timedelta(days=30)).strftime('%Y-%m-%d')
Q=['recursive self-improvement','self-improving agents','agent harness evolution','self-evolving agents','automated algorithm discovery','open-ended evolution language model','meta-learning optimizer discovery','automated scientific discovery agents']
def get(u,js=True):
    for k in range(3):
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-index/1.0'}),timeout=45).read(); return json.loads(b) if js else b
        except Exception as e:
            if k==2: raise
            time.sleep(10)
enc=urllib.parse.urlencode; sp=lambda s:' '.join((s or '').split())
def arxiv(q): return [dict(id=e.find(A+'id').text.split('/abs/')[1],title=sp(e.find(A+'title').text),date=e.find(A+'published').text[:10],url=e.find(A+'id').text) for e in E.fromstring(get('https://export.arxiv.org/api/query?'+enc(dict(search_query=f'abs:"{q}"',sortBy='submittedDate',sortOrder='descending',max_results=40)),False)).findall(A+'entry')]
def huggingface(q): return [dict(id=x['paper']['id'],title=sp(x['paper']['title']),date=x['paper'].get('publishedAt','')[:10],url='https://huggingface.co/papers/'+x['paper']['id']) for x in get('https://huggingface.co/api/papers/search?'+enc(dict(q=q)))]
def github(q): return [dict(id=x['full_name'],title=sp(x['description'])[:200],date=x['created_at'][:10],url=x['html_url'],stars=x['stargazers_count']) for x in get('https://api.github.com/search/repositories?'+enc(dict(q=f'"{q}" created:>{since}',sort='stars',per_page=20)))['items']]
def openreview(q): return [dict(id=x['id'],title=sp((x['content'].get('title') or {}).get('value')),date=datetime.datetime.fromtimestamp(x['cdate']/1000,datetime.timezone.utc).strftime('%Y-%m-%d'),url='https://openreview.net/forum?id='+x['forum']) for x in get('https://api2.openreview.net/notes/search?'+enc(dict(term=q,limit=25,source='forum')))['notes']]
def crossref(q): return [dict(id=x['DOI'],title=sp((x.get('title') or [''])[0]),date=x['created']['date-time'][:10],url='https://doi.org/'+x['DOI']) for x in get('https://api.crossref.org/works?'+enc({'query.title':q,'filter':'from-created-date:'+since,'rows':20}))['message']['items']]
def semanticscholar(q): return [dict(id=x['paperId'],title=sp(x['title']),date=x.get('publicationDate') or '',url='https://www.semanticscholar.org/paper/'+x['paperId']) for x in get('https://api.semanticscholar.org/graph/v1/paper/search?'+enc(dict(query=q,limit=25,fields='title,publicationDate',publicationDateOrYear=since+':')))['data']]
found={}; status={}
for fn in (arxiv,huggingface,github,openreview,crossref,semanticscholar):
    n=fn.__name__; status[n]={}
    for q in Q:
        try:
            r=fn(q); status[n][q]=len(r)
            for x in r:
                if x['date']>=since: y=found.setdefault((n,re.sub(r'v\d+$','',x['id'])),dict(source=n,**x,matched=[])); y['matched'].append(q)
        except Exception as e: status[n][q]=f'failed: {type(e).__name__} {getattr(e,"code","")}'.strip()
        time.sleep({'arxiv':3.5,'github':7,'semanticscholar':3}.get(n,1))
known={x['publication']['url'].split('/abs/')[-1].split('v')[0] for x in json.load(open(H+'/systems.json'))['systems']}
R=sorted(found.values(),key=lambda x:(-len(x['matched']),x['date']),reverse=False)
for x in R: x['already_in_systems']=re.sub(r'v\d+$','',x['id']) in known
t=now.strftime('%Y-%m-%dT%H%MZ'); json.dump(dict(run=t,since=since,queries=Q,status=status,found=R),open(f'{OUT}/found_{t}.json','x'),indent=1,ensure_ascii=False); print(t,len(R),'leads'); [print(' ',k,v) for k,v in status.items()]
