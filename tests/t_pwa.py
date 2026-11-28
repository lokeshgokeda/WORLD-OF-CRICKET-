from lib import *
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':780}); pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)[:200]))
    pg.goto("http://localhost:8765/index.html"); pg.wait_for_timeout(4000)
    info=pg.evaluate("""async()=>{const reg=await navigator.serviceWorker.getRegistration();const keys=await caches.keys();return{sw:!!reg,active:!!(reg&&reg.active),keys}}""")
    rec("service worker registered, cache named cp-v731",info["sw"] and "cp-v731" in " ".join(info["keys"]),json.dumps(info))
    ctx.set_offline(True); pg.reload(); pg.wait_for_timeout(3000)
    off=pg.evaluate("()=>({t:document.title,api:!!window.CP72,ver:CP.VER})")
    rec("offline reload works (PWA preserved)",off["api"] and off["ver"]=="V73.1",json.dumps(off))
    openmode(pg,"quick"); pg.wait_for_selector("#v72g",timeout=4000); rec("venue screen works offline",True)
    man=pg.evaluate("async()=>{const r=await fetch('manifest.webmanifest');return await r.json()}")
    rec("manifest valid with icons",bool(man.get("icons")) and "V73.1" in (man.get("name") or "")+(man.get("short_name") or ""),json.dumps({k:man.get(k) for k in("name","short_name")}))
    rec("no JS errors offline",not errs,errs[:2]); b.close()
