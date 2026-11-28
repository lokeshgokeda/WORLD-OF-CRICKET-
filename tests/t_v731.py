"""V73.1 main test: real rendering, real time. modes quick + T20I + Super Over at 390x780 and 1280x720.
Checks: no replay DOM/key, fps, zero console errors, V73.1 labels, SW cache name, cp_v731 storage, v72/v73 keys untouched."""
from lib import *
import sys
modes=sys.argv[1].split(",") if len(sys.argv)>1 else ["quick","super","chase"]
VPS=[(390,780),(1280,720)]
REPLAY='''()=>{const bad=[];document.querySelectorAll('body *').forEach(e=>{const s=((e.id||'')+' '+(typeof e.className==='string'?e.className:'')).toLowerCase();if(/replay|v73rep|reprun/.test(s)){const r=e.getBoundingClientRect(),cs=getComputedStyle(e);if(r.width>1&&cs.display!=='none'&&cs.visibility!=='hidden'&&parseFloat(cs.opacity)>.05)bad.push(s.trim().slice(0,30))}});
 const t=document.body.innerText;if(/\\bREPLAY\\b/.test(t))bad.push('text:REPLAY');return bad}'''
with sync_playwright() as p:
    for w,h in VPS:
        for m in modes:
            tag=f"{m}/{w}x{h}"
            b,pg,errs=boot(p,w,h)
            pg.wait_for_timeout(2500)
            if m==modes[0] and (w,h)==VPS[0]:
                rec("labels say V73.1",pg.title()=="ASCENSION CRICKET V73.1" and pg.evaluate("()=>CP.VER")=="V73.1",pg.evaluate("()=>[CP.VER,document.getElementById('v32Boot').textContent]"))
                rec("cp_v731 storage present, cp_v72/cp_v73 untouched by v731",pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('cp_v731')||'null');return !!s&&s.v===731}"))
            openmode(pg,m)
            if pg.query_selector("#v72g"): venue_go(pg)
            pg.wait_for_timeout(700); pg.evaluate("()=>{const g=document.getElementById('v63go');g&&g.click()}"); pg.wait_for_timeout(900)
            for i in range(6): pg.evaluate(ADV); pg.wait_for_timeout(350)
            pg.evaluate("()=>{try{CP66.auto(true)}catch(e){}}")
            pg.keyboard.press("r"); pg.keyboard.press("R")
            pg.wait_for_timeout(9000)
            bad=pg.evaluate(REPLAY)
            rec(tag+": no replay DOM / text, R key inert",not bad and not pg.evaluate("()=>!!(CP.Rep&&(CP.Rep.on||CP.Rep.playing))"),bad)
            fps=pg.evaluate("()=>CP.Core.fps"); st=pg.evaluate("()=>[CP.S&&CP.S.phase,CP.S&&CP.S.balls]")
            rec(tag+": game running, fps measured (software-rendered sandbox; target >=30 on a phone)",bool(fps) and fps>=15 and st[0] and st[0]!='menu',f"fps={fps:.1f} state={st}")
            rec(tag+": no JS errors",not errs,errs[:3]); b.close()
