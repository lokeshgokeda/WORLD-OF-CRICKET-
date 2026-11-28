import sys,statistics
from lib import *
import lib
url=sys.argv[1]
with sync_playwright() as p:
    res=[]
    for rep in range(2):
        b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':780}); pg=ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)[:200]))
        pg.goto(url); pg.wait_for_timeout(4000)
        openmode(pg,"quick")
        if pg.query_selector("#v72g"): venue_go(pg)
        pg.wait_for_timeout(700); pg.evaluate("()=>{const g=document.getElementById('v63go');g&&g.click()}"); pg.wait_for_timeout(900)
        for i in range(6): pg.evaluate(ADV); pg.wait_for_timeout(300)
        pg.evaluate("()=>{CP.Save.d.set.gfx='MEDIUM';V35.loadSettings();CP66.auto(true)}")
        s=[]
        for i in range(16):
            pg.wait_for_timeout(1000); s.append(pg.evaluate("()=>CP.Core.fps"))
        res.append(round(statistics.median([x for x in s[4:] if x]),1)); b.close()
    print(url.split('/')[-3] if 'base' in url else 'new',res,flush=True)
