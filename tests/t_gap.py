from lib_fast import *
GAP='''()=>{window.__g={c:[],r:[]};const cm=CP.Match.commit;CP.Match.commit=function(r){window.__g.c.push([CP.Core.t,!!(r&&r.w)]);return cm.apply(this,arguments)};
let prev='';setInterval(()=>{const ph=CP.S&&CP.S.phase;if(ph!==prev){if(ph==='runup')window.__g.r.push(CP.Core.t);prev=ph}},10)}'''
with sync_playwright() as p:
    for mode in ["quick","chase","super"]:
        for attempt in range(6):
            b,pg,errs=boot_fast(p,390,780); start_mode(pg,mode)
            if pg.evaluate("()=>CP.S.role")=="bat": break
            b.close()
        pg.evaluate(GAP); pg.evaluate('()=>CP66.auto(true)'); play_until(pg,'S.over',400)
        g=pg.evaluate('()=>window.__g'); gaps=[]
        for c,w in g['c']:
            nx=[r for r in g['r'] if r>c]
            if nx: gaps.append((round(nx[0]-c,2),w))
        nw=sorted(x for x,w in gaps if not w and x<3); ww=sorted(x for x,w in gaps if w and x<3)
        rec(f"{mode}: gap normal ~0.6s",nw and .5<=nw[len(nw)//2]<=.8,f"n={len(nw)} med={nw[len(nw)//2] if nw else None}")
        rec(f"{mode}: gap wicket ~1.0s",(not ww) or .9<=ww[len(ww)//2]<=1.2,f"n={len(ww)} {ww[:4]}")
        rec(f"{mode}: no errors",not errs,errs[:2]); b.close()
