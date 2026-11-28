from lib import *
def through(pg):
    for i in range(12):
        pg.wait_for_timeout(400)
        if pg.evaluate("()=>document.querySelector('#overlay').classList.contains('hide')"): break
        pg.evaluate(ADV)
    pg.wait_for_timeout(400)
with sync_playwright() as p:
    b,pg,errs=boot(p)
    openmode(pg,"quick"); venue_go(pg,"uppal","AUTO","YOU")
    through(pg)
    pg.evaluate("()=>{CP.S.sc.bat=148;CP.S.sc.bowl=120;CP.Match.finish()}"); pg.wait_for_timeout(1500)
    txt=pg.evaluate("()=>document.querySelector('#modal').innerText.slice(0,40).replace(/\\n/g,' ')")
    vs=pg.evaluate("()=>CP72.cfg.vs['YOU|uppal']")
    rec("Quick Match finished through the game's own finish(): result card shows, venue record saved (W1, avg 148)",("WIN" in txt) and vs and vs["w"]==1 and vs["rs"]==148,txt+" "+json.dumps(vs))
    pg.reload(); pg.wait_for_timeout(2500); openmode(pg,"quick"); venue_go(pg,"uppal","AUTO","YOU")
    through(pg); pg.evaluate("()=>{CP.S.sc.bat=100;CP.S.sc.bowl=130;CP.Match.finish()}"); pg.wait_for_timeout(600)
    vs=pg.evaluate("()=>CP72.cfg.vs['YOU|uppal']"); rec("second match at Uppal accumulates: P2 W1 L1 avg 124",vs["m"]==2 and vs["l"]==1 and round(vs["rs"]/vs["inn"])==124,json.dumps(vs))
    pg.reload(); pg.wait_for_timeout(2500); openmode(pg,"quick"); pg.wait_for_selector("#v72g"); pg.select_option("#v72g","uppal")
    rec("pitch report shows the team-vs-venue record",pg.evaluate("()=>/YOU here: P2 W1 L1/.test(document.querySelector('.v72rep').innerText)"),pg.evaluate("()=>document.querySelector('.v72rec').innerText"))
    # IPL record
    pg.reload(); pg.wait_for_timeout(2500); pg.evaluate("()=>CP.IPL.open()"); pg.click("#modal .v33TeamCard >> nth=9"); pg.click("#v33StartSeason"); pg.click("#v33PlayNext"); pg.wait_for_selector("#v72ip")
    pg.click("#v33MatchStart"); pg.wait_for_timeout(300); pg.click("#v33RealStart"); pg.wait_for_timeout(600); through(pg)
    pg.evaluate("()=>{CP.S.sc.bat=0}"); pg.evaluate("()=>{try{CP.S.sc.bat=170;CP.S.sc.bowl=150;CP.Match.finish()}catch(e){console.error('f '+e)}}"); pg.wait_for_timeout(800)
    keys=pg.evaluate("()=>Object.keys(CP72.cfg.vs).filter(k=>/^SRH\\||^SRH/.test(k)||k.includes('|uppal'))")
    rec("IPL match result writes a team-vs-venue record",any(k.startswith("SRH|") or k.endswith("|uppal") and not k.startswith("YOU") for k in pg.evaluate("()=>Object.keys(CP72.cfg.vs)")),json.dumps(pg.evaluate("()=>CP72.cfg.vs")))
    rec("no JS errors",not errs,errs[:3]); b.close()
