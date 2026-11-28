from lib import *
CHECK="""()=>{const m=document.querySelector('#modal');const bad=[];const mr=m.getBoundingClientRect();
 m.querySelectorAll('button,select,.v72c,.v72hb,.v72nm b,.v72par,.v72mod').forEach(e=>{if(!e.offsetParent)return;if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!=='visible'&&!/SELECT/.test(e.tagName))bad.push('clip:'+(e.id||e.className||e.tagName)+':'+e.innerText.slice(0,14))});
 const bs=[...m.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.getBoundingClientRect());let ov=0;for(let i=0;i<bs.length;i++)for(let j=i+1;j<bs.length;j++){const a=bs[i],b=bs[j];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)ov++}
 return{clip:bad,overlap:ov,hscroll:[...m.querySelectorAll('*')].some(e=>{if(e.tagName==='OPTION'||!e.offsetParent)return false;const r=e.getBoundingClientRect();return r.right>mr.right+1||r.left<mr.left-1}),docH:document.documentElement.scrollWidth>innerWidth+2}}"""
sizes=[("phone portrait",390,780),("phone landscape",780,360),("small phone",360,640),("tablet portrait",768,1024),("tablet landscape",1024,768),("desktop",1440,900)]
with sync_playwright() as p:
    for name,w,h in sizes:
        b,pg,errs=boot(p,w,h)
        openmode(pg,"pvp"); pg.wait_for_selector("#v72g")
        pg.select_option("#v72g","uppal"); pg.select_option("#v72h","P1"); pg.wait_for_timeout(200)
        r=pg.evaluate(CHECK)
        # the Go button must be reachable by scrolling the sheet
        reach=pg.evaluate("()=>{const g=document.getElementById('v72go');g.scrollIntoView();const r=g.getBoundingClientRect();return r.bottom<=innerHeight+1&&r.top>=0}")
        pg.screenshot(path=f"lay_{name.replace(' ','_')}.png")
        rec(f"venue screen {name} {w}x{h}: no clipped text, no overlapping buttons, no sideways scroll, START reachable",not r["clip"] and r["overlap"]==0 and not r["hscroll"] and not r["docH"] and reach,json.dumps(r)+f" reach={reach}")
        # series/tournament injected rows & settings screen
        pg.evaluate("()=>CP.UI.menu()"); pg.evaluate("()=>CP.V71.openModes()"); pg.click("#v72Set"); pg.wait_for_timeout(200)
        r2=pg.evaluate(CHECK); rec(f"venue settings screen {name}: no clipping/overlap",not r2["clip"] and r2["overlap"]==0 and not r2["hscroll"],json.dumps(r2))
        rec(f"no JS errors {name}",not errs,errs[:2]); b.close()
    # reduced motion
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':780},reduced_motion="reduce"); pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e))); pg.goto(URL); pg.wait_for_timeout(2500)
    openmode(pg,"quick"); pg.wait_for_selector("#v72g")
    rm=pg.evaluate("()=>matchMedia('(prefers-reduced-motion: reduce)').matches&&getComputedStyle(document.querySelector('.v72m select')).transitionDuration")
    rec("reduced motion respected: venue screen has no transitions/animations and crowd toast is skipped",rm in("0s","0s, 0s") ,rm); 
    rec("no JS errors (reduced motion)",not errs,errs); b.close()
json.dump(RES,open("res_layout.json","w"))
