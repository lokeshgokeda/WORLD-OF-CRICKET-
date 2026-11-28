"""V73.1 logic tests on REAL game code (virtual clock harness)."""
from lib_fast import *
import sys,json
TRIAL='''async=0;(dtT,diff,key)=>{const S=CP.S;S.diff=diff;CP.Core.clear();S.phase='ready';S.wk=0;S.balls=3;S.over=false;S.runs=S.runs||0;
 CP.Bowl.aiDeliver();let g=0;if(dtT<-.05)CP.bat.x=1.4;else CP.bat.x=0;
 while(g++<400){__vt.adv(16);const b=CP.Ball.b;if(S.phase==='delivery'&&b.live){const dt=(b.z-1.6)/Math.abs(b.vz);if(dt<=dtT){break}}}
 const b=CP.Ball.b;if(!(S.phase==='delivery'&&b.live))return null;
 window.__c=null;const cm=CP.Match.commit;CP.Match.commit=function(r){if(!window.__c)window.__c={r:r.runs,w:r.w||null,l:r.label};return cm.apply(this,arguments)};
 const dtA=(b.z-1.6)/Math.abs(b.vz);CP.In.aimDir=0;CP.Bat.press(key);const gr=CP731.last.g&&CP731.last.g.grade;const kind=CP731.last.g&&CP731.last.g.kind;const mis=CP731.last.g&&CP731.last.g.mishit;const red=CP731.last.g&&CP731.last.g.redirected|0;
 __vt.adv(3500);CP.Match.commit=cm;const c=window.__c;return {dt:+dtA.toFixed(3),gr,kind,mis,red,res:c}}'''
def trial_fn(): return TRIAL.replace("async=0;","")
with sync_playwright() as p:
    b,pg,errs=boot_fast(p,390,780); start_mode(pg,"quick")
    # --- timing windows per difficulty ---
    pg.evaluate("()=>{window.__trial="+trial_fn()+"}")
    W={}
    for d in ["EASY","NORMAL","HARD"]:
        res=[]
        for t in [0,.03,.06,.10,.14,.20,-.03,-.06,-.10,-.14,-.20]:
            r=pg.evaluate("a=>__trial(a[0],a[1],a[2])",[t,d,"straight"])
            if r: res.append(r)
        W[d]={r['dt']:r['gr'] for r in res}
        print(d,{k:v for k,v in sorted(W[d].items())},flush=True)
    n=CP731=pg.evaluate("()=>({E:CP731.nums(CP731.PROF.EASY),M:CP731.nums(CP731.PROF.NORMAL),H:CP731.nums(CP731.PROF.HARD)})")
    print(n)
    rec("windows widen Easy>Medium>Hard",n['E']['perfectMs']>n['M']['perfectMs']>n['H']['perfectMs'] and n['E']['goodMs']>n['M']['goodMs']>n['H']['goodMs'],n)
    cnt=lambda d,g:sum(1 for v in W[d].values() if v==g)
    rec("grades produced (PERFECT/GOOD/EARLY/LATE) on Medium",all(cnt("NORMAL",g)>0 for g in["PERFECT","GOOD","EARLY","LATE"]),{g:cnt("NORMAL",g) for g in["PERFECT","GOOD","EARLY","LATE"]})
    rec("Easy grades more PERFECT/GOOD than Hard",cnt("EASY","PERFECT")+cnt("EASY","GOOD")>=cnt("HARD","PERFECT")+cnt("HARD","GOOD"))
    # --- good timing never yields a random bowled; mishits happen on poorer timing ---
    out={"good_bowled":0,"good_n":0,"poor_n":0,"poor_out":0,"mishit":0,"perfect_n":0,"red":0}
    import random
    for i in range(150):
        t=random.choice([0,.02,.05,.08,.1,.16,.2,-.04,-.08,-.12,-.18])
        r=pg.evaluate("a=>__trial(a[0],a[1],a[2])",[t,random.choice(["NORMAL","HARD"]),random.choice(["straight","cover","loft","pull","flick"])])
        if not r: continue
        out["red"]+=r["red"]
        if r["gr"] in("PERFECT","GOOD"):
            out["good_n"]+=1
            if r["res"] and r["res"]["w"] and "BOWLED" in str(r["res"]["w"]) and "edge" in str(r["kind"]): out["good_bowled"]+=1
        else:
            out["poor_n"]+=1
        if r["mis"]: out["mishit"]+=1
        if r["gr"]=="PERFECT":out["perfect_n"]+=1
    print(out,flush=True)
    rec("good/perfect timing: no random edge-bowled",out["good_bowled"]==0,out)
    rec("errors",not errs,errs[:3])
    b.close()
