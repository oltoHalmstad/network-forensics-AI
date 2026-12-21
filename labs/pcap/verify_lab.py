import sys,os,tempfile,subprocess,http.client,json,urllib.parse
from pathlib import Path
with tempfile.TemporaryDirectory() as h:
 p=subprocess.Popen([sys.executable,'lab.py','--no-browser'],stdout=subprocess.PIPE,env=dict(os.environ,HOME=h))
 try:
  url=urllib.parse.urlsplit(p.stdout.readline().decode().strip())
  def call(path,body=None,code=200,origin='http://'+url.netloc):
   c=http.client.HTTPConnection(url.netloc,timeout=45)
   c.request('GET' if body is None else 'POST',url.path+path,body,{'Origin':origin})
   r=c.getresponse();data=r.read()
   assert r.status==code,(data,r.status)
   return json.loads(data) if r.getheader('Content-Type')=='application/json' else data
  assert b'PCAP Lab' in call('')
  call('practice',b'',403,'http://other')
  k=call('practice',b'')
  assert call(k+'/frames')['count']==7
  assert call(k+'/frames?kind=DNS')['count']==4
  assert call(k+'/frames?q=%235')['rows'][0]['dp']=='443'
  assert call(k+'/summary')['timing'][0][4:6]==[30,30]
  assert call(k+'/map').startswith(b'\x89PNG')
  assert call(k+'/names').startswith(b'\x89PNG')
  assert len(call(k+'/summary')['names'])==4
  call('upload',b'invalid',400)
  assert call(k+'/logs',Path('practice-alerts.jsonl').read_bytes())['added']==3
  assert sorted(str(x['frame']) for x in call(k+'/logs')['rows'])==['5','6','None']
  assert call(k+'/frames?kind=Linked%20logs')['count']==2
  notes=call(k+'/notes')['notes']
  notes['answers'][0].update(text='192.0.2.10',pins=[5])
  call(k+'/notes',json.dumps(notes).encode())
  assert call(k+'/json')['evidence'][0]['f']==5
  import io,zipfile,shutil
  with zipfile.ZipFile(io.BytesIO(call(k+'/docx'))) as doc:
   assert b'192.0.2.10' in doc.read('word/document.xml')
   assert 'word/media/image1.png' in doc.namelist()
  if shutil.which('tshark'):
   k2=call('upload?profile=practice',Path('practice.pcap').read_bytes())
   assert call(k2+'/frames')['count']==7
   decoded=call(k2+'/frames')['rows']
   assert [r['f'] for r in decoded if r['syn']]==[5,6,7],decoded
   assert call(k2+'/frames?kind=DNS')['count']==4,decoded
   assert len(call(k2+'/summary')['names'])==4,decoded
   assert call(k2+'/summary')['timing'][0][4:6]==[30,30],decoded
   print('TShark integration passed')
  else:print('SKIP: TShark missing')
  print('Practice, local server, evidence, log and Word checks passed')
 finally:p.terminate();p.wait()
from engine import *
db=sqlite3.connect(':memory:');db.row_factory=sqlite3.Row
def frames():
    base=next(practice(ROOT/'practice.pcap'))
    for i in range(1,10043):
        v=base[:];v[0]=str(i)
        if i==10042:v[24:28]=['TEST-HOST','LAB-PC','student01','student01']
        yield v
index(db,frames(),{})
assert investigate(db,q='student01',kind='Identity')['rows'][0]['f']==10042
assert len(investigate(db,page=251)['rows'])==2
print('Full index, identity and pagination checks passed')
