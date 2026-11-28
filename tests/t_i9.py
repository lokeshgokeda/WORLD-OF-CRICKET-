from lib import *
with sync_playwright() as p:
    b,pg,errs=boot(p)
    pg.evaluate("()=>CP.UI.menu()"); pg.wait_for_timeout(500); pg.click("#v63tile"); pg.wait_for_timeout(600)
    pg.evaluate("()=>document.getElementById('v63n').click()"); pg.wait_for_timeout(1500)
    # pick by role: 1 WK, 5 bat, 2 all, 4 bowl via filter-independent row text
    for w in ['WK','BAT','BAT','BAT','BAT','BAT','ALL','ALL','BOWL','BOWL','BOWL']:
        pg.evaluate("""(w)=>{const rows=[...document.querySelectorAll('#v63l .row')].filter(x=>!x.classList.contains('on')&&!/ADDED|✓/.test(x.innerText.slice(-12)));const r=rows.find(x=>new RegExp('\\\\b'+w+'\\\\b').test(x.innerText));if(r){(r.querySelector('button')||r).click()}}""",w); pg.wait_for_timeout(120)
    pg.wait_for_timeout(500)
    print(pg.evaluate("()=>({cnt:document.getElementById('v63cnt').textContent,e:document.getElementById('v63e').textContent})"))
    pg.evaluate("()=>document.getElementById('v63n').click()"); pg.wait_for_timeout(800)
    pg.evaluate("()=>{const a=document.getElementById('v63au');a&&a.click()}")
    ok=pg.evaluate("()=>{const g=document.getElementById('v63go');if(g){g.click();return true}return false}"); pg.wait_for_timeout(1500)
    s=pg.evaluate("()=>({venue:!!document.getElementById('v72g'),S:!!CP.S,t20i:window.__v63.on,v72:CP.S&&!!CP.S.v72,e:(document.getElementById('v63e')||{}).textContent})")
    rec("India T20I starts without the V72 venue screen or context",ok and not s["venue"] and s["t20i"] and not s["v72"],json.dumps(s))
    rec("no JS errors",not errs,errs[:3]); b.close()
