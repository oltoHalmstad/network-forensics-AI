"""One local analyst per VM. All inserts are staged before publication."""
from engine import *
import http.server, secrets, sys, threading, webbrowser
from contextlib import closing
from urllib.parse import unquote,parse_qs
CASES=Path.home()/'PCAPLab3-Cases'
PREFIX='/'+secrets.token_urlsafe(24)+'/'
lock=threading.Lock()
def clean(s):
    return ''.join(c if c.isprintable() or c in '\n\t' else ' ' for c in s)
def notes_for(meta,path):
    if path.exists():return json.loads(path.read_text())
    return dict(analyst='',summary='',limits='',answers=[dict(text='',confidence='Unassessed',pins=[]) for q in PROFILES[meta['profile']]['questions']])
def ingest(path,name,profile,demo):
    if profile not in PROFILES:raise ValueError('Choose an exercise.')
    if not shutil.which('dot'):raise ValueError('Graphviz is required.')
    with path.open('rb') as f:
        if f.read(4).hex() not in ('a1b2c3d4','d4c3b2a1','a1b23c4d','4d3cb2a1','0a0d0d0a'):
            raise ValueError('Choose an uncompressed PCAP or PCAPNG. ZIP archives are unsupported.')
    key=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d-%H%M%S-')+secrets.token_hex(3)
    meta=dict(id=key,name=clean(name[:180]),profile=profile,sha=digest(path),missing=[],engine='Practice reader • fixed synthetic fixture')
    target=CASES/key
    with tempfile.TemporaryDirectory(dir=CASES) as tmp:
        folder=Path(tmp)/'index';folder.mkdir()
        with closing(sqlite3.connect(folder/'case.db')) as db:
            index(db,practice(path) if demo else tshark(path,meta),meta)
        if digest(path)!=meta['sha']:raise ValueError('Input changed during analysis.')
        (folder/'case.json').write_text(json.dumps(meta))
        folder.rename(target)
    return key
class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def reply(self,obj,kind='application/json',code=200,filename=None):
        data=obj if isinstance(obj,bytes) else json.dumps(obj).encode()
        self.send_response(code)
        if filename:self.send_header('Content-Disposition','attachment; filename="'+filename+'"')
        for k,v in [('Content-Type',kind),('Content-Length',str(len(data))),('Cache-Control','no-store'),('Referrer-Policy','no-referrer'),('X-Content-Type-Options','nosniff'),('Content-Security-Policy',"default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")]:
            self.send_header(k,v)
        self.end_headers();self.wfile.write(data)
    def receive(self,path,limit):
        n=int(self.headers.get('Content-Length','0'))
        if not 0<n<=limit:raise ValueError(f'File must be between 1 byte and {limit>>20} MiB.')
        with path.open('wb') as f:
            while n:
                block=self.rfile.read(min(n,1024**2))
                if not block:raise ValueError('Incomplete upload.')
                f.write(block);n-=len(block)
    def route(self,post):
        if self.headers.get('Host')!=host or not self.path.startswith(PREFIX):return self.reply({},code=403)
        if post and self.headers.get('Origin')!='http://'+host:return self.reply({},code=403)
        route,_,qs=self.path[len(PREFIX):].partition('?')
        params={k:v[0] for k,v in parse_qs(qs).items()}
        focus=params.get('focus','');page=max(0,int(params.get('page',0)))
        name=unquote(self.headers.get('X-Name','capture.pcap'))
        if post and route=='practice':return self.reply(ingest(ROOT/'practice.pcap','practice.pcap','practice',True))
        if post and route=='upload':
            with tempfile.TemporaryDirectory(dir=CASES) as tmp:
                p=Path(tmp)/'capture.pcap';self.receive(p,1024**3)
                return self.reply(ingest(p,name,params.get('profile','custom'),False))
        if not post and route in ('','app.js','style.css'):
            return self.reply((ROOT/(route or 'index.html')).read_bytes(),{'':'text/html; charset=utf-8','app.js':'text/javascript','style.css':'text/css'}[route])
        cases={p.name:p for p in CASES.iterdir() if (p/'case.json').is_file() and not p.is_symlink()}
        if route=='cases' and not post:
            return self.reply(dict(profiles=PROFILES,cases=[json.loads((cases[k]/'case.json').read_text()) for k in sorted(cases,reverse=True)]))
        key,_,action=route.partition('/')
        if key not in cases:return self.reply({},code=404)
        folder=cases[key];path=folder/'notes.json'
        meta=json.loads((folder/'case.json').read_text())
        with closing(sqlite3.connect(folder/'case.db')) as db:
            db.row_factory=sqlite3.Row
            if post:
                if action=='logs':
                    with tempfile.TemporaryDirectory(dir=CASES) as tmp:
                        p=Path(tmp)/'metadata';self.receive(p,64<<20)
                        return self.reply(import_logs(db,p,clean(name)))
                if action=='notes':
                    n=int(self.headers.get('Content-Length',0))
                    if not 0<n<=500000:raise ValueError('Notes too large.')
                    obj=json.loads(self.rfile.read(n))
                    if len(obj['answers'])!=len(PROFILES[meta['profile']]['questions']):raise ValueError('Incorrect template.')
                    for a in obj['answers']:
                        if len(a['pins'])>40 or not all(type(f)==int for f in a['pins']):raise ValueError('Maximum 40 frames per question.')
                        a['text']=clean(a['text']);a['confidence']=clean(a['confidence'])
                    for k in ['analyst','summary','limits']:obj[k]=clean(obj[k])
                    evidence(db,obj)
                    path.with_suffix('.tmp').write_text(json.dumps(obj));path.with_suffix('.tmp').replace(path)
                    return self.reply(True)
            else:
                notes=notes_for(meta,path)
                if action=='notes':return self.reply(dict(notes=notes,ev=evidence(db,notes)))
                if action=='summary':return self.reply(summary(db,focus))
                if action=='names':return self.reply(namegraph(summary(db,focus)['names']),'image/png')
                if action=='map':return self.reply(graph(summary(db,focus)['pairs'],PROFILES[meta['profile']]['lan']),'image/png')
                if action=='frames':return self.reply(investigate(db,params.get('q',''),params.get('kind',''),page,focus))
                if action=='logs':
                    rows=[dict(r) for r in db.execute('select * from logs order by t,id limit 40 offset ?',(page*40,))]
                    for r in rows:r['utc']=utc(r['t'])
                    return self.reply(dict(rows=rows,count=db.execute('select count(*) from logs').fetchone()[0]))
                if action=='docx':return self.reply(document(db,meta,notes),'application/vnd.openxmlformats-officedocument.wordprocessingml.document',filename='Report-'+key+'.docx')
                if action=='json':return self.reply(dict(meta=meta,notes=notes,evidence=evidence(db,notes)),filename='Evidence-'+key+'.json')
        return self.reply({},code=404)
    def dispatch(self,post):
        try:
            if post:
                with lock:self.route(True)
            else:self.route(False)
        except (BrokenPipeError,ConnectionResetError):pass
        except Exception as exc:
            print(repr(exc),flush=True)
            self.reply(str(exc) if isinstance(exc,ValueError) else 'Operation failed. Check terminal, disk space and installed tools.',code=400)
    def do_GET(self):self.dispatch(False)
    def do_POST(self):self.dispatch(True)
if __name__=='__main__':
    if os.geteuid()==0:sys.exit('Use a regular student account.')
    os.umask(0o077);CASES.mkdir(exist_ok=True,mode=0o700)
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
        host='127.0.0.1:'+str(server.server_port)
        url='http://'+host+PREFIX
        print(url,flush=True)
        if '--no-browser' not in sys.argv:webbrowser.open(url)
        try:server.serve_forever()
        except KeyboardInterrupt:pass
