import sys
from lib_fast import *
url=sys.argv[1]
with sync_playwright() as p:
    b,pg,errs=boot_fast(p,390,780,url=url,stub=(len(sys.argv)<3)); start_mode(pg,"quick"); pg.evaluate("()=>CP66.auto(true)")
    last=None
    for i in range(160):
        adv(pg,1000)
        if modal_txt(pg): pg.evaluate(ADV)
        if i%20==19: print(i,pg.evaluate("()=>[CP.S.inn,CP.S.phase,CP.S.balls,CP.S.runs,CP.S.wk,CP.S.role,CP.Core.q.length]"),flush=True)
    print(errs[:2]); b.close()
