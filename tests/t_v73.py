"""V73: replay must never appear; next ball must start quickly; fps + console errors."""
from lib import *
import sys
MODES=sys.argv[1:] or ["quick"]
WATCH="""()=>{window.__w={rep:0,opens:0,keepSet:0,repBtn:0,balls:[],last:-1};
const R=CP.Rep,o=R.open;R.open=function(){window.__w.opens++;return o.apply(this,arguments)};
setInterval(()=>{const w=window.__w;if(CP.Rep.on)w.rep++;if(CP.Rep.keep)w.keepSet++;
 if(document.getElementById('repBtn')||document.getElementById('repbar')||document.getElementById('v71Rb')||document.getElementById('v35RepX'))w.repBtn++;
 const S=CP.S;if(S&&S.balls!==w.last){w.last=S.balls;w.balls.push(performance.now())}},50)}"""
FPS="""()=>new Promise(r=>{let n=0,t0=performance.now();function f(){n++;if(performance.now()-t0>3000)r(n/3);else requestAnimationFrame(f)}requestAnimationFrame(f)})"""
with sync_playwright() as p:
    for w,h,tag in((390,780,"390px"),(1280,720,"desktop")):
        for m in MODES:
            b,pg,errs=boot(p,w,h)
            openmode(pg,m)
            if pg.query_selector("#v72g"): venue_go(pg)
            pg.wait_for_timeout(800)
            pg.evaluate("()=>{const g=document.getElementById('v63go');g&&g.click()}")
            pg.evaluate(WATCH)
            pg.evaluate("()=>{if(window.CP66)CP66.auto(true)}")
            fps=pg.evaluate(FPS)
            S=play_out(pg,maxs=150)
            W=pg.evaluate("()=>window.__w")
            gaps=[round((W['balls'][i]-W['balls'][i-1])/1000,2) for i in range(1,len(W['balls']))]
            rec(f"{m}/{tag}: replay never on",W["rep"]==0 and W["opens"]==0 and W["keepSet"]==0,f"on={W['rep']} opens={W['opens']} keep={W['keepSet']}")
            rec(f"{m}/{tag}: no replay buttons/bars in DOM",W["repBtn"]==0)
            rec(f"{m}/{tag}: balls played",len(W["balls"])>6,f"{len(W['balls'])} balls, median gap {sorted(gaps)[len(gaps)//2] if gaps else None}s")
            rec(f"{m}/{tag}: fps",fps>20,round(fps,1))
            rec(f"{m}/{tag}: no JS errors",not errs,errs[:3]); b.close()
