"""Local Data Storytelling Studio. Python 3.9+, standard library only."""
import argparse, hashlib, json, os, re, secrets, tempfile
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer


ROOT = Path(__file__).resolve().parents[1]
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,allow_nan=False).encode()).hexdigest()

def validate(d):
    def require(ok,msg):
        if not ok: raise ValueError(msg)
    require(isinstance(d,dict),'Expected a story object')
    for k in ('id','question','audience','headline','next','notes'):
        require(isinstance(d.get(k),str),k+' must be text')
    require(re.fullmatch('[a-z0-9-]+',d['id']) and d['question'].strip(),'Missing story identity or question')
    seen=set()
    for group,parent,fields in [('sources',None,['title','url']),('evidence','source',['method','unit','limits']),('findings','evidence',['claim','alternative']),('views','finding',['title','type','annotation'])]:
        require(isinstance(d.get(group),list),'Expected list of '+group)
        prior={x['id'] for x in d.get({'source':'sources','evidence':'evidence','finding':'findings'}.get(parent,''),[])}
        for x in d[group]:
            require(isinstance(x,dict) and isinstance(x.get('id'),str) and x['id'] and x['id'] not in seen,'Duplicate or empty ID')
            seen.add(x['id'])
            for k in fields: require(isinstance(x.get(k),str),x['id']+' missing '+k)
            if parent: require(x.get(parent) in prior,x['id']+' broken '+parent+' link')
            if group=='evidence':
                require(isinstance(x.get('rows'),list), 'Expected rows')
                for row in x['rows']:
                    require(isinstance(row,list) and len(row)==3 and isinstance(row[0],str) and all(type(v) in (float,int) for v in row[1:]),'Expected [label, before, after]')
            if group=='views': require(x['type'] in ('paired','change','table'),'Invalid chart')
    require(isinstance(d.get('labels'),list) and len(d['labels'])==2 and all(isinstance(x,str) for x in d['labels']),'Two comparison labels required')
    digest(d)

def review(d):
    validate(d)
    issues=[]
    for k in ['headline','audience','sources','evidence','findings','views']:
        if not d[k] or isinstance(d[k],str) and not d[k].strip(): issues.append('Missing '+k)
    for g in ['sources','evidence','findings','views']:
        for x in d[g]:
            for k,v in x.items():
                if k!='annotation' and (not v or isinstance(v,str) and not v.strip()): issues.append(x['id']+' missing '+k)
            if g=='evidence' and len(set(r[0] for r in x['rows']))!=len(x['rows']): issues.append(x['id']+' duplicate categories')
    for e in d['evidence']:
        if any(not row[0].strip() for row in e['rows']): issues.append('Blank group')
    if d['labels'][0]==d['labels'][1] or not all(x.strip() for x in d['labels']): issues.append('Check period labels')
    if d.get('approved')!=fingerprint(d): issues.append('Review current evidence, charts and prose')
    return issues

def fingerprint(d):
    return digest({k:v for k,v in d.items() if k not in ('approved','revision')})

def save(p,d,approve=False):
    validate(d)
    if p.exists():
        old=json.loads(p.read_text())
        if old['id']!=d['id'] or old['revision']!=d['revision']: raise ValueError('Story changed. Reload before saving.')
        hist=p.parent/('.'+p.stem+'-history')
        hist.mkdir(exist_ok=True)
        (hist/(str(old['revision'])+'-'+digest(old)[:12]+'.json')).write_text(json.dumps(old,indent=2))
    d['revision']=d.get('revision',0)+1
    d['approved']=fingerprint(d) if approve else None
    with tempfile.NamedTemporaryFile('w',dir=p.parent,delete=False) as f:
        json.dump(d,f,indent=2,ensure_ascii=False)
    os.replace(f.name,p)

def render(d,token=''):
    if not token:
        d={k:d[k] for k in ('headline','labels','findings','views','sources','evidence')}
        used={f['evidence'] for f in d['findings']}
        d['evidence']=[e for e in d['evidence'] if e['id'] in used]
        d['sources']=[s for s in d['sources'] if any(e['source']==s['id'] for e in d['evidence'])]
    return (ROOT/'assets/studio.html').read_text().replace('TOKEN_HERE',token).replace('STORY_HERE',json.dumps(d).replace('<','\\u003c'))

def serve(p,port):
    token=secrets.token_urlsafe()
    class Handler(BaseHTTPRequestHandler):
        def reply(self,code,body):
            self.send_response(code)
            self.send_header('Content-Type','text/html; charset=utf-8' if code==200 else 'text/plain; charset=utf-8')
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Frame-Options','DENY')
            self.end_headers()
            self.wfile.write(body.encode())
        def do_GET(self):
            if self.path!='/' or self.headers.get('Host')!=host: return self.reply(404,'Unknown path')
            self.reply(200,render(json.loads(p.read_text()),token))
        def do_POST(self):
            if self.path!='/' or self.headers.get('Origin')!='http://'+host or self.headers.get('X-Studio')!=token: return self.reply(403,'Forbidden')
            try:
                n=int(self.headers['Content-Length'])
                if not 0<n<=8000000: raise ValueError('Invalid story size')
                d=json.loads(self.rfile.read(n))
                save(p,d)
                self.reply(200,str(d['revision']))
            except (ValueError,TypeError,KeyError) as e: self.reply(400,str(e))
    server=HTTPServer(('127.0.0.1',port),Handler)
    host='127.0.0.1:'+str(server.server_port)
    print('http://'+host,flush=True)
    server.serve_forever()

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('action',choices=['new','open','check','approve','export','import'])
    a.add_argument('file',type=Path)
    a.add_argument('value',nargs='?')
    a.add_argument('--port',type=int,default=0)
    args=a.parse_args()
    p=args.file.resolve()
    if args.action=='new':
        if p.exists() or not args.value: a.error('Use a new filename and supply a question')
        save(p,dict(id=p.stem,question=args.value,audience='',headline='',notes='',next='',labels=['Before','After'],sources=[],evidence=[],findings=[],views=[]))
    elif args.action=='open': serve(p,args.port)
    elif args.action=='import':
        d=json.loads(Path(args.value).read_text())
        save(p,d)
    else:
        d=json.loads(p.read_text())
        if args.action=='approve':
            d['approved']=fingerprint(d)
            if not review(d): save(p,d,True)
        issues=review(d)
        if issues: raise SystemExit('\n'.join(issues))
        if args.action=='export':
            with open(args.value,'x') as f: f.write(render(d))
        print('Checked',d['id'],d['revision'])
