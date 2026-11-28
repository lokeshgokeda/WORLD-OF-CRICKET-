from lib import *
with sync_playwright() as p:
    b,pg,errs=boot(p)
    for ov in (5,10,20):
        out=pg.evaluate("""(ov)=>{let h=0,n=0;const orig=CP.V71.simMatch;CP.V71.simMatch=function(a,b,o,f){const r=orig.apply(this,arguments);if(r.v72&&r.v72.tag==='tour'&&r.win){n++;if(r.win.id===r.v72.home)h++}return r};
          for(let i=0;i<60;i++){CP.V71.tour.start(['CSK','DC','GT','KKR','LSG','MI','PBKS','RR'],'MI',ov);document.querySelector('#v71ta').click()}CP.V71.simMatch=orig;return{n,h,pct:Math.round(h/n*1000)/10}}""",ov)
        rec(f"tournament SIM LEAGUE, {ov}-over matches, home win % (decisive)",True,json.dumps(out))
    b.close()
