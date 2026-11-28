from lib import *
BASE={"GREEN":"GREEN","ROAD":"FLAT","DRY":"DUSTY","BOUNCY":"BOUNCY","SLOW":"SLOW","TURNER":"DUSTY","WORN":"DUSTY"}
REAL={"GREEN":"GREEN","ROAD":"FLAT","DRY":"DRY","BOUNCY":"BOUNCY","SLOW":"SLOW","TURNER":"DUSTY","WORN":"DRY"}
with sync_playwright() as p:
    b,pg,errs=boot(p)
    def check(label,g,pt,extra=None,begin=True):
        s=pg.evaluate(STATE)
        ok=s["g"]==g and s["p"]==pt and s["v64"]==g and s["cur"]==g and s["base"]==BASE[pt]
        info=dict(s)
        if begin and extra!="nobegin":
            pg.evaluate("()=>{try{CP.Match.begin(CP.S.role||'bat',CP.S.target||0,CP.S.pvp?'P1':undefined)}catch(e){console.error('begin '+e)}}"); pg.wait_for_timeout(300)
            k=pg.evaluate("()=>CP.S.real&&CP.S.real.pitch&&CP.S.real.pitch.kind")
            info["realKind"]=k; ok=ok and (k==REAL[pt] or (label=="Practice" and k is None))
        rec(f"select ground+pitch in {label}",ok,json.dumps(info))
    # quick / pvp / practice / super / chase
    for m,label,g,pt in [("quick","Quick Match","chepauk","GREEN"),("pvp","Player vs Player","eden","TURNER"),("practice","Practice","mcg","SLOW"),("super","Super Over","lords","BOUNCY"),("chase","Chase Mode","dubai","WORN")]:
        pg.evaluate("()=>CP.UI.menu()"); openmode(pg,m); venue_go(pg,g,pt)
        if m=='pvp':
            rec('PvP setup shows chosen ground, hides stale picker',pg.evaluate("()=>!!document.querySelector('#v72Pv')&&document.querySelector('[data-v64pick]').style.display==='none'")); pg.click('#pvpGo'); pg.wait_for_timeout(400)
        check(label,g,pt)
    # formats
    for f,label,g,pt in [("T20","T20","wankhede","ROAD"),("ODI","ODI","modi","DRY"),("TEST","Test","newlands","GREEN")]:
        pg.evaluate("()=>CP.UI.menu()"); openmode(pg,f); pg.click("#v71go"); venue_go(pg,g,pt); check(label,g,pt)
    # tournament: fixture defaults to home ground, then change pitch
    pg.evaluate("()=>CP.UI.menu()")
    pg.evaluate("()=>{const T=CP.V71.cfg;CP.V71.tour.start(['CSK','MI','SRH','RCB'],'SRH',2)}"); pg.wait_for_timeout(300)
    fx=pg.evaluate("()=>{const T=CP.V71.tour.get();return T.rounds[0].find(f=>f.includes('SRH'))}")
    pg.click("#v71tp"); pg.wait_for_selector("#v72g")
    dg=pg.evaluate("()=>document.querySelector('#v72g').value"); home_expected=("uppal" if fx[0]=="SRH" else {"CSK":"chepauk","MI":"wankhede","RCB":"chinnaswamy"}[fx[0]])
    rec("Tournament fixture defaults to home team's ground",dg==home_expected,f"fixture={fx} default={dg}")
    venue_go(pg,None,"DRY"); s=pg.evaluate(STATE); check("Tournament",home_expected,"DRY")
    # series
    pg.evaluate("()=>CP.UI.menu()")
    pg.evaluate("()=>{CP.V71.cfg.series={n:3,fmt:'T20',overs:2,me:'CSK',op:'MI',games:[],done:false,winner:null,v72:{venue:'HA'}};CP.V71.series.hub()}"); pg.wait_for_timeout(300)
    pg.click("#v71sp1"); pg.wait_for_selector("#v72g")
    dg=pg.evaluate("()=>document.querySelector('#v72g').value"); rec("Series game 1 defaults to home team's ground (CSK -> Chennai)",dg=="chepauk",dg)
    venue_go(pg,None,"SLOW"); check("Series","chepauk","SLOW")
    # IPL (pitch selectable, ground = fixture home)
    pg.evaluate("()=>{CP.UI.menu();localStorage.removeItem('cp_v33');}")
    pg.evaluate("()=>CP.IPL.open()"); pg.click("#modal .v33TeamCard >> nth=9"); pg.click("#v33StartSeason"); pg.click("#v33PlayNext"); pg.wait_for_selector("#v72ip")
    pg.select_option("#v72ip","GREEN"); pg.click("#v33MatchStart"); pg.wait_for_timeout(300); pg.click("#v33RealStart"); pg.wait_for_timeout(500)
    s=pg.evaluate(STATE); k=pg.evaluate("()=>CP.S.real.pitch.kind")
    rec("select pitch in IPL (ground = home fixture)",s["mode"]=="ipl" and s["p"]=="GREEN" and s["g"]==s["v64"]==s["cur"] and k=="GREEN",json.dumps(s)+" real="+k)
    rec("no JS errors during selection tests",not errs,errs[:3])
    b.close()
json.dump(RES,open("res_select.json","w"))
