from lib_fast import *
RT='''(name,tf,go)=>{const S=CP.S;CP.Core.clear();S.phase='shot';S.rp=null;S.over=false;S.role='bat';
 const f=CP.Field.fs.find(x=>x.n===name);window.__c=null;const cm=CP.Match.commit;CP.Match.commit=function(r){if(!window.__c)window.__c={r:r.runs,w:r.w||null};return cm.apply(this,arguments)};
 CP.Match.running({t:'runs',runs:1,tf,who:f,len:20},{ang:0},{sh:'Drive'});__vt.adv(160);
 const call=document.getElementById('v731c');const callTxt=call&&call.classList.contains('on')?call.textContent:null;
 const tag=document.querySelector('#v55Run small')&&document.querySelector('#v55Run small').textContent;
 if(go)document.getElementById('v55Run').click();else document.getElementById('v55Stay').click();
 const after=document.getElementById('v731c').textContent;
 __vt.adv(3000);CP.Match.commit=cm;return {c:window.__c,callTxt,tag,after,ro:document.getElementById('v731ro').textContent}}'''
with sync_playwright() as p:
    b,pg,errs=boot_fast(p,390,780); start_mode(pg,"quick")
    pg.evaluate("()=>{window.__rt="+RT+"}")
    stats={}
    for nm in ["Keeper","Mid Off","Fine Leg"]:
        outs=0;runs=0;n=0;sample=None
        for i in range(40):
            pg.evaluate("()=>{CP.S.balls=3;CP.S.runs=10;CP.S.over=false;CP.S.phase='shot'}")
            r=pg.evaluate("a=>__rt(a[0],a[1],a[2])",[nm,6.0,True]); sample=sample or r
            if r['c']:
                n+=1
                if r['c']['w']=='RUN OUT':outs+=1
                else: runs+=r['c']['r']
        stats[nm]=(outs,n); print(nm,'run-outs',outs,'of',n,'sample',sample,flush=True)
    rate=lambda k:stats[k][0]/max(1,stats[k][1])
    rec("run-out chance rises with fielder closeness",rate("Keeper")>rate("Mid Off")>=rate("Fine Leg") and rate("Keeper")>rate("Fine Leg"),{k:round(rate(k),2) for k in stats})
    rec("run-outs are neither impossible nor certain (mid fielder)",0<rate("Mid Off")<1 or 0<rate("Fine Leg")<1,{k:round(rate(k),2) for k in stats})
    s=pg.evaluate("a=>__rt('Mid Off',6.0,true)",None) if False else None
    # call labels + stay path
    r=pg.evaluate("a=>__rt('Mid Off',6.0,false)",None)
    rec("STAY banks the runs (no run-out)",r['c'] and r['c']['w'] is None and r['c']['r']==1,r)
    r=pg.evaluate("a=>__rt('Mid Off',6.0,true)",None)
    rec("call pill appears with YES/WAIT/NO + risk",r['callTxt'] and any(w in r['callTxt'] for w in['YES','WAIT','NO']),r['callTxt'])
    rec("YES! shows run count and throw end",'YES!' in r['after'] and 'THROW' in r['after'],r['after'])
    # RUN OUT banner + scorecard text
    for i in range(30):
        pg.evaluate("()=>{CP.S.balls=3;CP.S.over=false;CP.S.phase='shot'}")
        r=pg.evaluate("a=>__rt('Keeper',6.0,true)",None)
        if r['c'] and r['c']['w']=='RUN OUT': break
    rec("RUN OUT banner shown",'RUN OUT' in r['ro'],r['ro'])
    # force one run-out on a fresh ball, then play the match out and read the scorecard
    pg.evaluate("()=>{CP.S.phase='ready';CP.Core.clear()}")
    adv(pg,1500)
    for i in range(30):
        pg.evaluate("()=>{CP.S.over=false;CP.S.phase='shot'}")
        r=pg.evaluate("a=>__rt('Keeper',6.0,true)",None)
        if r['c'] and r['c']['w']=='RUN OUT': break
    pg.evaluate("()=>CP66.auto(true)")
    done=play_until(pg,"S.over||/WIN|WINS|TIED/.test(document.querySelector('#modal').innerText)",600)
    txt=modal_txt(pg)
    print('end modal:',txt[:120],flush=True)
    btn=pg.evaluate("()=>{const b=[...document.querySelectorAll('#modal button')].find(b=>/SCORECARD|CARD/i.test(b.innerText)&&b.offsetParent);if(b){b.click();return b.innerText}return null}")
    adv(pg,500)
    full=pg.evaluate("()=>document.body.innerText")
    import re
    m=re.findall(r'[^\n]*run out[^\n]*',full,re.I)
    rec("match finishes after a run-out",done,txt[:80])
    rec("scorecard opened",btn is not None,btn)
    rec("scorecard shows 'run out' dismissal",len(m)>0,m[:3])
    rec("errors",not errs,errs[:3]); b.close()
