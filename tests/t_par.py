import sys
from lib_fast import *
seed=sys.argv[1]; n=int(sys.argv[2]); pitch=sys.argv[3] if len(sys.argv)>3 else "ROAD"; diff=sys.argv[4] if len(sys.argv)>4 else "NORMAL"
with sync_playwright() as p:
    for k in range(n):
        import os; b,pg,errs=boot_fast(p,390,780,url=os.environ.get("GURL",URL))
        pg.evaluate("()=>{CP.cfg.overs=20}")
        start_mode(pg,"quick",pitch=pitch,diff=diff)
        pg.evaluate("()=>CP66.auto(true)")
        ok,wd=play_watch(pg,"S.inn>=1||S.over||S.phase==='break'",1200)
        r=pg.evaluate("()=>({runs:CP.S.sc&&CP.S.sc.bat,wk:CP.S.wk,balls:CP.S.balls,inn:CP.S.inn,runsNow:CP.S.runs,lim:CP.S.lim,pitch:CP.S.v72&&CP.S.v72.pitch,diff:CP.S.diff})")
        print(json.dumps({'seed':seed,'k':k,'ok':ok,'wd':wd,'errs':len(errs),**r}),flush=True); b.close()
