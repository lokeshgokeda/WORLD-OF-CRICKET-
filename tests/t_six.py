import os
from lib_fast import *
exec(open('t_par_m.py').read().split("DRV='''")[1].join(["DRV='''",""]).split("with sync_playwright")[0]) if False else None
src=open('t_par_m.py').read(); DRV=src.split("DRV='''")[1].split("'''")[0]
with sync_playwright() as p:
    for attempt in range(6):
        b,pg,errs=boot_fast(p,390,780); pg.evaluate("()=>{CP.cfg.overs=20}"); start_mode(pg,"quick",pitch="ROAD")
        if pg.evaluate("()=>CP.S.role")=="bat": break
        b.close()
    pg.evaluate("()=>{window.__S=[];const c=CP.Match.commit;CP.Match.commit=function(r){const g=CP731.last.g||{};__S.push([r.runs,r.w?1:0,g.grade,g.carry?1:0,g.mishit?1:0]);return c.apply(this,arguments)}}")
    pg.evaluate("s=>{("+DRV+")(s)}",0.09)
    play_watch(pg,"S.balls>=48",500)
    import collections
    c=collections.Counter()
    for r,w,g,ca,mi in pg.evaluate("()=>__S"): c[(g,'carry' if ca else '', 'six' if r==6 else 'four' if r==4 else 'W' if w else 'other')]+=1
    for k,v in sorted(c.items(),key=lambda x:str(x)): print(k,v)
    b.close()
