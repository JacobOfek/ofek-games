#!/usr/bin/env python3
"""Adds the family high-score table (one for Normal, one for Hard) to the ported Scoundrel page.
Run after: python3 build/port_game.py SOURCE.html scoundrel Scoundrel '#101c20' tl   (rebuild_all.py does both).
Results go to /api/tables?app=scoundrel under the logged-in player. Losses count too, as negative scores."""
P = 'site/scoundrel/index.html'
s = open(P, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)

rep('<link rel="manifest"', '<script src="/ofek.js"></script>\n<link rel="manifest"')
rep('.big{font:800', '.me td{background:#f0b83c66;font-weight:700}.seg{display:flex;gap:8px;margin:12px 0}.seg button{flex:1;color:#fff6e2;opacity:.6}.seg [aria-pressed=true]{opacity:1;outline:3px solid #2a1a12}\n.fam td:nth-child(2),.fam th:nth-child(2){text-align:start;overflow-wrap:anywhere}\n.big{font:800')

FAM = r'''/* ---------- site only: family table, shared by all devices (login comes from /ofek.js) ---------- */
const PEND='scoundrel-family-pending',FAM={on:false,last:null,msg:'',pend:[],busy:false};
try{const a=JSON.parse(localStorage.getItem(PEND)||'[]');if(Array.isArray(a))FAM.pend=a}catch{}
const esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const who=()=>window.OFEK?.player||null,num=n=>String(n).replace('-','−');
const keep=()=>{try{localStorage.setItem(PEND,JSON.stringify(FAM.pend=FAM.pend.slice(-20)))}catch{}};
const famRow=()=>FAM.msg?`<b>${FAM.msg}</b>`:FAM.on&&FAM.last&&!who()?'<button class="btn go" data-f="save" style="color:#fff6e2">Sign in to save this score</button>':'';
const famShow=t=>{FAM.msg=t;const e=$('famRow');if(e)e.innerHTML=famRow()};
function famScore(score,mode){const d=new Date(),p=n=>String(n).padStart(2,'0');FAM.msg='';
FAM.last={table:mode,e:{id:d.getTime()+'-'+Math.random().toString(36).slice(2,8),score,d:`${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}`}};if(who())famQueue()}
function famQueue(){if(!FAM.last||!who())return;FAM.pend.push({p:who(),...FAM.last});keep();FAM.msg='Saving to the family table…';famFlush()}
async function famFlush(){if(FAM.busy||!FAM.on||!who())return;FAM.busy=true;
for(;;){const q=FAM.pend.find(x=>x.p===who());if(!q)break;const drop=()=>{FAM.pend=FAM.pend.filter(x=>x!==q);keep()},mine=FAM.last?.e.id===q.e.id;
try{const r=await OFEK.api('/api/tables?app=scoundrel',{method:'POST',quiet:true,body:{table:q.table,entries:[q.e]}});drop();
const i=(r.entries||[]).findIndex(x=>x.id===q.e.id);if(mine)famShow(i<0?'Not in the family top 10 this time.':`Number ${i+1} in the family table.`)}
catch(e){if(e.code===400){drop();continue}if(mine)famShow('No connection. The score will be sent later.');break}}
FAM.busy=false}
async function famOpen(m){const seg=`<h2 id="dt">Family table</h2><div class="seg">${['normal','hard'].map(k=>`<button class="btn ${k=='hard'?'red':'go'}" data-f="${k}" aria-pressed="${k==m}">${k=='hard'?'Hard':'Normal'}</button>`).join('')}</div>`,
foot=`<div class="row"><button class="btn" data-f="login-${m}">${who()?'Player: '+esc(who()):'Sign in'}</button><button class="btn" data-x>Close</button></div>`;
const tk=FAM.view={},show=h=>{if(FAM.view===tk&&dlg.open)open(seg+h+foot)};open(seg+'<p>Loading…</p>'+foot);
let t;try{t=(await OFEK.api('/api/tables?app=scoundrel',{quiet:true})).tables||{}}catch(e){show(e.code===401||e.code===403?'<p>Sign in to see the family table.</p>':'<p>No connection right now.</p>');return}
const a=t[m]||[];show(a.length?`<table class="fam"><tr><th></th><th>Player</th><th>Score</th><th>Date</th></tr>${a.map((x,i)=>`<tr${x.name===who()?' class="me"':''}><td>${i+1}</td><td><bdi>${esc(x.name)}</bdi></td><td>${num(+x.score)}</td><td>${esc((x.d||'').slice(8,10)+'/'+(x.d||'').slice(5,7))}</td></tr>`).join('')}</table><p>Best 10 runs from every device. Runs that ended in defeat have a score below zero.</p>`:'<p>No scores here yet. Be the first.</p>')}
// the login screen cannot show above an open dialog, so the dialog is closed first (the click handler did that) and opened again after
async function famAct(f){if(f=='save'){if(await OFEK.ensure())famQueue();if(S.over)end()}
else if(f.startsWith('login-')){await OFEK.login({switch:true});famFlush();famOpen(f.slice(6))}else famOpen(f)}
if(window.OFEK){OFEK.ready.then(ok=>{FAM.on=ok;famFlush();famShow(FAM.msg)});OFEK.onPlayer(()=>famFlush());
addEventListener('online',()=>OFEK.online&&famFlush())}

/* ---------- sound and input ---------- */'''
rep('/* ---------- sound and input ---------- */', FAM)
rep("if(b.dataset.m)start(b.dataset.m)", "FAM.view=null;if(b.dataset.m)start(b.dataset.m);if(b.dataset.f)famAct(b.dataset.f)")
rep("if(S.over.rec)s.best=score;hist=[];", "if(S.over.rec)s.best=score;hist=[];famScore(score,S.mode);")
FB = '<div class="row"><button class="btn" data-f="%s">Family table</button></div>'
rep("<b>New best score.</b>':''}</p>${modes}", "<b>New best score.</b>':''}</p><p id=\"famRow\">${famRow()}</p>${modes}" + FB % '${S.mode}')
rep("<p>Saved on this device only.</p>", "<p>Saved on this device only.</p>" + FB % '${S.mode}')
open(P, 'w', encoding='utf-8').write(s)
print('scoundrel family table ok')
