"""Timing grades per difficulty + good-timing-never-random-bowled + mishits, on the real game code (virtual clock)."""
from lib_fast import *
import random,collections
src=open('t_v731_logic.py').read(); TR=src.split("TRIAL='''")[1].split("'''")[0].replace('async=0;','')
with sync_playwright() as p:
    b,pg,errs=boot_fast(p,390,780); start_mode(pg,'quick')
    pg.evaluate('()=>{window.__trial='+TR+'}')
    def trial(t,d,k):
        r=pg.evaluate('a=>__trial(a[0],a[1],a[2])',[t,d,k])
        if modal_txt(pg): pg.evaluate(ADV)
        return r
    G={d:collections.Counter() for d in ["EASY","NORMAL","HARD"]}
    for d in G:
        for t in [0,.02,.05,.08,.11,.14,.2,-.02,-.05,-.08,-.11,-.14,-.2]:
            r=trial(t,d,'straight')
            if r: G[d][r['gr']]+=1
        print(d,dict(G[d]),flush=True)
    rec("all four grades appear on Medium",all(G['NORMAL'][g]>0 for g in ["PERFECT","GOOD","EARLY","LATE"]),dict(G['NORMAL']))
    pg_=lambda d:G[d]['PERFECT']+G[d]['GOOD']
    rec("Easy gives at least as many PERFECT/GOOD as Hard",pg_('EASY')>=pg_('HARD'),{d:pg_(d) for d in G})
    o=collections.Counter(); 
    for i in range(120):
        r=trial(random.choice([0,.02,.05,.08,.1,.16,.2,-.04,-.08,-.12,-.18]),random.choice(["NORMAL","HARD"]),random.choice(["straight","cover","loft","pull","flick"]))
        if not r: continue
        good=r['gr'] in("PERFECT","GOOD"); o['n']+=1; o['good']+=good; o['red']+=r['red']; o['mishit']+=1 if r['mis'] else 0
        if good and r['res'] and r['res']['w'] and 'BOWLED' in str(r['res']['w']) and 'edge' in str(r['kind']): o['good_edge_bowled']+=1
    print(dict(o),flush=True)
    rec("trials ran",o['n']>=60,dict(o))
    rec("good/perfect timing never gives edge-bowled",o['good_edge_bowled']==0,dict(o))
    rec("errors",not errs,errs[:3]); b.close()
