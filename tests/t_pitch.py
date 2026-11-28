from lib import *
PHY="""()=>{const S=CP.S;S.role='bowl';S.phase='delivery';const sample=(le,t,N)=>{let turn=0,seam=0,vy=0,vz=0,bx=0;for(let i=0;i<N;i++){
  const sp=CP.Bowl.spec(2,le,t,.8,0);CP.Ball.launch(sp);const b=CP.Ball.b;let g=0,vx0=0;
  while(!b.bounced&&g++<3000){vx0=b.vx;CP.Ball.step(0.004)}
  turn+=Math.abs(b.vx-vx0);vy+=b.vy;vz+=b.vz;bx+=Math.abs(b.bx);b.live=false}
  return{dvx:turn/N,vy:vy/N,vz:vz/N}};
  return{spin:sample(2,3,300),seam:sample(2,2,300),fast:sample(2,0,300)}}"""
with sync_playwright() as p:
    b,pg,errs=boot(p)
    R_={}
    for pt in ["ROAD","DRY","GREEN","BOUNCY","SLOW","TURNER","WORN"]:
        pg.evaluate("()=>CP.UI.menu()"); openmode(pg,"quick"); venue_go(pg,"wankhede",pt,"NEUTRAL")
        pg.evaluate("()=>CP.Match.begin('bat',0)"); pg.wait_for_timeout(200)
        R_[pt]=pg.evaluate(PHY)
        print(pt,{k:{a:round(v,3) for a,v in d.items()} for k,d in R_[pt].items()},flush=True)
    sp=lambda k:R_[k]["spin"]["dvx"]; se=lambda k:R_[k]["seam"]["dvx"]; vy=lambda k:R_[k]["fast"]["vy"]; vz=lambda k:abs(R_[k]["fast"]["vz"])
    rec("SPIN: Dusty Turner turns more than Dry, Dry more than Flat Road",sp("TURNER")>sp("DRY")>sp("ROAD"),f"turner={sp('TURNER'):.3f} dry={sp('DRY'):.3f} road={sp('ROAD'):.3f}")
    rec("SPIN: Used/Worn turns more than Flat Road",sp("WORN")>sp("ROAD"),f"worn={sp('WORN'):.3f}")
    rec("SEAM: Green/Seam gives more sideways seam movement than Flat Road and Slow",se("GREEN")>se("ROAD") and se("GREEN")>se("SLOW"),f"green={se('GREEN'):.3f} road={se('ROAD'):.3f} slow={se('SLOW'):.3f}")
    rec("BOUNCE: Bouncy bounces higher than Slow/Low and Flat Road",vy("BOUNCY")>vy("ROAD")>vy("SLOW"),f"bouncy={vy('BOUNCY'):.3f} road={vy('ROAD'):.3f} slow={vy('SLOW'):.3f}")
    rec("PACE: Bouncy keeps more pace off the pitch than Slow/Low",vz("BOUNCY")>vz("SLOW"),f"bouncy={vz('BOUNCY'):.3f} slow={vz('SLOW'):.3f} road={vz('ROAD'):.3f}")
    rec("no JS errors in pitch tests",not errs,errs[:3])
    b.close()
json.dump(RES,open("res_pitch.json","w"))
