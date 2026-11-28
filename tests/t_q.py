from lib import *
with sync_playwright() as p:
    b,pg,errs=boot(p)
    q=pg.evaluate("""()=>{let bad=0,mx=0,odi=0;for(let i=0;i<500;i++){const o=CP.V71.simInnings({fmt:'T20',quota:120,bat:80,bowl:80,names:CP.V71.roster('A'),bowlers:CP.V71.roster('B').slice(5,10),btLabel:'A',blLabel:'B'});const m=Math.max(...Object.values(o.bowl).map(x=>x.b));mx=Math.max(mx,m);if(m>24)bad++;
      const d=CP.V71.simInnings({fmt:'ODI',quota:300,bat:80,bowl:80,names:CP.V71.roster('A'),bowlers:CP.V71.roster('B').slice(5,10),btLabel:'A',blLabel:'B'});const md=Math.max(...Object.values(d.bowl).map(x=>x.b));if(md>60)odi++}return{bad,mx,odiBad:odi}}""")
    rec("bowler quota in 500 sim T20 + 500 sim ODI innings never exceeded (4 / 10 overs)",q["bad"]==0 and q["odiBad"]==0,json.dumps(q))
    # T20 wear slows: set wear through the engine's own setter
    openmode(pg,"quick"); venue_go(pg,"wankhede","ROAD","NEUTRAL"); pg.evaluate("()=>CP.Match.begin('bat',0)")
    r=pg.evaluate("""()=>{const S=CP.S;S.role='bowl';S.phase='delivery';const pt=S.real.pitch;const meas=()=>{let vz=0,vy=0;const N=200;for(let i=0;i<N;i++){const sp=CP.Bowl.spec(2,2,0,.8,0);CP.Ball.launch(sp);const b=CP.Ball.b;let g=0;while(!b.bounced&&g++<3000)CP.Ball.step(.004);vz+=Math.abs(b.vz);vy+=b.vy;b.live=false}return{vz:vz/N,vy:vy/N}};
      pt.wear=0;const fresh=meas();pt.wear=.6;const worn=meas();return{fresh,worn,w:pt.wear}}""")
    rec("T20 pitch slows slightly as it wears (pace and bounce fall, under 15%)",r["worn"]["vz"]<r["fresh"]["vz"] and r["worn"]["vy"]<r["fresh"]["vy"] and (1-r["worn"]["vz"]/r["fresh"]["vz"])<.15,json.dumps(r))
    rec("no JS errors",not errs,errs[:3])
    b.close()
json.dump(RES,open("res_q.json","w"))
