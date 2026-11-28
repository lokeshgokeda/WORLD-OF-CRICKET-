"""Par score with a HUMAN-LIKE batter model (timing noise sigma seconds, positioning noise), first innings only, real game code."""
import sys,os
from lib_fast import *
tag=sys.argv[1]; n=int(sys.argv[2]); sigma=float(sys.argv[3]); pitch=sys.argv[4]; diff=sys.argv[5]
DRV='''(sig)=>{const g=()=>{let u=0,v=0;while(!u)u=Math.random();while(!v)v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
 setInterval(()=>{const S=CP.S;if(!S)return;const b=CP.Ball&&CP.Ball.b;
  if(S.role==='bat'&&S.phase==='delivery'&&b&&b.live&&!b.swung){if(b._h==null){b._h=g()*sig;b._ex=g()*.14}CP.bat.x+=((b.x+b._ex)-CP.bat.x)*.35;
    const dt=(b.z-1.6)/Math.max(.1,Math.abs(b.vz));if(dt<=b._h&&dt>-.5)CP.Bat.press(CP.Bat.autoKey(b))}
  if(S.phase==='running'&&S.rp&&!S.rp.done&&!S.rp._h){S.rp._h=1;const t=document.querySelector('#v55Run small');const tg=t?t.textContent:'';
    if(/SAFE/.test(tg)&&Math.random()<.8)document.getElementById('v55Run').click();else if(document.getElementById('v55Stay'))document.getElementById('v55Stay').click()}},16)}'''
with sync_playwright() as p:
    for k in range(n):
        b,pg,errs=boot_fast(p,390,780,url=os.environ.get("GURL",URL))
        pg.evaluate("()=>{CP.cfg.overs=20}")
        start_mode(pg,"quick",pitch=pitch,diff=diff)
        pg.evaluate("s=>{("+DRV+")(s)}",sigma)
        ok,wd=play_watch(pg,"S.inn>=1||S.over||S.phase==='break'",1500)
        r=pg.evaluate("()=>({runs:CP.S.sc&&CP.S.sc.bat,wk:CP.S.wk,balls:CP.S.balls,lim:CP.S.lim,diff:CP.S.diff})")
        print(json.dumps({'tag':tag,'sigma':sigma,'k':k,'ok':ok,'wd':wd,'errs':len(errs),**r}),flush=True); b.close()
