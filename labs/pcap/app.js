'use strict';
const $=s=>document.querySelector(s), id=s=>$('#'+s);
function node(tag,text){let e=document.createElement(tag);e.textContent=text;return e}
function btn(text,fn){let e=node('button',text);e.onclick=fn;return e}
function say(t){id('status').textContent=t}
let profiles,cases,chosen='2026-02-28',cur,prof,notes,ev,focus='',page=0,lp=0,dirty=false,busy=false;
async function api(path,body,name){
 let opts=body===undefined?{}:{method:'POST',body,headers:{'X-Name':encodeURIComponent(name||'')}};
 let r=await fetch(path,opts),v=await r.json();if(!r.ok)throw Error(typeof v==='string'?v:'Start a fresh local session.');return v
}
async function run(fn){
 if(busy)return;busy=true;$('main').inert=true;
 try{await fn()}catch(e){say(e.message);if(cur)id('cases').value=cur.id}
 finally{busy=false;$('main').inert=false}
}
function hook(k,fn){id(k).onclick=()=>run(fn)}
function edit(){dirty=true;say('Unsaved workbook changes')}
function table(dest,headers,rows){
 let wrap=node('div',''),t=node('table',''),head=t.createTHead().insertRow();wrap.className='scroll';
 for(let h of headers)head.append(node('th',h));
 for(let cols of rows){let r=t.insertRow();for(let x of cols){let cell=r.insertCell();if(x instanceof Node)cell.append(x);else cell.textContent=x||x===0?x:'—'}}
 wrap.append(t);id(dest).replaceChildren(rows.length?wrap:node('p','No matching records.'))
}
async function list(key){
 ({profiles,cases}=await api('cases'));
 id('cases').replaceChildren(new Option('Saved investigations',''));
 for(let c of cases)id('cases').add(new Option(c.name+' · '+c.id,c.id));
 id('cases').options[0].disabled=true;
 id('cards').replaceChildren();
 for(let [k,p] of Object.entries(profiles)){
 let b=btn(p.title,()=>{chosen=k;document.querySelectorAll('#cards button').forEach(x=>x.classList.toggle('active',x===b))});
 b.className=k===chosen?'active':'';b.append(node('span',(p.lan||'Any network')+'  ·  '+p.questions.length+' questions'));id('cards').append(b)}
 if(key)await show(key)
}
async function sync(){
 if(!dirty)return;
 await api(cur.id+'/notes',JSON.stringify(notes));
 dirty=false;say('Workbook saved locally.')
}
async function show(key){
 let n=await api(key+'/notes');cur=cases.find(x=>x.id===key);prof=profiles[cur.profile];notes=n.notes;ev=n.ev;
 dirty=false;focus='';lp=0;reset();id('cases').value=key;id('work').hidden=false;id('intro').hidden=true;
 id('engine').textContent=cur.engine+'  ·  '+cur.id+' UTC';
 id('title').textContent=prof.title;id('brief').textContent=prof.brief;
 id('hash').textContent=cur.name+'  ·  SHA-256 '+cur.sha+'  ·  '+cur.start+' to '+cur.end+'  ·  Shortened fields '+cur.clipped+(cur.missing.length?'  ·  Unavailable fields '+cur.missing.join(', '):'');
 id('question').replaceChildren(...prof.questions.map((q,i)=>new Option(q,i)));
 say('');await tab(0)
}
function reset(){page=0;id('query').value=id('kind').value=''}
async function tab(i){
 await sync();
 document.querySelectorAll('nav button').forEach((b,j)=>b.classList.toggle('active',i===j));
 ['overview','timeline','logs','book','report'].forEach((k,j)=>id(k).hidden=i!==j);
 if(i===0)await overview();
 if(i===1)await frames();
 if(i===2)await logs();
 if(i===3)book();
 if(i===4)await report();
}
function jump(f){return btn('#'+f,()=>run(async()=>{focus='';reset();id('query').value='#'+f;await tab(1)}))}
function ip(x){return btn(x,()=>run(async()=>{focus=x;page=0;await overview();window.scrollTo(0,0)}))}
async function overview(){
 let tail='?focus='+encodeURIComponent(focus);
 let r=await api(cur.id+'/summary'+tail);
 id('focus').value=focus;id('scope').textContent=(focus?'Focus '+focus:'All IP traffic')+' · Top 16 directed groups by frame count';
 id('map').src=id('graph').href=cur.id+'/map'+tail;
 id('namemap').src=id('namegraph').href=cur.id+'/names'+tail;
 table('nametable',['From','To','Relationship','Count','First'],r.names.map(([a,b,label,n,f])=>[a,b,label,n,jump(f)]));
 id('stats').replaceChildren();
 for(let [label,n] of [['Total frames',cur.frames.toLocaleString()],['Wire size',(cur.bytes/1048576).toFixed(2)+' MiB'],['Questions drafted',notes.answers.filter(a=>a.text.trim()).length+' / '+notes.answers.length],['Frames cited',new Set(notes.answers.flatMap(a=>a.pins)).size]]){
 let div=node('div',label);div.append(node('b',n));id('stats').append(div)}
 id('protocols').replaceChildren();
 for(let [name,num] of r.protocols){let d=node('div',name||'Unknown');d.append(node('b',num.toLocaleString()));id('protocols').append(d)}
 table('pairs',['From','To','Transport','To port','Frames','Bytes','First'],r.pairs.map(([a,b,p,d,n,z,f])=>[ip(a),ip(b),p,d,n,z,jump(f)]));
 table('timing',['From','To','Port','SYNs','Min gap (s)','Max gap (s)','Earliest'],r.timing.map(([a,b,d,n,x,y,f])=>[ip(a),ip(b),d,n,x,y,jump(f)]))
}
async function frames(){
 let r=await api(cur.id+'/frames?'+new URLSearchParams({q:id('query').value.trim(),kind:id('kind').value,page,focus}));
 id('count').textContent=r.count+' matching frames · UTC order · Page '+(page+1)+(focus?' · IP focus '+focus:'');
 id('prev').disabled=!page;id('next').disabled=(page+1)*40>=r.count;
 const a=notes.answers[Number(id('question').value)];
 table('rows',['Frame','UTC','From / MAC','To / MAC','Protocol','Observation','Stream','Cite'],r.rows.map(e=>{
 let b=btn(a.pins.includes(e.f)?'Remove':'Add',()=>run(async()=>{
 if(a.pins.includes(e.f))a.pins=a.pins.filter(x=>x!==e.f);
 else{if(a.pins.length>=40)throw Error('Use up to 40 frames per question.');a.pins.push(e.f)}
 edit();await sync();await frames()
 }));
 return ['#'+e.f,e.utc,[e.src,e.sp,e.smac].filter(Boolean).join(' · '),[e.dst,e.dp,e.dmac].filter(Boolean).join(' · '),e.proto,e.detail,e.stream,b]}))
}
async function logs(){
 let r=await api(cur.id+'/logs?page='+lp);
 id('logcount').textContent=r.count+' indexed records · Page '+(lp+1);
 id('lp').disabled=!lp;id('ln').disabled=(lp+1)*40>=r.count;
 table('logrows',['Source / SHA-256','Line','UTC','From','To','Observation','Check','Frame'],r.rows.map(e=>[e.origin,e.line,e.utc,e.src,e.dst,e.detail,e.match,e.frame?jump(e.frame):'—']))
}
function input(dest,label,obj,key){
 let l=node('label',label),t=node('textarea','');t.rows=key==='analyst'?1:3;t.maxLength=4000;t.value=obj[key];
 t.oninput=()=>{obj[key]=t.value;edit()};l.append(t);dest.append(l)
}
function book(){
 let dest=id('notes');dest.replaceChildren();
 input(dest,'Analyst and reference',notes,'analyst');input(dest,'Assessment and manifest comparison',notes,'summary');
 prof.questions.forEach((q,i)=>{
 let box=node('div',''),a=notes.answers[i],sel=node('select','');sel.setAttribute('aria-label','Confidence for '+q);
 input(box,(i+1)+'. '+q,a,'text');
 for(let level of ['Unassessed','Low','Moderate','High','Insufficient evidence'])sel.add(new Option(level,level));
 sel.value=a.confidence;sel.onchange=()=>{a.confidence=sel.value;edit()};
 box.append(sel,btn('Find frames',()=>run(async()=>{reset();id('question').value=i;await tab(1)})));
 let p=node('p','Citations  ');for(let f of a.pins)p.append(jump(f));box.append(p);dest.append(box)
 });
 input(dest,'Limitations, alternatives and next steps',notes,'limits')
}
async function report(){
 let n=await api(cur.id+'/notes');ev=n.ev;
 let d=id('paper');d.replaceChildren();
 function add(t,x){d.append(node('h3',t),node('p',x||'Unanswered'))}
 add('Analyst',notes.analyst);add('Assessment',notes.summary);
 prof.questions.forEach((q,i)=>{
 let a=notes.answers[i];add(q+' · '+a.confidence,a.text);
 for(let e of ev.filter(x=>x.question===i))d.append(node('p','#'+e.f+' · '+e.utc+' · '+e.src+' '+e.sp+' → '+e.dst+' '+e.dp+' · '+e.smac+' → '+e.dmac+' · '+e.proto+' '+e.detail))
 });
 add('Limitations and next steps',notes.limits);id('reportmap').src=cur.id+'/map';id('reportnames').src=cur.id+'/names'
}
for(let k of ['','Identity','DNS','HTTP','TLS','SYN','Linked logs','Other']){
 id('kind').add(new Option(k||'All frames',k));
 if(k&&k!=='Other')id('shortcuts').append(btn(k,()=>run(async()=>{reset();id('kind').value=k;await tab(1)})))}
document.querySelectorAll('nav button').forEach((b,i)=>b.onclick=()=>run(()=>tab(i)));
hook('new',async()=>{await sync();id('work').hidden=true;id('intro').hidden=false;id('cases').value='';say('')});
hook('demo',async()=>{say('Indexing practice frames…');await list(await api('practice',''))});
id('cases').onchange=()=>run(async()=>{let k=id('cases').value;await sync();await show(k)});
id('open').onclick=()=>id('file').click();id('addlog').onclick=()=>id('logfile').click();
for(let k of ['file','logfile'])id(k).onchange=()=>run(async()=>{
 let f=id(k).files[0];id(k).value='';if(!f)return;
 if(f.size>(k==='file'?1024:64)*1048576)throw Error('File exceeds the upload limit.');
 say('Indexing locally. Keep this page open…');
 if(k==='file')await list(await api('upload?profile='+chosen,f,f.name));
 else{let r=await api(cur.id+'/logs',f,f.name);lp=0;await logs();say(r.added+' records added · '+r.ignored+' skipped')}
});
hook('save',sync);hook('prev',()=>{page--;return frames()});hook('next',()=>{page++;return frames()});
hook('lp',()=>{lp--;return logs()});hook('ln',()=>{lp++;return logs()});
hook('find',()=>{page=0;return frames()});id('query').onkeydown=e=>{if(e.key==='Enter')id('find').click()};
id('question').onchange=()=>run(frames);id('kind').onchange=()=>run(()=>{page=0;return frames()});
hook('reset',()=>{reset();focus='';return frames()});
hook('filter',()=>{focus=id('focus').value.trim();page=0;return overview()});
hook('clear',()=>{focus='';page=0;return overview()});
id('print').onclick=async()=>{try{await Promise.all([id('reportmap').decode(),id('reportnames').decode()]);window.print()}catch{say('Map unavailable. Check Graphviz.')}};
for(let k of ['word','json'])hook(k,async()=>{
 let ext=k==='word'?'docx':'json',r=await fetch(cur.id+'/'+ext);
 if(!r.ok)throw Error(await r.json());
 let a=node('a','');a.href=URL.createObjectURL(await r.blob());a.download='Case-'+cur.id+'.'+ext;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),10000)
});
window.onbeforeunload=e=>{if(dirty){e.preventDefault();e.returnValue=''}};
run(()=>list());
