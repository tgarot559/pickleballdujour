import asyncio,subprocess,sys,os
os.makedirs('out',exist_ok=True)
from playwright.async_api import async_playwright
mode=sys.argv[1]; vid=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        page=sys.argv[3] if mode=='video' and len(sys.argv)>3 else 'eng.html'
        if mode=='fshots' or (mode=='video' and vid in ('noel','an')): page='fest.html'
        url='file://'+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+f'/{page}?v={vid}'
        if mode=='thumb':
            await pg.goto(url+'&thumb=1'); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'out/miniature-{vid}.jpg',type='jpeg',quality=92)
        elif mode in('shots','fshots'):
            await pg.goto(url); await pg.wait_for_timeout(500)
            for t in sys.argv[3:]:
                await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'out/s-{vid}-{t}.jpg',type='jpeg',quality=80)
        else:
            await pg.goto(url); await pg.wait_for_timeout(500)
            T=await pg.evaluate('TOTAL'); FPS=30
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',f'out/tmp-{vid}.mp4'],stdin=subprocess.PIPE)
            for i in range(int(FPS*T)):
                await pg.evaluate(f'render({i/FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0
            subprocess.run(['mv',f'out/tmp-{vid}.mp4',f'out/video-{vid}.mp4'])
        await b.close()
asyncio.run(main())
