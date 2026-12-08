#!/usr/bin/env python3
"""Gera as páginas do site do Atacadão de Suplemento a partir de blocos compartilhados."""
import os, urllib.parse
OUT = os.path.join(os.path.dirname(__file__), '..')
WA = 'https://wa.me/556136863712?text='
def wa(msg): return WA + urllib.parse.quote(msg)
WA_GERAL = wa('Oi, Atacadão! Vim pelo site e quero ajuda para escolher meus suplementos.')

I = {
 'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'tag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9-9-9Z"/><circle cx="8" cy="8" r="1.6"/></svg>',
 'grid': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
 'chat': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H9l-5 4V5Z"/><path d="M8 9h8M8 12h5"/></svg>',
 'truck': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/></svg>',
 'eye': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s7-6.1 7-12a7 7 0 1 0-14 0c0 5.9 7 12 7 12Z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'lock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>',
 'ball': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m12 7 4 3-1.5 4.5h-5L8 10Z"/></svg>',
}
PAGES = [('index.html','Início'),('produtos.html','Produtos'),('ofertas.html','Ofertas'),('lojas.html','Lojas e entrega'),('sobre.html','Quem somos')]

def head(title, desc, search):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0A0A0C">
<link rel="icon" href="img/logo-as.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@1,700;1,800;1,900&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="app.css">
</head>
<body>
<div class="curtain" aria-hidden="true"><i style="--n:0"></i><i style="--n:1"></i><i style="--n:2"></i><i style="--n:3"></i><i style="--n:4"></i><img src="img/logo-as-white.png" alt=""></div>
<canvas id="gl" aria-hidden="true"></canvas>
'''

def header(cur):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{n}</a>' for h,n in PAGES)
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="index.html" aria-label="Atacadão de Suplemento, início"><img src="img/logo-as.png" alt=""><b>Atacadão<small>de suplemento</small></b></a>
<nav class="nav" aria-label="Principal">{nav}</nav>
<a class="btn sm" href="{WA_GERAL}">{I['wa']}WhatsApp</a>
<button class="burger" aria-label="Abrir menu" aria-expanded="false"><span></span></button>
</div></header>
<nav class="mnav" aria-label="Menu">{nav}<a class="btn" href="{WA_GERAL}">{I['wa']}Chamar no WhatsApp</a></nav>
'''

def crumb(name):
    return f'<div class="crumb"><a href="index.html">Início</a><span>/</span><span aria-current="page">{name}</span></div>'

def strip(items, cls='', d=-1, sp=70):
    inner = ''.join(f'<span class="item">{t}<i>✦</i></span>' for t in items)
    return f'<section class="strip {cls}" aria-hidden="true"><div class="track" data-marquee="{d}" data-speed="{sp}">{inner}</div></section>'

def cta(title, text):
    return f'''<section class="band cta" data-kb="1.4,-.4,0" data-kbm="1.4,.8,0"><div class="wrap"><div class="box rv">
<img class="lg" src="img/logo-as.png" alt="">
<h2>{title}</h2>
<p class="lead">{text}</p>
<div class="row"><a class="btn shine" data-magnet href="{WA_GERAL}">{I['wa']}Chamar no WhatsApp</a><a class="btn ghost" href="lojas.html">{I['pin']}Ver as lojas</a></div>
<p class="small" style="margin-top:22px">(61) 3686-3712 · Asa Norte e Asa Sul · Brasília, DF</p>
</div></div></section>'''

FOOT = f'''<footer><div class="wrap">
<div class="fgrid">
<div><a class="brand" href="index.html"><img src="img/logo-as.png" alt=""><b>Atacadão<small>de suplemento</small></b></a>
<p style="margin-top:16px">A rede de suplementos com preço de atacado em Brasília. Lojas na Asa Norte e na Asa Sul, entrega grátis em todo o DF.</p></div>
<div><h4>Páginas</h4>{''.join(f'<a href="{h}">{n}</a>' for h,n in PAGES)}</div>
<div><h4>Lojas</h4><a href="lojas.html#lojas">304 Norte</a><a href="lojas.html#lojas">406/407 Norte</a><a href="lojas.html#lojas">511 Norte</a><a href="lojas.html#lojas">107 Sul</a></div>
<div><h4>Fale com a gente</h4><a href="{WA_GERAL}">WhatsApp (61) 3686-3712</a><a href="https://www.instagram.com/atacadaodesuplemento/">Instagram @atacadaodesuplemento</a><a href="https://chat.whatsapp.com/IhsZZFsGd2l6g48iOXGIUE">Grupo secreto no WhatsApp</a></div>
</div>
<div class="fbot"><span>© 2026 Atacadão de Suplemento · Brasília, DF</span><span>Promoções por tempo limitado e enquanto durarem os estoques.</span></div>
</div></footer>
<a class="wa-float" href="{WA_GERAL}" aria-label="Chamar no WhatsApp">{I['wa']}</a>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script src="app.js"></script>
</body>
</html>
'''

def slashes():
    return '<div class="slashes" aria-hidden="true"><i style="--l:52%;--w:120px;--o:.22"></i><i style="--l:70%;--w:40px;--o:.35;--d:-3s"></i><i style="--l:84%;--w:160px;--o:.12;--d:-5s"></i><i style="--l:18%;--w:30px;--o:.12;--d:-2s"></i></div>'

def page(fn, cur, title, desc, search, body):
    html = head(title, desc, search) + header(cur) + '<main>' + body + '</main>' + FOOT
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(html)

# ---------- INÍCIO ----------
CATS = [
 ('whey','Proteínas','Whey concentrado, isolado e proteína de carne para bater a meta do dia.','c-wide c-tall','isobeef.jpg'),
 ('creatina','Creatina','Pura, em pó ou cápsula, das marcas que você já conhece.','','prateleira.jpg'),
 ('pre-treino','Pré-treino','Energia e foco para o treino render.','','pre-treino.jpg'),
 ('termogenicos','Termogênicos','Para quem está na fase de definição.','',None),
 ('aminoacidos','Aminoácidos','Glutamina, BCAA e companhia para a recuperação.','',None),
 ('vitaminas','Vitaminas e saúde','Multivitamínicos, ômega 3 e o básico do dia a dia.','c-wide',None),
]
def cat_cards(link=True):
    out=[]
    for i,(slug,n,d,cls,img) in enumerate(CATS):
        im = f'<img src="img/{img}" alt="" loading="lazy">' if img else ''
        href = f'produtos.html#{slug}' if link else f'#{slug}'
        out.append(f'<a class="cat {cls}{" has-img" if img else ""} rv" style="--dl:{i*.06}s" href="{href}">{im}<span class="num">0{i+1}</span><span class="go">{I["arrow"]}</span><h3>{n}</h3><p>{d}</p></a>')
    return ''.join(out)

index = f'''
<section class="hero" data-kb=".5,-.04,.66" data-kbm=".46,.42,.42">{slashes()}
<div class="wrap hero-grid">
<div>
<div class="kicker">A melhor rede de suplementos do DF</div>
<h1 data-split><span class="ln">Suplemento</span><span class="ln">com preço</span><span class="ln red">de atacado.</span></h1>
<p class="lead rv" style="--dl:.5s">Mais de 15 mil itens com até 30% de desconto, preço direto da fábrica e entrega grátis em todo o DF em até 24h.</p>
<div class="row rv" style="--dl:.65s"><a class="btn shine" data-magnet href="{WA_GERAL}">{I['wa']}Chamar no WhatsApp</a><a class="btn ghost" href="ofertas.html">{I['tag']}Ver ofertas</a></div>
<div class="proof rv" style="--dl:.8s"><div><b data-count="15" data-suf=" mil+">0</b>itens na loja</div><div><b>24h</b>entrega grátis no DF</div><div><b data-count="4">0</b>lojas em Brasília</div></div>
</div>
<div class="hero-pic rv below" style="--dl:.3s"><div class="ph"><img src="img/team-as.jpg" alt="Creatina e outros suplementos sobre o balcão #TEAM AS do Atacadão" fetchpriority="high"></div><div class="stamp"><span class="tag">Preço de fábrica</span></div></div>
</div></section>
{strip(['Preço de fábrica','Entrega grátis em 24h','+15 mil itens','Até 30% off','Asa Norte e Asa Sul'])}

<section class="band" data-kb="1.6,.3,.5" data-kbm="1.4,.8,0"><div class="wrap">
<div class="head"><div><div class="kicker">Por que o Atacadão</div><h2 data-split>Chega de pagar caro na sua suplementação.</h2></div><p class="rv">A gente derrubou os preços direto da fábrica. E tem gente de verdade para te ajudar a escolher, na loja ou no WhatsApp.</p></div>
<div class="cards">
<article class="card rv"><span class="big">01</span><div class="ic">{I['tag']}</div><h3>Preço de atacado</h3><p>Desconto de verdade em produto de verdade, com até 30% off espalhado pela loja inteira.</p></article>
<article class="card rv" style="--dl:.08s"><span class="big">02</span><div class="ic">{I['chat']}</div><h3>Atendimento especializado</h3><p>Na loja física você recebe uma consultoria para o seu shape. No online, fala direto com nossos especialistas.</p></article>
<article class="card rv" style="--dl:.16s"><span class="big">03</span><div class="ic">{I['eye']}</div><h3>Não compre no escuro</h3><p>Venha ver o produto nas prateleiras ou receba em casa: entrega grátis em todo o DF em até 24h.</p></article>
</div></div></section>

<section class="band" style="padding-top:0" data-kb="1.4,.2,0"><div class="wrap">
<div class="head"><div><div class="kicker">Categorias</div><h2 data-split>Tudo para o seu treino em um lugar só.</h2></div><p class="rv">Escolha a categoria e peça o preço do dia pelo WhatsApp. Se preferir, passe numa das lojas.</p></div>
<div class="bento">{cat_cards()}</div>
</div></section>

<section class="band promo" data-kb="1.4,0,0"><div class="wrap">
<div><span class="tag dark rv">Queimão de Dezembro</span><h2 data-split style="margin-top:18px">Leve 3, pague 2.</h2>
<p class="lead rv">Escolha três produtos participantes e o de menor valor sai de graça. É a hora de abastecer o estoque e começar 2027 com tudo.</p>
<div class="row rv"><a class="btn white" href="ofertas.html">{I['arrow']}Simular meu combo</a><a class="btn ghost" href="{wa('Oi! Quais produtos participam do Leve 3, Pague 2 do Queimão de Dezembro?')}">Quais participam?</a></div>
<p class="small rv" style="color:#ffd9d6;margin-top:18px">Asa Norte e Asa Sul. Promoção por tempo limitado e enquanto durarem os estoques.</p></div>
<div class="formula rv" aria-hidden="true"><div class="pot"><b>1</b></div><span class="op">+</span><div class="pot"><b>2</b></div><span class="op">+</span><div class="pot free"><b>3</b></div></div>
</div></section>

<section class="band" data-kb="1.4,0,0"><div class="wrap">
<div class="nums">
<div class="rv"><b data-count="15" data-suf="<em> mil</em>">0</b><span>itens no catálogo</span></div>
<div class="rv" style="--dl:.08s"><b data-count="30" data-pre="<small>até</small>" data-suf="<em>%</em>">0</b><span>de desconto na loja</span></div>
<div class="rv" style="--dl:.16s"><b data-count="24" data-suf="<em>h</em>">0</b><span>para a entrega grátis no DF</span></div>
<div class="rv" style="--dl:.24s"><b data-count="54" data-suf="<em> mil</em>">0</b><span>seguidores no Instagram</span></div>
</div></div></section>

<section class="band" style="padding-top:0" data-kb="1.4,0,0"><div class="wrap">
<div class="head"><div><div class="kicker">Por dentro do Atacadão</div><h2 data-split>Prateleira cheia e gente que treina.</h2></div><p class="rv">Arraste ou use as setas para ver as fotos das lojas e do nosso estande.</p></div></div>
<div class="galw rv" data-gal="gal1"><button class="gbtn prev" aria-label="Foto anterior">←</button><button class="gbtn next" aria-label="Próxima foto">→</button>
<div class="gal" id="gal1" aria-label="Fotos do Atacadão">
<figure><img src="img/cliente-cesta.jpg" alt="Cliente com a cesta vermelha do Atacadão cheia de suplementos" loading="lazy"><figcaption>Cesta cheia, bolso tranquilo</figcaption></figure>
<figure class="wide"><img src="img/estande-bcf.jpg" alt="Estande do Atacadão de Suplemento no Brasília Capital Fitness 2026" loading="lazy"><figcaption>Nosso estande no Capital Fitness 2026</figcaption></figure>
<figure><img src="img/isobeef.jpg" alt="Potes de proteína Isobeef na vitrine da loja" loading="lazy"><figcaption>Vitrine da loja</figcaption></figure>
<figure><img src="img/prateleira.jpg" alt="Prateleira de creatinas com etiqueta de 30% off" loading="lazy"><figcaption>Corredor das creatinas</figcaption></figure>
<figure><img src="img/pre-treino.jpg" alt="Mão segurando um pote de pré-treino" loading="lazy"><figcaption>Pré-treino para quem leva a sério</figcaption></figure>
<figure><img src="img/team-as.jpg" alt="Produtos sobre o balcão #TEAM AS" loading="lazy"><figcaption>#TEAM AS</figcaption></figure>
</div></div></section>

<section class="band" style="padding-top:0" data-kb="-1.4,0,0"><div class="wrap split">
<div class="frame rv"><img src="img/estande-bcf.jpg" alt="Estande do Atacadão em evento fitness em Brasília" loading="lazy"><span class="tag">Time grande</span></div>
<div><div class="kicker">Parceiro oficial do Gama</div><h2 data-split>Suplementação de time grande.</h2>
<p class="lead rv" style="margin-top:20px">O Atacadão é a suplementação oficial do Gama, apoiando cada treino e cada jogo. E está nos grandes eventos fitness de Brasília, como o Capital Fitness 2026.</p>
<a class="btn ghost rv" href="sobre.html">{I['arrow']}Conheça o Atacadão</a></div>
</div></section>

{cta('Bora renovar o estoque?', 'O whey está acabando, a creatina está no fim e o pré-treino já pede reposição. Chama no WhatsApp que a gente monta seu pedido e entrega grátis em até 24h.')}
'''
page('index.html','index.html','Atacadão de Suplemento','Rede de suplementos com preço de atacado em Brasília: +15 mil itens, até 30% off e entrega grátis em todo o DF em até 24h.',
 'Site de uma rede de lojas de suplementos em Brasília, com preto e vermelho, um pote de whey 3D que gira e acompanha a rolagem, ofertas, categorias e lojas. Lembra o site de uma loja de suplementos ou de uma rede de varejo fitness.', index)

# ---------- PRODUTOS ----------
DET = {
 'whey':('Proteínas','Whey concentrado, isolado, blends e proteína da carne. Tem opção com sabor de sobremesa para quem cansou de whey com gosto ruim.','Quero saber o preço de whey/proteína.'),
 'creatina':('Creatina','A creatina 100% pura é o suplemento mais estudado do mercado. Pergunte quais marcas estão com preço especial hoje.','Quero saber o preço de creatina.'),
 'pre-treino':('Pré-treino','Para aquele treino que precisa render o dobro. Peça indicação de acordo com o seu horário e a sua tolerância à cafeína.','Quero indicação e preço de pré-treino.'),
 'termogenicos':('Termogênicos','Para a fase de definição. O atendimento ajuda a escolher o que combina com a sua rotina.','Quero saber sobre termogênicos.'),
 'aminoacidos':('Aminoácidos','Glutamina, BCAA e outros aliados da recuperação no dia a dia.','Quero saber o preço de glutamina/aminoácidos.'),
 'vitaminas':('Vitaminas e saúde','Multivitamínicos, ômega 3 e o básico para manter a rotina em dia.','Quero saber o preço de vitaminas.'),
}
prod_rows=''.join(f'''<article class="card rv" id="{k}"><span class="big">0{i+1}</span><h3>{v[0]}</h3><p style="margin-bottom:20px">{v[1]}</p><a class="btn sm ghost" href="{wa('Oi! '+v[2])}">{I['wa']}Pedir preço</a></article>''' for i,(k,v) in enumerate(DET.items()))
BR=['Insanity Nutrition','Absolut Nutrition','Nutrata','True Source','Hero Nutrition','Dymatize','MuscleTech','Platinum Series']
produtos = f'''
<section class="phero" data-kb=".66,-.02,.72" data-kbm=".56,.6,.3">{slashes()}<div class="wrap">
{crumb('Produtos')}
<h1 data-split>Mais de <span class="red">15 mil</span> itens.</h1>
<p class="lead rv">Proteínas, creatina, pré-treino, termogênicos, aminoácidos e vitaminas das marcas que você procura. O preço muda com as ofertas da semana, então a gente confirma na hora pelo WhatsApp.</p>
<div class="row rv"><a class="btn shine" href="{WA_GERAL}">{I['wa']}Pedir orçamento</a><a class="btn ghost" href="#categorias">{I['grid']}Ver categorias</a></div>
</div></section>
<section class="band" style="padding:30px 0"><div class="mq"><div class="brands" data-marquee="-1" data-speed="45">{''.join(f'<span>{b}</span>' for b in BR)}</div></div><p class="small wrap" style="margin-top:14px">Algumas das marcas que aparecem nas nossas prateleiras e ofertas. Consulte a disponibilidade.</p></section>
<section class="band" id="categorias" style="padding-top:40px" data-kb="1.4,.2,0"><div class="wrap">
<div class="head"><div><div class="kicker">Categorias</div><h2 data-split>Escolha o objetivo. A gente indica o produto.</h2></div><p class="rv">Toque em "Pedir preço" e a mensagem já vai pronta para o nosso WhatsApp.</p></div>
<div class="cards">{prod_rows}</div></div></section>
<section class="band" style="padding-top:0" data-kb="1.4,0,0" data-kbm="1.4,.8,0"><div class="wrap split rev">
<div class="frame rv"><img src="img/prateleira.jpg" alt="Prateleira de creatinas com 30% off" loading="lazy"><span class="tag">Até 30% off</span></div>
<div><div class="kicker">Como funciona</div><h2 data-split>Do WhatsApp para a sua casa.</h2>
<ol class="steps" style="grid-template-columns:1fr;margin-top:26px">
<li class="rv"><h3>Chama no WhatsApp</h3><p>Conta seu objetivo ou manda o nome do produto.</p></li>
<li class="rv"><h3>O especialista indica</h3><p>Você recebe o preço do dia e as opções que cabem no bolso.</p></li>
<li class="rv"><h3>Recebe em até 24h</h3><p>Entrega grátis em todo o DF, ou retire numa das 4 lojas.</p></li>
</ol></div></div></section>
{cta('Não achou o que procura?', 'Com mais de 15 mil itens, a chance de ter é grande. Manda o nome do produto que a gente confere o estoque e o preço.')}
'''
page('produtos.html','produtos.html','Produtos | Atacadão de Suplemento','Proteínas, creatina, pré-treino, termogênicos, aminoácidos e vitaminas com preço de atacado em Brasília.',
 'Página de produtos de uma rede de suplementos em Brasília, com categorias como whey, creatina e pré-treino, faixa de marcas e botões para pedir preço pelo WhatsApp. Visual preto e vermelho com pote 3D.', produtos)

# ---------- OFERTAS ----------
ofertas = f'''
<section class="phero" data-kb=".66,-.02,.72" data-kbm=".56,.6,.3">{slashes()}<div class="wrap">
{crumb('Ofertas')}
<span class="tag rv">Queimão de Dezembro</span>
<h1 data-split style="margin-top:18px">Leve 3, <span class="red">pague 2.</span></h1>
<p class="lead rv">Escolha três produtos participantes e o de menor valor sai de graça. Vale nas lojas da Asa Norte e da Asa Sul, por tempo limitado e enquanto durarem os estoques.</p>
<div class="row rv"><a class="btn shine" href="#simulador">{I['arrow']}Simular meu combo</a><a class="btn ghost" href="{wa('Oi! Quais produtos participam do Leve 3, Pague 2 do Queimão de Dezembro?')}">{I['wa']}Quais participam?</a></div>
</div></section>
{strip(['Leve 3','Pague 2','Queimão de Dezembro','O menor sai de graça'])}
<section class="band" id="simulador" data-kb="1.4,0,0"><div class="wrap">
<div class="head"><div><div class="kicker">Simulador</div><h2 data-split>Quanto você economiza?</h2></div><p class="rv">Digite o preço dos três produtos que você quer levar. O de menor valor fica de graça.</p></div>
<div class="calc rv" id="calc">
<div class="in">
<label for="p1">Produto 1</label><div class="field"><span>R$</span><input id="p1" inputmode="decimal" value="149,90" aria-label="Preço do produto 1"></div>
<label for="p2">Produto 2</label><div class="field"><span>R$</span><input id="p2" inputmode="decimal" value="99,90" aria-label="Preço do produto 2"></div>
<label for="p3">Produto 3</label><div class="field"><span>R$</span><input id="p3" inputmode="decimal" value="79,90" aria-label="Preço do produto 3"></div>
<p class="small" style="margin:0">Valores de exemplo. Troque pelos preços dos produtos que você escolher.</p>
</div>
<div class="out">
<div><div style="font-weight:700">Você paga</div><div class="res" id="c-pay">R$ 0</div></div>
<dl><dt>Soma dos 3</dt><dd id="c-tot">R$ 0</dd><dt>Sai de graça</dt><dd id="c-save">—</dd></dl>
<a class="btn white" id="c-wa" href="{WA_GERAL}">{I['wa']}Montar no WhatsApp</a>
</div></div>
<p class="small" style="margin-top:14px">A simulação é só uma conta. Confirme os produtos participantes e os preços com a loja.</p>
</div></section>
<section class="band" style="padding-top:0" data-kb="1.4,0,0" data-kbm="1.4,.8,0"><div class="wrap split">
<div><div class="kicker">Grupo secreto</div><h2 data-split>Fique sabendo das ofertas antes de todo mundo.</h2>
<p class="lead rv" style="margin-top:20px">No grupo secreto do Atacadão no WhatsApp você tem acesso antecipado e vantagens exclusivas. É grátis para entrar.</p>
<a class="btn rv" href="https://chat.whatsapp.com/IhsZZFsGd2l6g48iOXGIUE">{I['lock']}Entrar no grupo secreto</a></div>
<div class="frame rv"><img src="img/cliente-cesta.jpg" alt="Cliente com a cesta do Atacadão cheia" loading="lazy"><span class="tag">Acesso antecipado</span></div>
</div></section>
<section class="band" style="padding-top:0" data-kb="1.4,0,0"><div class="wrap">
<div class="cards">
<article class="card rv"><div class="ic">{I['tag']}</div><h3>Até 30% off</h3><p>Desconto real espalhado pela loja inteira, além das campanhas do mês.</p></article>
<article class="card rv" style="--dl:.08s"><div class="ic">{I['truck']}</div><h3>Frete grátis no DF</h3><p>Nas compras a partir de R$ 99,99, entregue em até 24h.</p></article>
<article class="card rv" style="--dl:.16s"><div class="ic">{I['chat']}</div><h3>Oferta do dia</h3><p>As ofertas mudam rápido. Pergunte no WhatsApp o que está com preço especial hoje.</p></article>
</div></div></section>
{cta('Seu estoque merece esse reforço.', 'Escolha seus três produtos, o de menor valor sai de graça. Mas não deixe para depois: vale enquanto durar o estoque.')}
'''
page('ofertas.html','ofertas.html','Ofertas | Atacadão de Suplemento','Queimão de Dezembro: leve 3 produtos participantes e pague 2. Simule sua economia.',
 'Página de ofertas de uma loja de suplementos com a campanha leve 3 pague 2 e um simulador onde a pessoa digita três preços e vê quanto paga e quanto economiza. Faixas vermelhas inclinadas e pote 3D.', ofertas)

# ---------- LOJAS ----------
STORES=[('s304','Asa Norte','304 Norte','Atacadão de Suplemento 304 Norte Brasília'),('s406','Asa Norte','406/407 Norte','Atacadão de Suplemento 406 Norte Brasília'),('s511','Asa Norte','511 Norte','Atacadão de Suplemento 511 Norte Brasília'),('s107','Asa Sul','107 Sul','Atacadão de Suplemento 107 Sul Brasília')]
st=''.join(f'''<article class="store rv" id="{i}"><span class="zone">{z}</span><h3>{n}</h3><span class="mute">Brasília, DF</span>
<div class="row"><a class="btn sm" href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(q)}">{I['pin']}Como chegar</a><a class="btn sm ghost" href="{wa('Oi! Quero falar com a loja da '+n+'.')}">{I['wa']}Falar</a></div></article>''' for i,z,n,q in STORES)
# mapa ilustrado do Plano Piloto (fora de escala)
MAP='''<svg viewBox="0 0 400 420" role="img" aria-label="Mapa ilustrado do Plano Piloto com as 4 lojas">
<defs><linearGradient id="lk" x1="0" x2="1"><stop offset="0" stop-color="#14141a"/><stop offset="1" stop-color="#1c1c24"/></linearGradient></defs>
<path d="M300 20 C 360 80 380 150 352 210 C 330 260 372 320 340 400 L 400 400 L 400 20Z" fill="url(#lk)"/>
<text x="356" y="215" fill="#55556a" font: font-family="Barlow" font-size="12" font-weight="600" transform="rotate(80 356 215)">Lago Paranoá</text>
<path d="M210 26 C 150 110 140 170 150 210 C 160 260 150 320 210 396" fill="none" stroke="#2a2a33" stroke-width="40" stroke-linecap="round"/>
<path d="M210 26 C 150 110 140 170 150 210 C 160 260 150 320 210 396" fill="none" stroke="#E5231B" stroke-width="2.5" stroke-dasharray="6 7" opacity=".8"/>
<path d="M20 214 L 300 205" stroke="#2a2a33" stroke-width="16" stroke-linecap="round"/>
<text x="40" y="198" fill="#7b7b8a" font-family="Barlow" font-size="12" font-weight="600">Eixo Monumental</text>
<text x="190" y="58" fill="#7b7b8a" font-family="Barlow" font-size="13" font-weight="700">ASA NORTE</text>
<text x="190" y="372" fill="#7b7b8a" font-family="Barlow" font-size="13" font-weight="700">ASA SUL</text>
<g class="pin" data-s="s304" tabindex="0"><circle class="halo" cx="160" cy="160" r="12"/><circle class="p" cx="160" cy="160" r="8"/><text x="176" y="164">304 N</text></g>
<g class="pin" data-s="s406" tabindex="0"><circle class="halo" cx="176" cy="122" r="12"/><circle class="p" cx="176" cy="122" r="8"/><text x="192" y="126">406/407 N</text></g>
<g class="pin" data-s="s511" tabindex="0"><circle class="halo" cx="190" cy="86" r="12"/><circle class="p" cx="190" cy="86" r="8"/><text x="120" y="90">511 N</text></g>
<g class="pin" data-s="s107" tabindex="0"><circle class="halo" cx="158" cy="268" r="12"/><circle class="p" cx="158" cy="268" r="8"/><text x="174" y="272">107 S</text></g>
</svg>'''.replace(' font: ',' ')
lojas = f'''
<section class="phero" data-kb=".66,-.02,.72" data-kbm=".56,.6,.3">{slashes()}<div class="wrap">
{crumb('Lojas e entrega')}
<h1 data-split>4 lojas e <span class="red">entrega grátis.</span></h1>
<p class="lead rv">Três lojas na Asa Norte e uma na Asa Sul. Prefere não sair de casa? A gente entrega grátis em todo o DF em até 24h.</p>
<div class="row rv"><a class="btn shine" href="#lojas">{I['pin']}Ver as lojas</a><a class="btn ghost" href="{wa('Oi! Quero fazer um pedido para entrega.')}">{I['truck']}Pedir entrega</a></div>
</div></section>
<section class="band" id="lojas" data-kb="1.4,0,0"><div class="wrap">
<div class="head"><div><div class="kicker">Onde estamos</div><h2 data-split>Escolha a loja mais perto de você.</h2></div><p class="rv">Toque num ponto do mapa para destacar a loja. Horários de funcionamento: confirme pelo WhatsApp.</p></div>
<div class="split" style="align-items:start"><div class="mapw rv">{MAP}<span class="note">Ilustração fora de escala</span></div><div class="stores">{st}</div></div>
</div></section>
<section class="band" style="padding-top:0" data-kb="1.4,0,0" data-kbm="1.4,.8,0"><div class="wrap split rev">
<div class="frame rv"><img src="img/isobeef.jpg" alt="Proteínas na vitrine da loja" loading="lazy"><span class="tag">Em até 24h</span></div>
<div><div class="kicker">Entrega</div><h2 data-split>Chega na sua porta, sem frete.</h2>
<ul class="list rv"><li>Frete grátis em todo o Distrito Federal nas compras a partir de R$ 99,99.</li><li>Entrega em até 24h depois da confirmação do pedido.</li><li>Pedido direto pelo WhatsApp (61) 3686-3712, com atendimento especializado.</li></ul>
<a class="btn rv" href="{wa('Oi! Quero fazer um pedido para entrega.')}">{I['wa']}Fazer meu pedido</a></div>
</div></section>
<section class="band" style="padding-top:0" data-kb="1.4,0,0"><div class="wrap">
<div class="kicker">Dúvidas</div><h2 data-split style="margin-bottom:34px">Perguntas frequentes</h2>
<div class="faq rv">
<details><summary>A entrega é grátis mesmo?</summary><p>Sim. A entrega é grátis em todo o DF nas compras a partir de R$ 99,99, em até 24h.</p></details>
<details><summary>Como faço um pedido?</summary><p>Chame no WhatsApp (61) 3686-3712, diga o que procura e um especialista confirma preço, estoque e entrega.</p></details>
<details><summary>Posso ver o produto antes de comprar?</summary><p>Pode. As quatro lojas físicas ficam na 304 Norte, 406/407 Norte, 511 Norte e 107 Sul. Não compre no escuro.</p></details>
<details><summary>Qual o horário das lojas?</summary><p>Os horários podem variar por loja e em datas especiais. Confirme pelo WhatsApp antes de ir.</p></details>
<details><summary>Quais formas de pagamento vocês aceitam?</summary><p>Pergunte ao atendimento pelo WhatsApp: eles passam as opções disponíveis para o seu pedido.</p></details>
</div></div></section>
{cta('Passa na loja ou pede em casa.', 'Do jeito que for mais fácil para você. O preço de atacado é o mesmo.')}
'''
page('lojas.html','lojas.html','Lojas e entrega | Atacadão de Suplemento','Lojas na 304 Norte, 406/407 Norte, 511 Norte e 107 Sul. Entrega grátis em todo o DF em até 24h.',
 'Página de lojas e entrega de uma rede de suplementos em Brasília, com mapa ilustrado do Plano Piloto e pinos clicáveis, cartões de cada loja com rota, informações de frete grátis e perguntas frequentes.', lojas)

# ---------- SOBRE ----------
sobre = f'''
<section class="phero" data-kb=".66,-.02,.72" data-kbm=".56,.6,.3">{slashes()}<div class="wrap">
{crumb('Quem somos')}
<h1 data-split>Aqui é <span class="red">#TEAM AS.</span></h1>
<p class="lead rv">O Atacadão de Suplemento nasceu para quem treina sério e não quer pagar caro por isso. Hoje é uma rede com quatro lojas em Brasília, mais de 15 mil itens e uma comunidade de mais de 54 mil pessoas no Instagram.</p>
</div></section>
<section class="band" data-kb="1.4,0,0"><div class="wrap split">
<div><div class="kicker">O que a gente acredita</div><h2 data-split>Desconto de verdade em produto de verdade.</h2>
<ul class="list rv"><li><b>Preço de atacado, para todo mundo.</b> Derrubamos os preços direto da fábrica para você abastecer o estoque sem sofrer.</li><li><b>Atendimento que entende de treino.</b> Na loja, uma consultoria para o seu shape. No WhatsApp, resposta rápida e o produto certo para cada objetivo.</li><li><b>Não compre no escuro.</b> Prateleira cheia para você ver o produto de perto, ou entrega grátis em até 24h.</li></ul></div>
<div class="frame rv"><img src="img/team-as.jpg" alt="Balcão #TEAM AS com creatina e suplementos" loading="lazy"><span class="tag">#TEAM AS</span></div>
</div></section>
{strip(['Parceiro oficial do Gama','Capital Fitness 2026','4 lojas no DF','+54 mil no Instagram'],'alt',1,60)}
<section class="band" data-kb="1.4,0,0" data-kbm="1.4,.8,0"><div class="wrap">
<div class="head"><div><div class="kicker">Onde a gente aparece</div><h2 data-split>Do campo ao palco do fitness.</h2></div><p class="rv">A marca está onde a galera que treina está.</p></div>
<div class="cards">
<article class="card rv"><div class="ic">{I['ball']}</div><h3>Parceiro oficial do Gama</h3><p>O Atacadão é a suplementação oficial do time do Gama, apoiando cada treino, cada jogo e cada conquista.</p></article>
<article class="card rv" style="--dl:.08s"><div class="ic">{I['grid']}</div><h3>Capital Fitness 2026</h3><p>Estande com preço de fábrica no Centro de Convenções Ulysses Guimarães, de 25 a 27 de setembro.</p></article>
<article class="card rv" style="--dl:.16s"><div class="ic">{I['lock']}</div><h3>Grupo secreto</h3><p>Uma comunidade no WhatsApp com acesso antecipado às ofertas e vantagens exclusivas.</p></article>
</div></div></section>
<section class="band" style="padding-top:0" data-kb="1.4,0,0"><div class="wrap"><div class="frame rv" style="aspect-ratio:16/8"><img src="img/estande-bcf.jpg" alt="Estande do Atacadão de Suplemento lotado no Capital Fitness 2026" loading="lazy"><span class="tag">Capital Fitness 2026</span></div></div></section>
{cta('Vem fazer parte do time.', 'Segue a gente no Instagram, entra no grupo secreto e chama no WhatsApp quando precisar repor o estoque.')}
'''
page('sobre.html','sobre.html','Quem somos | Atacadão de Suplemento','Rede de suplementos de Brasília, parceira oficial do Gama, com 4 lojas e mais de 15 mil itens.',
 'Página institucional de uma rede de suplementos de Brasília, com valores da marca, parceria com um time de futebol, presença em evento fitness e fotos do estande. Visual preto e vermelho com faixas inclinadas.', sobre)
print('ok')
