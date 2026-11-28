from lib import *
def through(pg):
    for i in range(12):
        pg.wait_for_timeout(400)
        if pg.evaluate("()=>document.querySelector('#overlay').classList.contains('hide')"): break
        pg.evaluate(ADV)
    pg.wait_for_timeout(400)
with sync_playwright() as p:
    b,pg,errs=boot(p)
    for sc in [(148,120),(100,130),(90,90)]:
        pg.reload(); pg.wait_for_timeout(2500); openmode(pg,"quick"); venue_go(pg,"uppal","AUTO","YOU"); through(pg)
        pre=pg.evaluate("()=>({v:!!CP.S.v72,rec:CP.S.v72&&CP.S.v72.rec,mode:CP.S.mode})")
        pg.evaluate("([a,b])=>{CP.S.sc.bat=a;CP.S.sc.bowl=b;CP.Match.finish()}",list(sc)); pg.wait_for_timeout(1500)
        print(sc,pre,pg.evaluate("()=>[document.querySelector('#modal').innerText.slice(0,12),JSON.stringify(CP72.cfg.vs['YOU|uppal'])]"))
    print(errs); b.close()
