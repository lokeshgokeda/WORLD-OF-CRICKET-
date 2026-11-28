from playwright.sync_api import sync_playwright
import json,sys
import os
URL="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","index.html"))
RES=[]
def rec(name,ok,detail=""):
    RES.append((name,bool(ok),detail)); print(("PASS " if ok else "FAIL ")+name+(" :: "+str(detail) if detail!="" else ""),flush=True)
def boot(p,w=390,h=780,url=URL):
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':w,'height':h}); pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append("PAGEERR "+str(e)[:300]))
    pg.on("console",lambda m:errs.append("CONSOLE "+m.text[:300]) if m.type=="error" else None)
    pg.goto(url); pg.wait_for_timeout(2500); return b,pg,errs
def openmode(pg,m):
    pg.evaluate("()=>CP.V71.openModes()"); pg.wait_for_timeout(150); pg.click(f"#modal .mc[data-m={m}]"); pg.wait_for_timeout(250)
def venue_go(pg,g=None,p=None,h=None):
    pg.wait_for_selector("#v72g",timeout=3000)
    if g: pg.select_option("#v72g",g)
    if p: pg.select_option("#v72p",p)
    if h and pg.query_selector("#v72h"): pg.select_option("#v72h",h)
    pg.click("#v72go"); pg.wait_for_timeout(500)
STATE="()=>{const S=CP.S,c=S&&S.v72;return{mode:S&&S.mode,g:c&&c.g,p:c&&c.pitch,home:c&&c.home,lv:c&&c.lv.k,neutral:c&&c.neutral,v64:S&&S.v64,cur:CP64.cur().id,base:CP64.cur().pitch,badge:c&&CP72.badgeText(c)}}"
ADV="""()=>{const ov=document.querySelector('#overlay');if(ov.classList.contains('hide'))return null;const bs=[...document.querySelectorAll('#modal button')].filter(b=>b.offsetParent);const txt=document.querySelector('#modal').innerText.slice(0,40).replace(/\\n/g,' ');
 const pick=bs.find(b=>/^(BAT|ENTER|START|CONTINUE|PLAY|HEADS|OK|NEXT|RESUME|BOWL)/i.test(b.innerText.trim()))||bs.find(b=>!/BACK|MENU|SCORECARD|CARD|REMATCH|SHARE/i.test(b.innerText));if(pick){pick.click();return txt+' >> '+pick.innerText.trim().slice(0,20)}return txt+' (no button)'}"""
def play_out(pg,maxs=120,auto=True,log=False):
    seen=set()
    for i in range(maxs*2):
        pg.wait_for_timeout(500)
        S=pg.evaluate("()=>({over:!!CP.S.over,ph:CP.S.phase,b:CP.S.balls,r:CP.S.runs,inn:CP.S.inn,txt:document.querySelector('#overlay').classList.contains('hide')?'':document.querySelector('#modal').innerText.slice(0,200).replace(/\\n/g,' ')})")
        t=S["txt"]
        if t and any(k in t for k in("YOU WIN","AI WINS","MATCH TIED","YOU LOSE","WON BY","WINS BY","TIED")) and ("REMATCH" in t or "MENU" in t): return S
        if t:
            r=pg.evaluate(ADV)
            if log and r not in seen: print("  adv:",r); seen.add(r)
        elif auto and S["ph"] not in("menu",) :
            pg.evaluate("()=>{if(window.CP66&&!document.body.classList.contains('v66autoOn'))CP66.auto(true)}")
    return S
def finish_by_sim(pg,maxit=60):
    for i in range(maxit):
        pg.wait_for_timeout(300)
        S=pg.evaluate("()=>({over:!!CP.S.over,ph:CP.S.phase,b:CP.S.balls,r:CP.S.runs,inn:CP.S.inn,hide:document.querySelector('#overlay').classList.contains('hide'),txt:document.querySelector('#overlay').classList.contains('hide')?'':document.querySelector('#modal').innerText.slice(0,160).replace(/\\n/g,' ')})")
        t=S["txt"]
        if t and any(k in t for k in("YOU WIN","AI WINS","TIED","YOU LOSE")) : return S
        if not S["hide"]: pg.evaluate(ADV); continue
        if S["ph"] in("ready","running","delivery") and not S["over"]: pg.evaluate("()=>{CP.S.phase='ready';CP.Core.clear&&CP.Core.clear();CP.V71.simRest(CP.S)}")
    return S
