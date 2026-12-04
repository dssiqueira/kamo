import asyncio, base64, sys
sys.path.insert(0,'.')
from shots import bg
from playwright.async_api import async_playwright
PUB=sys.argv[1] if len(sys.argv)>1 else '../../../../kamo-site/public/'
A=sys.argv[2] if len(sys.argv)>2 else './'  # folder with instrument-serif-latin-400-normal.woff2
def uri(p,t): return f'data:{t};base64,'+base64.b64encode(open(p,'rb').read()).decode()
ICON=uri(PUB+'brand/kamo-icon-1024.png','image/png'); SCENE=uri(PUB+'brand/kamo-scene.png','image/png')
EDITOR=uri(PUB+'media/editor-light.webp','image/webp'); FONT=uri(A+'instrument-serif-latin-400-normal.woff2','font/woff2')
CSS=f"@font-face{{font-family:'Instrument Serif';src:url({FONT})}} body{{margin:0;overflow:hidden}} .s{{filter:drop-shadow(0 24px 40px rgba(30,70,40,.22))}}"
PAGES={
 'box-1080x1080':(1080,1080,f'<div style="width:1080px;height:1080px;background:{bg("sage")};display:flex;align-items:center;justify-content:center"><img class=s src="{ICON}" style="width:760px"></div>'),
 'poster-720x1080':(720,1080,f'''<div style="width:720px;height:1080px;background:{bg("sage")};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px">
   <img class=s src="{SCENE}" style="width:640px;margin-top:40px"><div style="font:400 168px/1 'Instrument Serif';color:#1F4D3A;letter-spacing:-2px">Kamo</div></div>'''),
 'hero-1920x1080':(1920,1080,f'''<div style="position:relative;width:1920px;height:1080px;background:{bg("sage")}">
   <img src="{EDITOR}" style="position:absolute;left:150px;top:150px;width:1160px;border-radius:18px;box-shadow:0 30px 70px rgba(40,60,40,.22),0 6px 18px rgba(40,60,40,.12)">
   <img class=s src="{SCENE}" style="position:absolute;right:110px;top:300px;width:680px"></div>'''),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,(w,h,body) in PAGES.items():
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{body}</body></html>')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'kamo-store-listing/logos/{name}.png'); await pg.close()
        await b.close()
asyncio.run(main())
