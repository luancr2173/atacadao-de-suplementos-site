{
const D=document,W=window,RM=W.matchMedia('(prefers-reduced-motion: reduce)').matches;
const MOB=()=>W.innerWidth<760;

/* cortina entre páginas */
const root=D.documentElement;
requestAnimationFrame(()=>requestAnimationFrame(()=>root.classList.remove('entering')));
W.addEventListener('pageshow',e=>{if(e.persisted)root.classList.remove('leaving','entering')});
D.addEventListener('click',e=>{
  const a=e.target.closest('a');if(!a||RM)return;
  const h=a.getAttribute('href')||'';
  if(!/\.html(#.*)?$/.test(h)||a.target||e.metaKey||e.ctrlKey||h.startsWith('http'))return;
  if(h.split('#')[0]===location.pathname.split('/').pop())return;
  e.preventDefault();root.classList.add('leaving');setTimeout(()=>{location.href=h},620);
});

/* menu */
const bt=D.querySelector('.burger');
bt&&bt.addEventListener('click',()=>{const o=D.body.classList.toggle('menu-open');bt.setAttribute('aria-expanded',o)});
const top=D.querySelector('.top');
const onS=()=>top&&top.classList.toggle('solid',W.scrollY>40);onS();W.addEventListener('scroll',onS,{passive:true});

/* títulos palavra por palavra */
D.querySelectorAll('[data-split]').forEach(el=>{
  let i=0;
  const walk=n=>{[...n.childNodes].forEach(c=>{
    if(c.nodeType===3){const f=D.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const w=D.createElement('span');w.className='w';const s=D.createElement('span');s.textContent=t;s.style.setProperty('--i',i++);w.append(s);f.append(w)});c.replaceWith(f)}
    else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};
  walk(el);
});

/* revelar ao rolar + contadores */
const fmt=n=>n.toLocaleString('pt-BR');
const count=el=>{const to=+el.dataset.count,suf=el.dataset.suf||'',pre=el.dataset.pre||'';if(RM){el.innerHTML=pre+fmt(to)+suf;return}
  const t0=performance.now(),dur=1600;const step=t=>{const k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,4);el.innerHTML=pre+fmt(Math.round(to*e))+suf;if(k<1)requestAnimationFrame(step)};requestAnimationFrame(step)};
const io=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting)return;const t=en.target;t.classList.add('in');if(t.dataset.count)count(t);io.unobserve(t)}),{threshold:.18,rootMargin:'0px 0px -6% 0px'});
D.querySelectorAll('.rv,[data-split],[data-count]').forEach(e=>io.observe(e));

/* faixas de texto: cópias suficientes para cobrir a tela */
const strips=[...D.querySelectorAll('[data-marquee]')].map(tr=>{
  const base=tr.innerHTML;tr.innerHTML=base;const w=tr.scrollWidth||1;
  const n=Math.ceil((W.innerWidth*1.2)/w)+1;tr.innerHTML=base.repeat(n*2);
  return{tr,w:tr.scrollWidth/2,x:0,dir:+(tr.dataset.marquee||-1),sp:+(tr.dataset.speed||60)}});
let lastY=W.scrollY,vel=0,lt=performance.now();
const loop=t=>{const dt=Math.min(.05,(t-lt)/1000);lt=t;const y=W.scrollY;vel+=((y-lastY)/Math.max(dt,.001)-vel)*.1;lastY=y;
  strips.forEach(s=>{if(RM)return;s.x+=s.dir*(s.sp+Math.min(600,Math.abs(vel))*.35)*dt;if(s.x<-s.w)s.x+=s.w;if(s.x>0)s.x-=s.w;s.tr.style.transform='translate3d('+Math.round(s.x)+'px,0,0)'});
  requestAnimationFrame(loop)};requestAnimationFrame(loop);

/* luz seguindo o mouse nos cards */
if(W.matchMedia('(hover:hover) and (pointer:fine)').matches){
  D.querySelectorAll('.card,.cat').forEach(c=>c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--x',e.clientX-r.left+'px');c.style.setProperty('--y',e.clientY-r.top+'px')}));
  D.querySelectorAll('[data-magnet]').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')});
}

/* foto do herói com leve parallax */
const hp=D.querySelector('.hero-pic .ph img');
if(hp&&!RM)W.addEventListener('scroll',()=>{const y=W.scrollY;if(y<W.innerHeight*1.2)hp.style.transform=`scale(1.08) translateY(${y*.08}px)`},{passive:true});

/* galeria */
D.querySelectorAll('[data-gal]').forEach(g=>{
  const box=D.getElementById(g.dataset.gal);if(!box)return;
  const go=d=>{const f=box.querySelector('figure');box.scrollBy({left:d*(f?f.offsetWidth+16:300),behavior:'smooth'})};
  const pv=g.querySelector('.prev'),nx=g.querySelector('.next');
  pv.addEventListener('click',()=>go(-1));nx.addEventListener('click',()=>go(1));
  const st=()=>{const m=box.scrollWidth-box.clientWidth;g.classList.toggle('at-start',box.scrollLeft<8);g.classList.toggle('at-end',box.scrollLeft>m-8)};
  box.addEventListener('scroll',st,{passive:true});W.addEventListener('resize',st);st();
  box.tabIndex=0;box.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();go(1)}if(e.key==='ArrowLeft'){e.preventDefault();go(-1)}});
});

/* calculadora leve 3 pague 2 */
const calc=D.getElementById('calc');
if(calc){
  const ins=[...calc.querySelectorAll('input')];const brl=v=>v.toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
  const num=s=>{s=(s||'').replace(/[^\d,\.]/g,'');if(s.includes(','))s=s.replace(/\./g,'').replace(',','.');return parseFloat(s)||0};
  const upd=()=>{const v=ins.map(i=>num(i.value));const ok=v.every(x=>x>0);let mi=-1;if(ok){mi=v.indexOf(Math.min(...v))}
    ins.forEach((i,k)=>i.parentElement.classList.toggle('free',k===mi));
    const tot=v.reduce((a,b)=>a+b,0),pay=ok?tot-v[mi]:tot;
    D.getElementById('c-pay').textContent=brl(pay);D.getElementById('c-tot').textContent=brl(tot);
    D.getElementById('c-save').textContent=ok?brl(v[mi])+' ('+Math.round(v[mi]/tot*100)+'%)':'preencha os 3';
    const msg='Oi! Quero montar meu Leve 3, Pague 2 do Queimão de Dezembro. Pode me ajudar a escolher os produtos participantes?';
    D.getElementById('c-wa').href='https://wa.me/556136863712?text='+encodeURIComponent(msg)};
  ins.forEach(i=>i.addEventListener('input',upd));upd();
}

/* mapa: pino destaca a loja */
D.querySelectorAll('.pin').forEach(p=>{const on=()=>{D.querySelectorAll('.store').forEach(s=>s.classList.toggle('hl',s.id===p.dataset.s));const s=D.getElementById(p.dataset.s);s&&MOB()&&s.scrollIntoView({behavior:'smooth',block:'center'})};p.addEventListener('click',on);p.addEventListener('keydown',e=>{if(e.key==='Enter')on()})});

/* ===== pote 3D (Three.js) ===== */
const cv=D.getElementById('gl');
if(cv&&W.THREE){
  const T=W.THREE;let rnd;
  try{rnd=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'})}catch(e){cv.remove()}
  if(rnd){
  const dpr=()=>Math.min(W.devicePixelRatio||1,MOB()?1.5:2);
  rnd.setPixelRatio(dpr());rnd.setSize(W.innerWidth,W.innerHeight,false);
  rnd.outputEncoding=T.sRGBEncoding;rnd.toneMapping=T.NoToneMapping;
  const sc=new T.Scene(),cam=new T.PerspectiveCamera(35,W.innerWidth/W.innerHeight,.1,100);cam.position.set(0,0,7);

  /* reflexo gerado: estúdio escuro com tiras de luz branca e vermelha */
  const env=new T.Scene();env.add(new T.Mesh(new T.SphereGeometry(20,24,16),new T.MeshBasicMaterial({color:0x050506,side:T.BackSide})));
  const strip=(c,x,y,z,w,h,ry)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:c,side:T.DoubleSide}));m.position.set(x,y,z);m.rotation.y=ry;env.add(m)};
  strip(0xffffff,-6,2,2,2.2,10,Math.PI/2.4);strip(0xffffff,6,1,-1,1.2,10,-Math.PI/2.2);strip(0x991a12,0,6,-5,14,1.4,0);strip(0x991a12,4,-4,4,6,1,-.6);strip(0xffffff,0,0,9,6,2,Math.PI);
  const pm=new T.PMREMGenerator(rnd);sc.environment=pm.fromScene(env,.03).texture;

  /* rótulo em canvas */
  const lc=D.createElement('canvas');lc.width=2048;lc.height=640;const g=lc.getContext('2d');
  const tex=new T.CanvasTexture(lc);tex.encoding=T.sRGBEncoding;tex.anisotropy=8;
  const logo=new Image();logo.src='img/logo-as.png';
  const paint=()=>{
    for(let k=0;k<2;k++){const o=k*1024;
      g.fillStyle='#0B0B0D';g.fillRect(o,0,1024,640);
      g.fillStyle='#E5231B';g.beginPath();g.moveTo(o+860,0);g.lineTo(o+1024,0);g.lineTo(o+1024,640);g.lineTo(o+700,640);g.fill();
      g.fillStyle='rgba(229,35,27,.35)';g.beginPath();g.moveTo(o+800,0);g.lineTo(o+840,0);g.lineTo(o+680,640);g.lineTo(o+640,640);g.fill();
      g.fillStyle='#E5231B';g.fillRect(o,40,640,8);g.fillRect(o,592,560,8);
      if(logo.complete&&logo.naturalWidth)g.drawImage(logo,o+60,80,150,150);
      g.fillStyle='#fff';g.font='italic 800 200px "Barlow Condensed", Impact, sans-serif';g.textBaseline='alphabetic';g.fillText('WHEY',o+56,440);
      g.fillStyle='#E5231B';g.font='italic 800 74px "Barlow Condensed", Impact, sans-serif';g.fillText('100% PROTEIN',o+60,525);
      g.fillStyle='#bdbcc2';g.font='600 30px "Barlow", sans-serif';g.fillText('ATACADÃO DE SUPLEMENTO · 900G',o+60,572);
      g.fillStyle='#fff';g.font='italic 800 46px "Barlow Condensed", Impact, sans-serif';g.fillText('#TEAM AS',o+240,180);
    }
    tex.needsUpdate=true};
  paint();logo.onload=paint;D.fonts&&D.fonts.ready.then(paint);

  /* pote: perfil girado (lathe) */
  const grp=new T.Group();sc.add(grp);const spinG=new T.Group();grp.add(spinG);
  const prof=[];const R=1,H=2.3;
  prof.push(new T.Vector2(0,-H/2));prof.push(new T.Vector2(R*.92,-H/2));prof.push(new T.Vector2(R*.99,-H/2+.06));
  prof.push(new T.Vector2(R,-H/2+.2));prof.push(new T.Vector2(R,H/2-.28));prof.push(new T.Vector2(R*.96,H/2-.2));prof.push(new T.Vector2(R*.96,H/2-.05));prof.push(new T.Vector2(R*.93,H/2-.05));prof.push(new T.Vector2(R*.93,H/2-1.0));prof.push(new T.Vector2(0,H/2-1.0));
  const body=new T.Mesh(new T.LatheGeometry(prof,96),new T.MeshPhysicalMaterial({side:T.DoubleSide,color:0x0e0e10,metalness:0,roughness:.35,clearcoat:.5,clearcoatRoughness:.25,envMapIntensity:.3}));spinG.add(body);
  const liner=new T.Mesh(new T.CylinderGeometry(R*.925,R*.925,.95,72,1,true),new T.MeshStandardMaterial({color:0x0b0b0d,roughness:.9,side:T.BackSide,envMapIntensity:.05}));liner.position.y=H/2-.525;spinG.add(liner);
  const lab=new T.Mesh(new T.CylinderGeometry(R*1.006,R*1.006,1.9,128,1,true),new T.MeshPhysicalMaterial({map:tex,metalness:0,roughness:.38,clearcoat:.5,clearcoatRoughness:.2,envMapIntensity:.5}));lab.position.y=-.03;lab.rotation.y=-Math.PI/2;spinG.add(lab);
  const lidM=new T.MeshStandardMaterial({color:0xc0120b,metalness:0,roughness:.5,envMapIntensity:.3});
  /* tampa num grupo próprio: abre e fecha no clique */
  const lidG=new T.Group();lidG.position.y=H/2-.11;grp.add(lidG);
  const lidIn=new T.MeshStandardMaterial({color:0x3c0503,roughness:.85,envMapIntensity:.05,side:T.DoubleSide});
  const lidW=new T.Mesh(new T.CylinderGeometry(R*1.03,R*1.03,.42,96,1,true),lidM);lidW.position.y=.21;lidG.add(lidW);
  for(let i=0;i<5;i++){const rg=new T.Mesh(new T.TorusGeometry(R*1.035,.018,8,96),lidM);rg.rotation.x=Math.PI/2;rg.position.y=.06+i*.075;lidG.add(rg)}
  const lidTop=new T.Mesh(new T.CylinderGeometry(R*.98,R*1.03,.05,96),lidM);lidTop.position.y=.445;lidG.add(lidTop);
  const lidIW=new T.Mesh(new T.CylinderGeometry(R*.97,R*.97,.38,96,1,true),lidIn);lidIW.position.y=.19;lidG.add(lidIW);
  const lidCeil=new T.Mesh(new T.CircleGeometry(R*.97,96),lidIn);lidCeil.rotation.x=Math.PI/2;lidCeil.position.y=.38;lidG.add(lidCeil);
  const lidRim=new T.Mesh(new T.RingGeometry(R*.97,R*1.03,96),lidM);lidRim.rotation.x=Math.PI/2;lidRim.position.y=0;lidRim.material=lidM.clone();lidRim.material.side=T.DoubleSide;lidG.add(lidRim);
  /* pó dentro do pote (textura granulada de chocolate) */
  const pc=D.createElement('canvas');pc.width=pc.height=512;const pgx=pc.getContext('2d');
  const grd=pgx.createRadialGradient(256,256,20,256,256,256);grd.addColorStop(0,'#a0745a');grd.addColorStop(1,'#6e4b37');pgx.fillStyle=grd;pgx.fillRect(0,0,512,512);
  for(let i=0;i<9000;i++){const v=Math.random();pgx.fillStyle=v>.5?'rgba(255,235,215,'+(Math.random()*.25)+')':'rgba(40,22,12,'+(Math.random()*.3)+')';pgx.fillRect(Math.random()*512,Math.random()*512,2,2)}
  const ptex=new T.CanvasTexture(pc);ptex.encoding=T.sRGBEncoding;
  const powder=new T.Mesh(new T.CylinderGeometry(R*.92,R*.92,.06,64,1,false),[new T.MeshStandardMaterial({color:0x6e4b37,roughness:1}),new T.MeshStandardMaterial({map:ptex,roughness:1}),new T.MeshStandardMaterial({color:0x6e4b37})]);
  powder.position.y=H/2-.78;spinG.add(powder);
  /* concha apoiada no pó: colher + cabo como uma peça só */
  const scM=new T.MeshStandardMaterial({color:0xf4f2ee,roughness:.45,side:T.DoubleSide});const scoop=new T.Group();
  const bowl=new T.Mesh(new T.SphereGeometry(.24,32,16,0,Math.PI*2,Math.PI/2,Math.PI/2),scM);scoop.add(bowl);
  const lip=new T.Mesh(new T.TorusGeometry(.24,.028,10,40),scM);lip.rotation.x=Math.PI/2;scoop.add(lip);
  const hd=new T.Mesh(new T.BoxGeometry(.5,.05,.12),scM);hd.position.set(.47,.015,0);scoop.add(hd);
  const nb=new T.Mesh(new T.BoxGeometry(.1,.05,.14),scM);nb.position.set(.25,.015,0);scoop.add(nb);
  scoop.position.set(-.16,H/2-.735,.12);scoop.rotation.y=.5;scoop.rotation.z=-.04;
  grp.rotation.x=.18;

  /* faíscas */
  const N=MOB()?90:180,pos=new Float32Array(N*3),sp=[];for(let i=0;i<N;i++){pos[i*3]=(Math.random()-.5)*12;pos[i*3+1]=(Math.random()-.5)*8;pos[i*3+2]=(Math.random()-.5)*4-1;sp.push(.2+Math.random()*.6)}
  const pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(pos,3));
  const dot=D.createElement('canvas');dot.width=dot.height=64;const dg=dot.getContext('2d');const gr=dg.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,90,70,1)');gr.addColorStop(.3,'rgba(229,35,27,.7)');gr.addColorStop(1,'rgba(229,35,27,0)');dg.fillStyle=gr;dg.fillRect(0,0,64,64);
  const pts=new T.Points(pg,new T.PointsMaterial({size:.09,map:new T.CanvasTexture(dot),transparent:true,depthWrite:false,blending:T.AdditiveBlending}));sc.add(pts);

  const PN=70,ppos=new Float32Array(PN*3),pvel=[];for(let i=0;i<PN;i++)pvel.push([0,0,0]);
  const pgeo=new T.BufferGeometry();pgeo.setAttribute('position',new T.BufferAttribute(ppos,3));
  const gc=D.createElement('canvas');gc.width=gc.height=32;const gx=gc.getContext('2d');const gg=gx.createRadialGradient(16,16,0,16,16,16);gg.addColorStop(0,'rgba(255,255,255,1)');gg.addColorStop(1,'rgba(255,255,255,0)');gx.fillStyle=gg;gx.fillRect(0,0,32,32);
  const pmat=new T.PointsMaterial({map:new T.CanvasTexture(gc),color:0xd9b99b,size:.12,transparent:true,opacity:0,depthWrite:false});const puff=new T.Points(pgeo,pmat);grp.add(puff);let puffT=9;
  const burst=()=>{for(let i=0;i<PN;i++){const a=Math.random()*Math.PI*2,r=Math.random()*.8;ppos[i*3]=Math.cos(a)*r;ppos[i*3+1]=H/2-.15;ppos[i*3+2]=Math.sin(a)*r;pvel[i]=[Math.cos(a)*(.2+Math.random()*.5),.8+Math.random()*1.2,Math.sin(a)*(.2+Math.random()*.5)]}puffT=0};
  sc.add(new T.AmbientLight(0xffffff,.25));const kl=new T.DirectionalLight(0xffffff,1.1);kl.position.set(-3,4,5);sc.add(kl);const rl=new T.PointLight(0xff2a1a,.9,12);rl.position.set(3,-1,2);sc.add(rl);

  /* poses por seção (data-kb="x,y,escala"; data-kbm no celular) */
  let anchors=[];
  const measure=()=>{anchors=[...D.querySelectorAll('[data-kb]')].map((el,i)=>{const r=el.getBoundingClientRect();const v=((MOB()&&el.dataset.kbm)||el.dataset.kb).split(',').map(Number);return{y:i===0?W.innerHeight*.5:r.top+W.scrollY+r.height*.5,v}}).sort((a,b)=>a.y-b.y)};
  const pose=()=>{if(!anchors.length)return[1.4,0,0];const c=W.scrollY+W.innerHeight*.5;if(c<=anchors[0].y)return anchors[0].v;const l=anchors[anchors.length-1];if(c>=l.y)return l.v;
    for(let i=0;i<anchors.length-1;i++){const a=anchors[i],b=anchors[i+1];if(c>=a.y&&c<=b.y){let k=(c-a.y)/(b.y-a.y);k=k*k*(3-2*k);return a.v.map((x,j)=>x+(b.v[j]-x)*k)}}return l.v};
  measure();W.addEventListener('load',measure);
  const hint=D.createElement('div');hint.className='pot-hint';hint.setAttribute('aria-hidden','true');hint.textContent=(MOB()?'Toque':'Clique')+' para abrir';D.body.append(hint);const hv=new T.Vector3();
  let cur=pose().slice();

  /* arrastar para girar */
  const ray=new T.Raycaster(),mv=new T.Vector2();let lidSide=1,sideLock=0,drag=false,px=0,py=0,av=0,ax=0,mx=0,my=0,sx=0,sy=0,st0=0,open=0,openT=0;
  const hit=(x,y)=>{mv.set(x/W.innerWidth*2-1,-(y/W.innerHeight)*2+1);ray.setFromCamera(mv,cam);return ray.intersectObjects(grp.children,true).length>0};
  W.addEventListener('pointerdown',e=>{if(e.target.closest('a,button,input,summary,label'))return;if(hit(e.clientX,e.clientY)){drag=true;px=sx=e.clientX;py=sy=e.clientY;st0=performance.now();D.body.style.cursor='grabbing';if(e.pointerType!=='mouse')e.preventDefault()}});
  W.addEventListener('pointermove',e=>{mx=e.clientX/W.innerWidth-.5;my=e.clientY/W.innerHeight-.5;if(!drag){if(e.pointerType==='mouse')D.body.style.cursor=hit(e.clientX,e.clientY)?'grab':'';return}av=(e.clientX-px)*.012;ax=(e.clientY-py)*.006;px=e.clientX;py=e.clientY});
  const toggle=()=>{openT=openT?0:1;if(openT){burst();av=0}hint&&(hint.textContent=(MOB()?'Toque':'Clique')+(openT?' para fechar':' para abrir'));hint&&hint.classList.add('used')};
  W.addEventListener('pointerup',e=>{if(drag&&Math.hypot(e.clientX-sx,e.clientY-sy)<7&&performance.now()-st0<450)toggle();drag=false;D.body.style.cursor=''});
  cv.addEventListener('touchstart',()=>{},{passive:true});

  const rs=()=>{cam.aspect=W.innerWidth/W.innerHeight;cam.updateProjectionMatrix();rnd.setPixelRatio(dpr());rnd.setSize(W.innerWidth,W.innerHeight,false);measure()};
  let rt;W.addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(rs,120)});
  new ResizeObserver(()=>{clearTimeout(rt);rt=setTimeout(measure,150)}).observe(D.body);

  let on=true,t0=performance.now(),spin=0;D.addEventListener('visibilitychange',()=>{on=!D.hidden;if(on){t0=performance.now();requestAnimationFrame(fr)}});
  const fr=t=>{if(!on)return;const dt=Math.min(.05,(t-t0)/1000);t0=t;
    const p=pose();cur=cur.map((x,i)=>x+(p[i]-x)*Math.min(1,dt*4));
    const hh=Math.tan(T.MathUtils.degToRad(cam.fov/2))*cam.position.z,hw=hh*cam.aspect;
    grp.position.set(cur[0]*hw,cur[1]*hh+(RM?0:Math.sin(t/900)*.06),0);grp.scale.setScalar(Math.max(.0001,cur[2]));grp.visible=cur[2]>.02;
    if(!drag){av*=.95;ax*=.92}
    open+=(openT-open)*Math.min(1,dt*(RM?60:5));const o=open,eo=o*o*(3-2*o);
    spin+=(RM?0:dt*.35*(1-eo*.7))+av+Math.min(.04,Math.abs(vel)*.00004);spinG.rotation.y=spin;grp.rotation.y=mx*.4;grp.rotation.x=.18+eo*.5+ax+my*.15+(RM?0:Math.sin(t/1400)*.04);grp.rotation.z=-.12+mx*.08;
    const ppu=W.innerWidth/(2*hw),tx=(cur[0]*.5+.5)*W.innerWidth,need=2.5*cur[2]*ppu;
    if(openT&&!sideLock){lidSide=(W.innerWidth-tx>need)?1:-1;sideLock=1}if(!openT&&open<.02)sideLock=0;
    const sd=lidSide,up=MOB()?.45:.62;
    lidG.position.set(eo*.95*sd,H/2-.11+eo*up,-eo*.3);lidG.rotation.set(-eo*.7,eo*.5*sd,-eo*.62*sd);
    if(puffT<1.6){puffT+=dt;const k=puffT/1.6;pmat.opacity=(k<.15?k/.15:1-k)*.75;for(let i=0;i<PN;i++){ppos[i*3]+=pvel[i][0]*dt;ppos[i*3+1]+=pvel[i][1]*dt;ppos[i*3+2]+=pvel[i][2]*dt;pvel[i][1]-=dt*.9}pgeo.attributes.position.needsUpdate=true}else pmat.opacity=0;
    hv.set(0,-H*.72,0);grp.localToWorld(hv);hv.project(cam);
    const show=grp.visible&&cur[2]>.3&&hv.y>-1&&hv.y<1&&hv.x>-.95&&hv.x<.95;hint.style.opacity=show?1:0;
    if(show)hint.style.transform=`translate(${(hv.x*.5+.5)*W.innerWidth}px,${(-hv.y*.5+.5)*W.innerHeight}px) translate(-50%,0)`;
    if(!RM){const a=pg.attributes.position.array;for(let i=0;i<N;i++){a[i*3+1]+=sp[i]*dt*.5;if(a[i*3+1]>4)a[i*3+1]=-4}pg.attributes.position.needsUpdate=true}
    pts.position.y=-W.scrollY*.0015;
    rnd.render(sc,cam);requestAnimationFrame(fr)};
  requestAnimationFrame(fr);
  }
}
}
