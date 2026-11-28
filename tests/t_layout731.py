"""HUD layout checks at 360x640, 390x780, 780x360, 1024x768, 1440x900 (real rendering, real time)."""
from lib import *
import sys
VPS=[(360,640),(390,780),(780,360),(1024,768),(1440,900)]
PROBE='''()=>{const W=innerWidth,H=innerHeight,land=W>H;
 const vis=e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return r.width>1&&r.height>1&&cs.display!=='none'&&cs.visibility!=='hidden'&&parseFloat(cs.opacity)>.05&&r.bottom>0&&r.right>0&&r.left<W&&r.top<H};
 const box=e=>{const r=e.getBoundingClientRect();return{l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}};
 const name=e=>(e.id||e.className||e.tagName).toString().slice(0,30);
 const taps=[...document.querySelectorAll('#pauseBtn,#menuBtn,#v66auto,#hitBtn,#runBtn,#v55Run,#v55Stay,#bowlBtn,#hud button,#acts button,#pad button,#dirPad button,#v71Shots button,#v17Shot button')].filter(vis);
 const seen=new Set(),T=[];taps.forEach(e=>{if(seen.has(e))return;seen.add(e);T.push([name(e),box(e),(e.innerText||'').slice(0,12)])});
 const small=T.filter(x=>Math.min(x[1].w,x[1].h)<43.5).map(x=>x[0]+' '+Math.round(x[1].w)+'x'+Math.round(x[1].h));
 const ov=[];for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i][1],b=T[j][1];const ix=Math.min(a.r,b.r)-Math.max(a.l,b.l),iy=Math.min(a.b,b.b)-Math.max(a.t,b.t);if(ix>4&&iy>4)ov.push(T[i][0]+'~'+T[j][0])}
 /* pitch zone: where ball and pitch are */
 const z=land?{l:W*.40,r:W*.60,t:H*.30,b:H*.92}:{l:W*.36,r:W*.64,t:H*.46,b:H*.80};
 const cover=[];document.querySelectorAll('body *').forEach(e=>{if(e.closest('#overlay')||e.closest('#joy')||e.closest('#bpad')||e.id==='game'||e.tagName==='CANVAS'||/^(v731g|v731vig|v731t|v731c|v731ro|v731p|toast|comm|msg|v55T)$/.test(e.id))return;
   const cs=getComputedStyle(e);if(cs.position!=='fixed'&&cs.position!=='absolute')return;if(!vis(e))return;if(cs.pointerEvents==='none'&&!(e.innerText||'').trim())return;
   if(e.children.length&&!(e.innerText||'').trim())return;const r=box(e);if(r.w>W*.95&&r.h>H*.5)return;
   const ix=Math.min(r.r,z.r)-Math.max(r.l,z.l),iy=Math.min(r.b,z.b)-Math.max(r.t,z.t);if(ix>6&&iy>6&&(e.innerText||'').trim())cover.push(name(e)+' "'+(e.innerText||'').trim().slice(0,18).replace(/\\n/g,' ')+'" '+Math.round(ix)+'x'+Math.round(iy))});
 /* score strip: first fixed text element near the top that shows runs/wickets */
 let strip=null;document.querySelectorAll('body *').forEach(e=>{if(strip)return;const r=box(e);if(r.t<130&&vis(e)&&/\\d+\\s*\\/\\s*\\d+/.test(e.innerText||'')&&(e.innerText||'').length<140&&getComputedStyle(e).position==='fixed'){strip=e}});
 let lines=null,sid=null;if(strip){const rg=document.createRange();rg.selectNodeContents(strip);const tops=new Set();[...rg.getClientRects()].forEach(q=>{if(q.height>3&&q.width>3)tops.add(Math.round(q.top/4))});lines=tops.size;sid=name(strip)+' '+JSON.stringify((strip.innerText||'').slice(0,40))}
 const sa=getComputedStyle(document.documentElement);
 return{W,H,small,ov,cover,lines,sid,hscroll:document.documentElement.scrollWidth>W+1,n:T.length,taps:T.map(x=>x[0])}}'''
with sync_playwright() as p:
    for w,h in VPS:
        b,pg,errs=boot(p,w,h); openmode(pg,"quick")
        if pg.query_selector("#v72g"): venue_go(pg)
        pg.wait_for_timeout(600); pg.evaluate("()=>{const g=document.getElementById('v63go');g&&g.click()}"); pg.wait_for_timeout(800)
        for i in range(4): pg.evaluate(ADV); pg.wait_for_timeout(300)
        for i in range(40):
            if not pg.evaluate("()=>{const c=document.getElementById('v62C');return !!c&&c.classList.contains('on')}"): break
            pg.wait_for_timeout(250)
        pg.wait_for_timeout(800)
        for state in ["ready","delivery"]:
            if state=="delivery":
                pg.evaluate("()=>CP66.auto(false)"); 
                for i in range(60):
                    if pg.evaluate("()=>CP.S.phase")=="delivery": break
                    pg.wait_for_timeout(100)
            r=pg.evaluate(PROBE)
            tag=f"{w}x{h}/{state}"
            rec(tag+": tap targets >=44px",not r['small'],r['small'])
            rec(tag+": controls do not overlap",not r['ov'],r['ov'])
            rec(tag+": score strip <=2 lines",r['lines'] is None or r['lines']<=2.2,(r['lines'],r['sid']))
            rec(tag+": nothing covers pitch zone",not r['cover'],r['cover'][:4])
            rec(tag+": no horizontal scroll",not r['hscroll'])
        pg.screenshot(path=f"/tmp/shots/lay_{w}x{h}.png")
        rec(f"{w}x{h}: no JS errors",not errs,errs[:2]); b.close()
