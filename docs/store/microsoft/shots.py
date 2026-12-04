import asyncio, base64, sys
from PIL import Image
from playwright.async_api import async_playwright
MEDIA=sys.argv[1] if len(sys.argv)>1 else '../../../../kamo-site/public/media/'
OUT='kamo-store-listing/screenshots/'
WP={
 'sage':(135,[(0,'#DCEFD7'),(.55,'#BFE0B9'),(1,'#A8D5A2')],[(.12,.15,.55,'#F4F9EF',.75),(.9,.85,.6,'#CDE8E4',.6),(.7,.2,.35,'#E3F1E0',.5)]),
 'water':(150,[(0,'#E6F4F2'),(.5,'#CDE8E4'),(1,'#A9D8D3')],[(.2,.25,.5,'#F2FAF9',.7),(.85,.75,.55,'#B9DDD8',.55),(.6,.1,.35,'#E3F1E0',.5)]),
 'meadow':(120,[(0,'#E3F1E0'),(.5,'#CDE8E4'),(1,'#A9D8D3')],[(.1,.85,.55,'#A8D5A2',.5),(.8,.15,.5,'#FAF7F2',.6),(.55,.55,.3,'#E6F4F2',.4)]),
 'blossom':(135,[(0,'#FDEEF3'),(.5,'#F9D3DF'),(1,'#F6B8CC')],[(.15,.2,.5,'#FFF7F9',.7),(.85,.8,.5,'#F3E6F5',.6),(.55,.95,.4,'#FBDDE5',.5)]),
 'peach':(135,[(0,'#FEF3EA'),(.55,'#FBDCC6'),(1,'#F7C9A9')],[(.15,.2,.5,'#FFF9F3',.7),(.85,.85,.5,'#F6B8CC',.4)]),
 'lavender':(140,[(0,'#F4F0FA'),(.55,'#E0D6F1'),(1,'#CDBDE8')],[(.15,.15,.5,'#FAF7FD',.7),(.9,.8,.5,'#F6B8CC',.35),(.3,.9,.45,'#CDE8E4',.4)]),
}
SHOTS=[('01-editor','editor-light','sage'),('02-home','home-light','water'),('03-select','select-frame-light','meadow'),
       ('04-captions','caption-styles-light','blossom'),('05-welcome','welcome-tour-light','peach'),('06-dark','editor-dark','lavender')]
def rgba(h,a): return f'rgba({int(h[1:3],16)},{int(h[3:5],16)},{int(h[5:7],16)},{a})'
def bg(name):
    ang,stops,blobs=WP[name]
    layers=[f'radial-gradient(circle {r*1920:.0f}px at {x*100}% {y*100}%, {rgba(c,a)}, {rgba(c,0)})' for x,y,r,c,a in blobs]
    layers.append(f'linear-gradient({ang}deg, '+', '.join(f'{c} {o*100}%' for o,c in stops)+')')
    return ', '.join(layers)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
        for out,src,wp in SHOTS:
            im=Image.open(MEDIA+src+'.webp'); w,h=im.size
            s=min(1,1760/w,940/h); W,H=round(w*s),round(h*s)
            data=base64.b64encode(open(MEDIA+src+'.webp','rb').read()).decode()
            html=f'''<html><body style="margin:0;width:1920px;height:1080px;background:{bg(wp)};display:flex;align-items:center;justify-content:center">
            <img src="data:image/webp;base64,{data}" style="width:{W}px;height:{H}px;border-radius:18px;box-shadow:0 30px 70px rgba(40,60,40,.22),0 6px 18px rgba(40,60,40,.12)"></body></html>'''
            await pg.set_content(html); await pg.wait_for_timeout(200)
            await pg.screenshot(path=OUT+out+'.png')
        await b.close()
if __name__=="__main__": asyncio.run(main())
