from lib_fast import *
import re
RT=open('t_v731_run.py').read().split("RT='''")[1].split("'''")[0]
with sync_playwright() as p:
    b,pg,errs=boot_fast(p,390,780); start_mode(pg,"quick")
    pg.evaluate("()=>{window.__rt="+RT+"}")
    adv(pg,300)
    pg.evaluate("()=>{CP.Core.clear();CP.S.phase='shot'}")
    r=None
    for i in range(12):   # until one genuine run-out lands (Keeper is a near-certain run-out)
        pg.evaluate("()=>{CP.Core.clear();CP.S.over=false;CP.S.phase='shot'}")
        r=pg.evaluate("a=>__rt('Keeper',6.0,true)",None)
        if r['c'] and r['c']['w']=='RUN OUT': break
    S=pg.evaluate("()=>({wk:CP.S.wk,balls:CP.S.balls,runs:CP.S.runs})"); print('after forced run-out',S,flush=True)
    rec("exactly one wicket recorded by the run-out",S['wk']==1,S)
    pg.evaluate("()=>CP66.auto(true)")
    t=''
    for i in range(900):
        adv(pg,1000); t=modal_txt(pg)
        if re.search(r'YOU WIN|AI WINS|TIED|YOU LOSE',t) and re.search(r'REMATCH|MENU',t): break
        if t: pg.evaluate(ADV)
        if i%100==99: print('...',pg.evaluate("()=>[CP.S.inn,CP.S.phase,CP.S.balls,CP.S.runs,CP.S.wk,CP.S.role]"),t[:50],flush=True)
    t=modal_txt(pg); print('end:',t[:100],flush=True)
    rec("match reaches a sane result",bool(re.search(r'WIN|WINS|TIED|LOSE',t)) and 'by -' not in t,t[:90])
    bts=pg.evaluate("()=>[...document.querySelectorAll('#modal button')].filter(b=>b.offsetParent).map(b=>b.innerText.trim())"); print(bts,flush=True)
    btn=pg.evaluate("()=>{const b=[...document.querySelectorAll('#modal button')].find(b=>/SCORE|CARD|BATTING|FULL/i.test(b.innerText)&&b.offsetParent);if(b){b.click();return b.innerText}return null}")
    adv(pg,600)
    full=pg.evaluate("()=>document.querySelector('#modal').innerText")
    m=re.findall(r'[^\n]*run out[^\n]*',full,re.I)
    rec("scorecard opened",btn is not None,btn)
    rec("scorecard dismissal text says run out",len(m)>0,m[:3])
    print(full[:600].replace('\n',' | '),flush=True)
    rec("errors",not errs,errs[:3]); b.close()
