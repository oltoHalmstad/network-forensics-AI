"""Offline case index. No live interfaces, payload export or external lookups."""
import datetime as dt, hashlib, ipaddress, json, os, shutil, sqlite3, struct, subprocess, tempfile
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parent
PROFILES=json.loads((ROOT/'profiles.json').read_text())
DEMO='5829f3b8cc67f9a74ce1df77b946d447b7759396094ed010a1dfc0e956e6bb4a'
FIELDS="""frame.number frame.time_epoch frame.len eth.src eth.dst ip.src ip.dst ipv6.src ipv6.dst tcp.srcport tcp.dstport udp.srcport udp.dstport tcp.stream tcp.flags dns.flags dns.qry.name dns.a dns.aaaa http.host http.request.method http.request.uri tls.handshake.extensions_server_name dhcp.option.hostname ntlmssp.auth.hostname ntlmssp.auth.username kerberos.CNameString x509sat.uTF8String _ws.col.Protocol""".split()
def utc(t):
    return dt.datetime.fromtimestamp(float(t),dt.timezone.utc).isoformat(timespec='microseconds').replace('+00:00','Z')
def digest(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def practice(path):
    # Minimal reader restricted to one exact synthetic fixture by digest.
    if digest(path)!=DEMO: raise ValueError('Practice file changed.')
    with path.open('rb') as f:
        f.read(24)
        for i in range(7):
            t,us,n,_=struct.unpack('<4I',f.read(16))
            b=f.read(n)
            ip=lambda x:str(ipaddress.ip_address(x))
            s,d=map(str,struct.unpack('!HH',b[34:38]))
            v=[str(i+1),str(t),str(n),b[6:12].hex(':'),b[:6].hex(':'),ip(b[26:30]),ip(b[30:34]),'','']+['']*21
            if b[23]==17:
                v[11:13]=[s,d];v[16]=str(b[44]>>7);v[17]=b[55:61].decode()+'.example'
                if v[16]=='1': v[18]=ip(b[-4:])
                v[-1]='DNS'
            else:
                v[9:11]=[s,d];v[13:16]=[str(i-4),'1','0'];v[-1]='TCP'
            yield v
def tshark(path,meta):
    if not shutil.which('tshark'): raise ValueError('Install TShark on the clean VM first.')
    meta['engine']=subprocess.check_output(['tshark','-v'],text=True,timeout=20).splitlines()[0]
    with subprocess.Popen(['tshark','-G','fields'],stdout=subprocess.PIPE,text=True,errors='replace') as p:
        known={x[2] for line in p.stdout if len(x:=line.split('\t'))>2 and x[0]=='F'}
        if p.wait(): raise ValueError('Cannot read the TShark field registry.')
    use=[k for k in FIELDS if k in known or k=='_ws.col.Protocol']
    if not set(FIELDS[:3])<=set(use): raise ValueError('TShark field registry incomplete.')
    meta['missing']=[k for k in FIELDS if k not in use]
    cmd=['tshark','-n','-r',str(path),'-T','fields','-E','escape=y','-E','occurrence=a']
    if not {'tcp.flags','dns.flags'} <= set(use):
        raise ValueError('TCP and DNS flag fields are required.')
    for k in use: cmd+=['-e',k]
    with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True,errors='replace') as p:
        try:
            for line in p.stdout:
                parts=line.rstrip('\n').split('\t')
                if len(parts)!=len(use): raise ValueError('Unexpected TShark field count.')
                row=dict(zip(use,parts))
                # Numeric masks avoid version-specific Boolean field formatting.
                def bit(field, mask):
                    value = row.get(field, '').split(',')[0].strip()
                    if not value:
                        return ''
                    flags = int(value, 16 if value.lower().startswith('0x') else 10)
                    return '1' if flags & mask else '0'
                yield ([row.get(k,'') for k in FIELDS[:14]] +
                       [bit('tcp.flags', 0x02), bit('tcp.flags', 0x10), bit('dns.flags', 0x8000)] +
                       [row.get(k,'') for k in FIELDS[16:]])
            if p.wait(): raise ValueError('TShark could not finish. Check the terminal and capture.')
        finally:
            if p.poll() is None: p.kill()
def index(db,rows,meta):
    db.executescript("""
    create table frames(f integer primary key,t real,utc text,bytes int,src text,dst text,sp text,dp text,transport text,proto text,smac text,dmac text,stream text,kind text,detail text,syn int);
    create table names(f int,src text,dst text,leftnode text,rightnode text,label text);
    create table logs(id integer primary key,origin text,line int,t real,src text,dst text,detail text,frame int,match text);
    """)
    clipped=0
    for v in rows:
        f,t,size,sm,dm,x,y,x6,y6,s,d,u,w,stream,syn,ack,reply,q,a,aaaa,host,method,uri,sni,dhcp,station,user,principal,cert,proto=v
        first=lambda z:z.split(',')[0]
        src,dst=first(x or x6),first(y or y6)
        sp,dp=first(s or u),first(d or w)
        transport='TCP' if s else 'UDP' if u else ''
        attempt=int(first(syn)=='1' and first(ack)=='0')
        details=[];kinds=[]
        def add(kind,label,value):
            nonlocal clipped
            if value:
                if len(value)>512: clipped+=1
                if kind not in kinds:kinds.append(kind)
                details.append(label+' '+value[:512]+('…' if len(value)>512 else ''))
        add('DNS','Response' if first(reply)=='1' else 'Query',q)
        add('DNS','A',a);add('DNS','AAAA',aaaa)
        add('HTTP','Host',host);add('HTTP','Request',(' '.join([method,uri.partition('?')[0]])).strip())
        add('TLS','SNI',sni);add('TLS','Certificate string',cert)
        for label,value in [('DHCP host',dhcp),('NTLM host',station),('NTLM user',user),('Kerberos principal',principal)]:
            add('Identity',label,value)
        def relate(left,right,label):
            if left and right:
                db.execute("insert into names values(?,?,?,?,?,?)",(int(f),src,dst,left[:512],right[:512],label))
        if first(reply)=='0':relate(src,first(q),'DNS query')
        if first(reply)=='1' and q:
            for addr in (a+','+aaaa).split(',')[:32]:relate(first(q),addr,'Same DNS reply')
        for label,value in [('HTTP Host',host),('TLS SNI',sni)]:
            if value:
                relate(src,first(value),label)
                relate(first(value),dst,'Observed destination')
        if attempt:add('SYN','Attempt to port',dp)
        db.execute('insert into frames values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',(int(f),float(t),utc(t),int(size),src,dst,sp,dp,transport,proto,first(sm),first(dm),first(stream),' '.join(kinds) or 'Other',' · '.join(details),attempt))
    db.executescript('''create index bytime on frames(t);create index bysrc on frames(src,dst); create index bydst on frames(dst);''')
    n,total,start,end=db.execute('select count(*),sum(bytes),min(t),max(t) from frames').fetchone()
    if not n: raise ValueError('No frames in this capture.')
    meta.update(frames=n,bytes=total,start=utc(start),end=utc(end),clipped=clipped)
    db.commit()
def investigate(db,q='',kind='',page=0,focus=''):
    args=[];where=['1']
    if q.startswith('#') and q[1:].isdigit():
        where.append('f=?');args.append(int(q[1:]))
    elif q:
        where.append("instr(lower(src||' '||dst||' '||sp||' '||dp||' '||proto||' '||smac||' '||dmac||' '||utc||' '||detail),lower(?))>0")
        args.append(q)
    if focus:where.append('(src=? or dst=?)');args.extend([focus,focus])
    if kind=='Linked logs':where.append('f in (select frame from logs)')
    elif kind:where.append('instr(kind,?)>0');args.append(kind)
    sql=' from frames where '+' and '.join(where)
    count=db.execute('select count(*)'+sql,args).fetchone()[0]
    rows=[dict(r) for r in db.execute('select *'+sql+' order by t,f limit 40 offset ?',args+[40*page])]
    return dict(count=count,rows=rows)
def summary(db,focus):
    where="src!='' and dst!=''";args=[]
    if focus:where+=' and (src=? or dst=?)';args=[focus,focus]
    def get(sql):return [list(r) for r in db.execute(sql,args)]
    pairs=get(f'''select src,dst,transport,dp,count(*),sum(bytes),min(f) from frames where {where}
        group by src,dst,transport,dp order by count(*) desc,min(f) limit 16''')
    protocols=get(f'select proto,count(*),sum(bytes) from frames where {where} group by proto order by count(*) desc limit 12')
    timing=[]
    for a,b,port,n in db.execute(f'''select src,dst,dp,count(*) from frames where {where} and syn=1
        group by src,dst,dp having count(*)>=3 order by count(*) desc limit 12''',args):
        ts=list(db.execute('select t,f from frames where src=? and dst=? and dp=? and syn=1 order by t,f limit 101',(a,b,port)))
        gaps=[round(y[0]-x[0],4) for x,y in zip(ts,ts[1:])]
        timing.append([a,b,port,n,min(gaps),max(gaps),ts[0][1]])
    names=get("select leftnode,rightnode,label,count(*),min(f) from names where "+("src=? or dst=?" if focus else "1")+" group by leftnode,rightnode,label order by count(*) desc,min(f) limit 16")
    return dict(pairs=pairs,protocols=protocols,timing=timing,names=names)
def namegraph(names):
    lines=['digraph G {rankdir=LR;graph[pad=0.25,bgcolor="white",size="14,10",dpi=115];node[shape=box,style="filled,rounded",fontname="Helvetica",color="#87aaba",fillcolor="#d8f3ec"];edge[fontname="Helvetica",fontsize=10,color="#457393"];']
    ids={}
    def node(value):
        if value not in ids:
            ids[value]='n'+str(len(ids))
            safe=''.join(c if c.isprintable() and c!=chr(92) else '?' for c in value)[:70]
            lines.append(ids[value]+' [label='+json.dumps(safe,ensure_ascii=False)+'];')
        return ids[value]
    for a,b,label,n,f in names:
        lines.append(f'{node(a)} -> {node(b)} [label="{label} ×{n} #{f}"];')
    if not names:lines.append('empty [label="No selected name observations"];')
    return subprocess.check_output(['dot','-Tpng'],input=(' '.join(lines)+'}').encode(),timeout=20)
def graph(pairs,lan):
    net=ipaddress.ip_network(lan,strict=False) if lan else None
    lines=['digraph G {rankdir=LR;graph[pad=0.25,bgcolor="white",size="14,10",dpi=115];node[shape=box,style="filled,rounded",fontname="Helvetica",color="#87aaba"];edge[fontname="Helvetica",fontsize=10,color="#457393"];']
    for a,b,proto,port,count,size,f in pairs:
        for ip in [a,b]:
            obj=ipaddress.ip_address(ip)
            color='#bdeee1' if net and obj in net else '#e3ecf8'
            lines.append(f'"{obj}" [fillcolor="{color}"];')
        port=port if port.isdecimal() else ''
        lines.append(f'"{ipaddress.ip_address(a)}" -> "{ipaddress.ip_address(b)}" [label="{proto} {port}   ×{count}   #{f}"];')
    if not pairs:lines.append('empty [label="No IP pairs in this view"];')
    return subprocess.check_output(['dot','-Tpng'],input=('\n'.join(lines)+'}').encode(),timeout=20)
def import_logs(db,path,name):
    tag=name[:100]+' · '+digest(path)
    if db.execute('select 1 from logs where origin=?',(tag,)).fetchone():raise ValueError('This named log is already indexed.')
    added=ignored=0
    with path.open('rb') as f:
        for i,line in enumerate(f,1):
            if len(line)>1024*1024: raise ValueError('Log line over 1 MiB. Supply metadata only.')
            try:
                obj=json.loads(line)
                if not isinstance(obj,dict):raise ValueError()
                if obj.get('event_type')=='alert':
                    a,b=obj['src_ip'],obj['dest_ip'];s,d=obj['src_port'],obj['dest_port']
                    p=obj['proto'].upper();stamp=dt.datetime.fromisoformat(obj['timestamp'])
                    if stamp.tzinfo is None:raise ValueError()
                    t=stamp.timestamp();ref=obj.get('pcap_cnt')
                    detail='EVE '+str(obj['alert'].get('signature_id',''))+' '+obj['alert']['signature']+' flow '+str(obj.get('flow_id',''))
                elif 'id.orig_h' in obj:
                    a,b=obj['id.orig_h'],obj['id.resp_h'];s,d=obj['id.orig_p'],obj['id.resp_p']
                    p=obj['proto'].upper();t=float(obj['ts']);ref=None
                    detail='Zeek '+str(obj.get('uid',''))+' '+str(obj.get('service',''))+' '+str(obj.get('conn_state',''))
                else:raise ValueError()
                a,b=str(ipaddress.ip_address(a)),str(ipaddress.ip_address(b))
                s,d=str(int(s)),str(int(d));utc(t)
                if p not in ('TCP','UDP'):raise ValueError()
            except (TypeError,KeyError,AttributeError,ValueError,OverflowError,OSError):
                ignored+=1;continue
            sql='''select f from frames where t between ? and ? and transport=? and
              ((src=? and dst=? and sp=? and dp=?) or (src=? and dst=? and sp=? and dp=?))'''
            params=[t-1,t+1,p,a,b,s,d,b,a,d,s]
            frame=None;match='No match'
            if ref is not None:
                if isinstance(ref,int) and 0<ref<2**63 and db.execute(sql+' and f=?',params+[ref]).fetchone():
                    frame=ref;match='Frame + tuple ±1s'
                else:match='Frame conflict'
            else:
                found=db.execute(sql+' limit 2',params).fetchall()
                if len(found)==1:frame=found[0][0];match='Candidate ±1s'
                elif found:match='Ambiguous'
            db.execute('insert into logs(origin,line,t,src,dst,detail,frame,match) values(?,?,?,?,?,?,?,?)',
                (tag,i,t,a,b,f'{p} {s} → {d} · '+detail[:400],frame,match))
            added+=1
    if not added:raise ValueError('No supported records. Choose Suricata EVE alerts or Zeek conn.log in JSON Lines format.')
    db.commit()
    return dict(added=added,ignored=ignored)
def evidence(db,notes):
    out=[]
    for j,item in enumerate(notes['answers']):
        for f in item['pins']:
            row=db.execute('select * from frames where f=?',(f,)).fetchone()
            if row is None:raise ValueError('Unknown frame.')
            out.append(dict(question=j,**dict(row)))
    return out
def document(db,meta,notes):
    import io
    try:from docx import Document
    except ImportError:raise ValueError('Install python3-docx on the clean VM or use Print.')
    from docx.shared import Inches
    d=Document();prof=PROFILES[meta['profile']]
    d.add_heading('Network incident report',0)
    d.add_paragraph(prof['title']+'  /  '+notes['analyst'])
    d.add_paragraph(meta['name']+'   •   '+meta['id']+'\nSHA-256 '+meta['sha']+'\n'+meta['engine']+'\n'+meta['start']+' — '+meta['end'])
    d.add_heading('Assessment',1);d.add_paragraph(notes['summary'])
    ev=evidence(db,notes)
    for i,q in enumerate(prof['questions']):
        a=notes['answers'][i];d.add_heading(q,2);d.add_paragraph(a['confidence']+' • '+(a['text'] or 'Unanswered'))
        for e in ev:
            if e['question']==i:
                d.add_paragraph(f"#{e['f']}  {e['utc']}  {e['src']}:{e['sp']} → {e['dst']}:{e['dp']}  {e['proto']}  {e['smac']} → {e['dmac']}  {e['detail']}")
                for r in db.execute('select * from logs where frame=?',(e['f'],)):
                    d.add_paragraph(f"Log candidate · {r['origin']} line {r['line']} · {r['match']} · {r['detail']}")
    d.add_heading('Limitations and next steps',1);d.add_paragraph(notes['limits'])
    d.add_paragraph('Unavailable fields: '+(', '.join(meta['missing']) or 'none reported')+' • Shortened fields: '+str(meta['clipped']))
    d.add_heading('Most frequent directed IP relationships',1)
    d.add_picture(io.BytesIO(graph(summary(db,'')['pairs'],prof['lan'])),width=Inches(6))
    d.add_paragraph('Up to 16 groups. Edge labels show transport, destination port, frame count and earliest frame number. Green marks the profile LAN. Frequency alone does not establish intent.')
    names=summary(db,'')['names']
    if names:
        d.add_heading('Names and endpoints',1)
        d.add_picture(io.BytesIO(namegraph(names)),width=Inches(6))
        d.add_paragraph('Co-occurrence within DNS replies does not prove an owner mapping or a later connection. Check aliases and additional records.')
    data=io.BytesIO();d.save(data);return data.getvalue()
