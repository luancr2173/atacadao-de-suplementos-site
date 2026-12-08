import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    out=[]
    for w,h,mob in [(1440,900,False),(1024,768,False),(820,900,False),(390,844,True)]:
      pg=await b.new_page(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob)
      errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('http://localhost:8765/index.html',wait_until='networkidle');await pg.wait_for_timeout(2500)
      r=await pg.evaluate("(()=>{const r=document.querySelector('.pot-hint').getBoundingClientRect();return [r.left+r.width/2,r.top]})()")
      x,y=r[0],r[1]-(140 if w>1100 else 70)
      shots=[]
      shots.append(await pg.screenshot());
      if mob: await pg.touchscreen.tap(x,y)
      else: await pg.mouse.click(x,y)
      await pg.wait_for_timeout(1800); shots.append(await pg.screenshot())
      if not mob:
        for i in range(2):
          await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(x+60,y,steps=6);await pg.mouse.up();await pg.wait_for_timeout(1500)
          shots.append(await pg.screenshot())
      if mob: await pg.touchscreen.tap(x,y)
      else: await pg.mouse.click(x,y)
      await pg.wait_for_timeout(1600); shots.append(await pg.screenshot())
      import io
      ims=[Image.open(io.BytesIO(s_)) for s_ in shots]
      tw=360 if w>500 else 240
      ims=[i.resize((tw,int(i.height*tw/i.width))) for i in ims]
      row=Image.new('RGB',(tw*len(ims),ims[0].height));[row.paste(im,(k*tw,0)) for k,im in enumerate(ims)]
      row.save(f'shots/pote-{w}.jpg',quality=85); print(w,errs)
    await b.close()
asyncio.run(m())
