import sys,asyncio
from playwright.async_api import async_playwright
pages={"home":"","make":"make-it-yours/","stock":"stock-our-brands/","quality":"quality/","about":"about/","contact":"contact/"}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for w,tag in((1440,"d"),(390,"m")):
            ctx=await b.new_context(viewport={"width":w,"height":900},device_scale_factor=1)
            pg=await ctx.new_page()
            errs=[]
            pg.on("requestfailed",lambda r:errs.append(r.url))
            for k,u in pages.items():
                await pg.goto("http://localhost:8765/"+u,wait_until="load")
                await pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')")
                await pg.evaluate("(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}window.scrollTo(0,0);await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))})()")
                await pg.wait_for_timeout(400)
                h=await pg.evaluate("document.documentElement.scrollHeight")
                ov=await pg.evaluate("document.documentElement.scrollWidth>document.documentElement.clientWidth")
                broken=await pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)")
                fonts=await pg.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family).filter((v,i,a)=>a.indexOf(v)==i)")
                await pg.screenshot(path=f"_qa/{k}-{tag}.jpg",full_page=True,type="jpeg",quality=60)
                print(tag,k,"h",h,"overflow",ov,"broken",broken,"fonts",fonts)
            print("failed",set(e.split('?')[0] for e in errs))
        await b.close()
asyncio.run(main())
