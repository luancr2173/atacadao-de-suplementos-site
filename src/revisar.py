import asyncio, sys
from playwright.async_api import async_playwright
PAGES = sys.argv[1].split(',')
VIEWS = [('desktop',1440,900,False),('tablet',768,1024,True),('celular',390,844,True)]
CHECK = r'''() => {
 const f=[], W=innerWidth, ids=new Set([...document.querySelectorAll('[id]')].map(e=>e.id));
 if (document.documentElement.scrollWidth > W+1) f.push('rolagem horizontal: '+document.documentElement.scrollWidth+'px');
 document.querySelectorAll('img').forEach(i=>{ if(i.complete && !i.naturalWidth) f.push('imagem quebrada: '+i.getAttribute('src')) });
 document.querySelectorAll('a[href^="#"]').forEach(a=>{ const h=a.getAttribute('href').slice(1); if(h && !ids.has(h)) f.push('âncora inexistente: #'+h) });
 document.querySelectorAll('p,li,dd,figcaption').forEach(e=>{ const r=e.getBoundingClientRect(), lh=parseFloat(getComputedStyle(e).lineHeight)||20;
   if(r.width>0 && r.width<140 && r.height>lh*3.2 && e.textContent.trim().length>30) f.push('texto espremido ('+Math.round(r.width)+'px): '+e.textContent.trim().slice(0,50)) });
 document.querySelectorAll('h1,h2,h3,.btn,.card,.tag').forEach(e=>{ if(e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='hidden') f.push('texto vazando: '+e.textContent.trim().slice(0,40)) });
 document.querySelectorAll('body *').forEach(e=>{ if(e.closest('[aria-hidden=true],.mnav,.gal,.strip,.mq,[data-split],svg,canvas,.wa-float,.pot-hint')) return;
   const t=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()); if(!t) return;
   const r=e.getBoundingClientRect(); if(!r.width) return;
   let p=e.parentElement; while(p && getComputedStyle(p).display==='inline') p=p.parentElement; if(!p) return;
   const q=p.getBoundingClientRect(), cs=getComputedStyle(p), pr=q.right-parseFloat(cs.borderRightWidth);
   if(r.right>pr+2 || r.left<q.left-2) f.push('texto passa da caixa ('+Math.round(Math.max(r.right-pr,q.left-r.left))+'px): '+e.textContent.trim().slice(0,40)) });
 const box=[...document.querySelectorAll('h1,h2,h3,.btn')].filter(e=>e.offsetParent && !e.closest('[aria-hidden=true],.mnav')).map(e=>[e,e.getBoundingClientRect()]);
 for(let i=0;i<box.length;i++) for(let j=i+1;j<box.length;j++){ const [a,r]=box[i],[b,s]=box[j];
   if(a.contains(b)||b.contains(a)) continue; const x=Math.min(r.right,s.right)-Math.max(r.left,s.left), y=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);
   if(x>4 && y>4) f.push('sobreposição: "'+a.textContent.trim().slice(0,25)+'" x "'+b.textContent.trim().slice(0,25)+'"') }
 if (W<600) document.querySelectorAll('a.btn,button,.nav a,summary').forEach(e=>{ const r=e.getBoundingClientRect(); if(r.width && r.height<40 && !e.closest('[aria-hidden=true],.mnav')) f.push('alvo de toque pequeno: '+e.textContent.trim().slice(0,30)) });
 document.querySelectorAll('.rv,[data-split]').forEach(e=>{ if(!e.classList.contains('in')) f.push('ficou invisível: '+e.textContent.trim().slice(0,40)) });
 return f }'''
async def main():
  total=0
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for nome,w,h,mob in VIEWS:
      ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob)
      for pg in PAGES:
        page=await ctx.new_page(); f=[]
        page.on('console',lambda m:f.append('console: '+m.text) if m.type=='error' else None)
        page.on('pageerror',lambda e:f.append('JS: '+str(e)))
        page.on('requestfailed',lambda r:f.append('falhou: '+r.url[:90]))
        page.on('response',lambda r:f.append(f'HTTP {r.status}: '+r.url[:90]) if r.status>=400 else None)
        await page.goto(f'http://localhost:8765/{pg}.html',wait_until='networkidle')
        H=await page.evaluate('document.documentElement.scrollHeight')
        for y in range(0,H,int(h*.6)):
          await page.evaluate(f'scrollTo(0,{y})'); await page.wait_for_timeout(250)
        await page.wait_for_timeout(1200); await page.evaluate('scrollTo(0,0)'); await page.wait_for_timeout(300)
        f+=await page.evaluate(CHECK)
        links=await page.evaluate("[...new Set([...document.querySelectorAll('a[href$=\".html\"],a[href*=\".html#\"]')].map(a=>a.getAttribute('href')))]")
        for l in links:
          r=await page.request.get('http://localhost:8765/'+l.split('#')[0])
          if r.status!=200: f.append('link quebrado: '+l)
        f=sorted(set(f)); total+=len(f)
        print(('OK  ' if not f else 'FALHOU ')+f'{pg} [{nome}]'); [print('   - '+x) for x in f]
        await page.close()
      await ctx.close()
    await b.close()
  print(f'\nTotal de falhas: {total}'); sys.exit(1 if total else 0)
asyncio.run(main())
