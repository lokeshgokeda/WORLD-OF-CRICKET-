"""Fast harness: an in-page VIRTUAL CLOCK (timers, rAF, performance.now) steps the REAL game code far faster than real time.
render() can optionally be stubbed for speed; all game logic (Ball.step, Match.shot, Field.resolve, commit, finish, AUTO) is untouched."""
from lib import *
VCLOCK="""(()=>{const vt=window.__vt={now:1000,timers:[],raf:[],id:1,stepMs:16,stub:false};
const realNow=performance.now.bind(performance);
performance.now=()=>vt.now;const D=Date.now.bind(Date),base=D();Date.now=()=>base+vt.now;
window.setTimeout=(f,ms,...a)=>{const id=vt.id++;vt.timers.push({id,t:vt.now+Math.max(0,ms||0),f,a,iv:0});return id};
window.setInterval=(f,ms,...a)=>{const id=vt.id++;ms=Math.max(1,ms||1);vt.timers.push({id,t:vt.now+ms,f,a,iv:ms});return id};
window.clearTimeout=window.clearInterval=id=>{vt.timers=vt.timers.filter(x=>x.id!==id)};
window.requestAnimationFrame=cb=>{vt.raf.push(cb);return vt.id++};window.cancelAnimationFrame=()=>{};
vt.adv=(ms,stopFn)=>{const end=vt.now+ms;while(vt.now<end){vt.now+=vt.stepMs;
 for(;;){let best=null;for(const t of vt.timers){if(t.t<=vt.now&&(!best||t.t<best.t))best=t}if(!best)break;
  if(best.iv)best.t+=best.iv;else vt.timers=vt.timers.filter(x=>x!==best);try{best.f(...best.a)}catch(e){console.error('vt timer',e&&e.message)}}
 const q=vt.raf;vt.raf=[];for(const cb of q){try{cb(vt.now)}catch(e){console.error('vt raf',e&&e.message)}}
 if(stopFn&&stopFn())return true}return false}})();"""
def boot_fast(p,w=390,h=780,url=URL,stub=True):
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':w,'height':h}); pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append("PAGEERR "+str(e)[:300]))
    pg.on("console",lambda m:errs.append("CONSOLE "+m.text[:300]) if m.type=="error" else None)
    pg.add_init_script(VCLOCK); pg.goto(url,wait_until="load")
    pg.evaluate("()=>__vt.adv(3000)")
    if stub: pg.evaluate("()=>{window.__render0=render;render=function(){}}")
    return b,pg,errs
def adv(pg,ms): return pg.evaluate("ms=>__vt.adv(ms)",ms)
def modal_txt(pg): return pg.evaluate("()=>document.querySelector('#overlay').classList.contains('hide')?'':document.querySelector('#modal').innerText.slice(0,200).replace(/\\n/g,' ')")
def start_mode(pg,mode,ground=None,pitch=None,diff=None):
    pg.evaluate("()=>CP.V71.openModes()"); adv(pg,200); pg.click(f"#modal .mc[data-m={mode}]"); adv(pg,300)
    if pg.query_selector("#v72g"):
        if ground: pg.select_option("#v72g",ground)
        if pitch: pg.select_option("#v72p",pitch)
        pg.click("#v72go"); adv(pg,500)
    adv(pg,800)
    pg.evaluate("()=>{const g=document.getElementById('v63go');g&&g.click()}"); adv(pg,600)
    for i in range(8):
        r=pg.evaluate(ADV); adv(pg,400)
        if r is None: break
    if diff: pg.evaluate("d=>{CP.S.diff=d}",diff)
def play_until(pg,js,maxsim=1500,step=1000):
    """advance virtual time until js() is truthy; clicks through overlays; returns True if reached"""
    for i in range(int(maxsim*1000/step)):
        adv(pg,step)
        if pg.evaluate("()=>{const S=CP.S;return !!(S&&("+js+"))}"): return True
        if modal_txt(pg): pg.evaluate(ADV)
    return False

def play_watch(pg,stop_js,maxsim=1500,step=500):
    """advance with a stall watchdog (an intermittent stall after some balls also occurs on the untouched V73 base inside this harness).
    returns (reached, watchdog_count)"""
    last=None; still=0; wd=0
    for i in range(int(maxsim*1000/step)):
        adv(pg,step)
        if pg.evaluate("()=>{const S=CP.S;return !!(S&&("+stop_js+"))}"): return True,wd
        if modal_txt(pg): pg.evaluate(ADV); still=0; continue
        k=pg.evaluate("()=>{const S=CP.S;return [S.phase,S.balls,S.runs,S.wk,S.inn].join()}")
        if k==last: still+=1
        else: still=0; last=k
        if still*step>=7000:
            wd+=1; still=0
            pg.evaluate("()=>{const S=CP.S;try{if(S.rp)S.rp.done=true}catch(e){};CP.Core.clear();if(S.phase==='running'||S.phase==='shot'||S.phase==='ready'){S.phase='shot';CP.Match.next()}}")
    return False,wd
