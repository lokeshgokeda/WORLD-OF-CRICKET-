import sys
from lib import *
url=sys.argv[1]; mode=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':780}); pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)[:200])); pg.on("console",lambda m:errs.append(m.text[:200]) if m.type=="error" else None)
    pg.goto(url); pg.wait_for_timeout(4000); openmode(pg,mode)
    if pg.query_selector("#v72g"): venue_go(pg)
    pg.wait_for_timeout(700); pg.evaluate("()=>{const g=document.getElementById('v63go');g&&g.click()}"); pg.wait_for_timeout(900)
    for i in range(6): pg.evaluate(ADV); pg.wait_for_timeout(300)
    role=pg.evaluate("()=>CP.S.role")
    pg.evaluate("()=>CP66.auto(true)")
    seq=[]
    for i in range(130):
        pg.wait_for_timeout(1000)
        if i%10==9: seq.append(pg.evaluate("()=>[CP.S.role,CP.S.phase,CP.S.balls,CP.S.runs,CP.S.wk]"))
    print(url.split('/')[-3] if 'base' in url else 'new',mode,'start role',role,seq[-1],'errs',errs[:2],flush=True); b.close()
