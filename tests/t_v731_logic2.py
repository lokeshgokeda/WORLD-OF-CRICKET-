from lib_fast import *
import random
with sync_playwright() as p:
    b,pg,errs=boot_fast(p,390,780); start_mode(pg,"quick")
    # ---- bowling variety, 500 balls, bowlers rotating like real overs, phases and pitches cycled ----
    r=pg.evaluate('''()=>{const S=CP.S;const cnt={},byPh={PP:{},MID:{},DEATH:{}};let maxrun=0,run=0,prev=null,n=0,bad=0;S.lim=120;
      const PK=['ROAD','DRY','GREEN','BOUNCY','SLOW','TURNER','WORN'];
      for(let i=0;i<500;i++){S.phase='ready';S.balls=(i*5)%120;S.real.bw=((i/6)|0)%5;if(S.v72)S.v72.pitch=PK[((i/60)|0)%7];S.inn=0;CP.Core.clear();CP.Bowl.aiDeliver();
        const v=S.sp&&S.sp.v731;if(!v){bad++;continue}n++;const k=v.type;cnt[k]=(cnt[k]||0)+1;byPh[v.phase][k]=(byPh[v.phase][k]||0)+1;
        if(k===prev)run++;else run=1;prev=k;maxrun=Math.max(maxrun,run)}
      return {n,bad,cnt,maxrun,byPh}}''')
    print(json.dumps(r) if False else r,flush=True)
    types=["PACE","SWING","SEAM","OFFSPIN","LEGSPIN","YORKER","BOUNCER","SLOWER","WIDEYORK"]
    rec("variety: all 9 delivery types appear in 500 balls",all(r['cnt'].get(t,0)>0 for t in types),r['cnt'])
    rec("variety: never more than 3 identical in a row",r['maxrun']<=3,r['maxrun'])
    rec("variety: every ball tagged",r['bad']==0)
    dy=lambda ph:(r['byPh'][ph].get('YORKER',0)+r['byPh'][ph].get('WIDEYORK',0))/max(1,sum(r['byPh'][ph].values()))
    rec("variety: death has more yorkers than powerplay",dy('DEATH')>dy('PP')*1.5,{ph:round(dy(ph),2) for ph in['PP','MID','DEATH']})
    # ---- catches: possible, not guaranteed, vary with distance ----
    c=pg.evaluate('''()=>{const F=CP.Field,S=CP.S;S.diff='NORMAL';const bins={};let held=0,drop=0,tot=0;
      for(let i=0;i<4000;i++){const o={ang:Math.random()*360-180,v0:12+Math.random()*16,el:.5+Math.random()*.4,air:true};
        CP731.lastCatch=null;const res=F.resolve(o);const lc=CP731.lastCatch;if(lc){const k=Math.min(6,Math.floor(lc.d/1.5));(bins[k]=bins[k]||[0,0]);bins[k][1]++;if(res.t==='caught'){bins[k][0]++;held++}else drop++;tot++}}
      return {held,drop,tot,bins,st:CP731.catchStats}}''')
    print(c,flush=True)
    rate=c['held']/max(1,c['tot'])
    rec("catch rate strictly between 0% and 100%",0<rate<1,f"{rate:.2f} of {c['tot']}")
    bk=sorted(c['bins'].items(),key=lambda x:int(x[0]));rates=[v[0]/v[1] for k,v in bk if v[1]>=20]
    rec("catch rate falls with fielder distance",len(rates)>=2 and rates[0]>rates[-1],[round(x,2) for x in rates])
    p_near=pg.evaluate("()=>{const f=CP.Field.fs[3];const th=.6*1.05,sin2=Math.sin(2*th);const r=Math.hypot(f.x,f.y);const v=Math.sqrt(r*9.8/(.55*sin2));const a=Math.atan2(f.x,f.y)*180/Math.PI;return [CP731.catchP({v0:v,el:.6,ang:a},f,CP.S),CP731.catchP({v0:v*1.0,el:.6,ang:a+25},f,CP.S),CP731.catchP({v0:v+14,el:.6,ang:a},f,CP.S)].map(x=>[+x.p.toFixed(2),+x.d.toFixed(1)])}")
    rec("catch chance: lands on fielder > lands 25deg away",p_near[0][0]>p_near[1][0],p_near)
    rec("errors",not errs,errs[:3]); b.close()
