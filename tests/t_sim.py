from lib import *
with sync_playwright() as p:
    b,pg,errs=boot(p)
    cap=pg.evaluate("()=>{const L=CP72.LV,C=CP72.CAP,bad=[];for(const n of CP72.LVN)for(const k of Object.keys(C))if(L[n][k]>C[k]+1e-9)bad.push(n+'.'+k);return bad}")
    rec("home modifiers never exceed the hard caps (all levels)",not cap,cap)
    r=pg.evaluate("()=>CP72.simBatch(5000,'NORMAL',{})")
    rec("5000 simulated T20 fixtures, NORMAL: home wins 55-62% (decisive)",55<=r["homePct"]<=62,json.dumps(r))
    r2=pg.evaluate("()=>CP72.simBatch(5000,'OFF',{})")
    rec("same sample with Home Advantage OFF is ~50%",47<=r2["homePct"]<=53,json.dumps(r2))
    rl=pg.evaluate("()=>CP72.simBatch(5000,'LOW',{})"); rh=pg.evaluate("()=>CP72.simBatch(5000,'HIGH',{})")
    rec("LOW < NORMAL < HIGH home win rates",rl["homePct"]<r["homePct"]<rh["homePct"],f"LOW={rl['homePct']} NORMAL={r['homePct']} HIGH={rh['homePct']}")
    # ODI sample
    ro=pg.evaluate("()=>CP72.simBatch(1500,'NORMAL',{fmt:'ODI',overs:50})"); rec("1500 simulated ODI fixtures, NORMAL (info)",ro["homePct"]>50,json.dumps(ro))
    base=pg.evaluate("()=>CP72.simRate(6000,'OFF',null)"); bt=pg.evaluate("()=>CP72.simRate(6000,'NORMAL','bat')")
    up=(bt["rr"]/base["rr"]-1)*100
    rec("NORMAL: home batting scoring rate uplift is +5% to +8%",5<=up<=8,f"{up:.2f}% (base {base['rr']:.3f} rpo -> {bt['rr']:.3f} rpo)")
    # neutral venue through the real V71 sim path: teams with no franchise ground => neutral, ~50%
    ne=pg.evaluate("""()=>{let a=0,bw=0,home=0;const A={id:'XA',short:'XAA',name:'X A',kit:'#fff',str:82},B={id:'XB',short:'XBB',name:'X B',kit:'#000',str:82};for(let i=0;i<4000;i++){const r=CP.V71.simMatch(A,B,20,'T20');if(r.v72.home)home++;if(r.win===A)a++;else if(r.win===B)bw++}return{homeFlagged:home,aWins:a,bWins:bw,aPct:Math.round(a/(a+bw)*1000)/10}}""")
    rec("neutral-venue fixtures (no team at home): no bonus, ~50%",ne["homeFlagged"]==0 and 47<=ne["aPct"]<=53,json.dumps(ne))
    # the real tournament path: SIM LEAGUE, home teams win more, records written to cp_v72
    out=pg.evaluate("""()=>{let h=0,n=0;const run=()=>{CP.V71.tour.start(['CSK','DC','GT','KKR','LSG','MI','PBKS','RR'],'MI',2);const T=CP.V71.tour.get();
      /* sim every league round through the game's own tournament code (simFx -> V71.simMatch) */
      document.querySelector('#v71ta').click();return CP.V71.tour.get()};
      const orig=CP.V71.simMatch;let log=[];CP.V71.simMatch=function(a,b,o,f){const r=orig.apply(this,arguments);if(r.v72&&r.v72.tag==='tour'&&r.win){n++;if(r.win.id===r.v72.home)h++}return r};
      for(let i=0;i<60;i++)run();CP.V71.simMatch=orig;return{n,h,pct:Math.round(h/n*1000)/10,keys:Object.keys(CP72.cfg.vs).length}}""")
    rec("tournament SIM LEAGUE x60 (1680 fixtures at home grounds) through the game's own code",out["n"]>=1500 and 52<=out["pct"]<=64,json.dumps(out))
    rec("team-vs-venue records written to cp_v72",out["keys"]>10 and pg.evaluate("()=>!!localStorage.getItem('cp_v72')"),out["keys"])
    # series SIM MATCH path
    sr=pg.evaluate("""()=>{let h=0,n=0,hs=[];for(let i=0;i<400;i++){CP.V71.cfg.series={n:3,fmt:'T20',overs:20,me:'SRH',op:'RCB',games:[],done:false,winner:null,v72:{venue:'HA'}};CP.V71.series.hub();
      for(let g=0;g<2;g++){const before=CP.V71.cfg.series.games.length;document.querySelector('#v71ss').click();const gm=CP.V71.cfg.series.games[before];
        if(!gm||!gm.w)continue;const homeSide=g%2===0?'H':'A';n++;if(gm.w===homeSide)h++}}return{n,h,pct:Math.round(h/n*1000)/10}}""")
    rec("series SIM MATCH x800 (home & away alternating): home side wins more",sr["pct"]>52,json.dumps(sr))
    # par nudge from venue records
    pn=pg.evaluate("""()=>{const c=CP72.mkCtx({mode:'quick',g:'wankhede',p:'AUTO',home:null,teams:{H:{id:'ZZ1',short:'ZZ1',name:'ZZ1',kit:'#fff'},A:{id:'ZZ2',short:'ZZ2',name:'ZZ2',kit:'#000'}},overs:20,fmt:'T20'});
      const before=CP72.parScore(c,20).par;for(let i=0;i<4;i++){CP72.cfg.vs['ZZ1|wankhede']={m:4,w:2,l:2,t:0,rs:4*210,inn:4}}const after=CP72.parScore(c,20);delete CP72.cfg.vs['ZZ1|wankhede'];return{before,after:after.par,nudge:after.nudge}}""")
    rec("team-vs-venue history nudges the par score (capped +/-6%)",pn["after"]>pn["before"] and pn["nudge"]<=6.0,json.dumps(pn))
    rec("no JS errors in simulation tests",not errs,errs[:3])
    b.close()
json.dump(RES,open("res_sim.json","w"))
