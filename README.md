# Atacadão de Suplemento — site

Site com 5 páginas (Início, Produtos, Ofertas, Lojas e entrega, Quem somos), em HTML, CSS e JS puros, com um pote de whey 3D em Three.js.

## Estrutura
- `index.html`, `produtos.html`, `ofertas.html`, `lojas.html`, `sobre.html`: páginas geradas por `src/build.py`
- `app.css`, `app.js`: estilo e interações compartilhados (pote 3D, carrossel, simulador do leve 3, pague 2)
- `img/`: logo e fotos reais do Instagram da marca
- `src/build.py`: gera as páginas a partir dos blocos compartilhados (`python3 src/build.py`)
- `src/revisar.py`: revisão automática com Playwright em desktop, tablet e celular (`python3 src/revisar.py index,produtos,ofertas,lojas,sobre`, com a pasta servida em `localhost:8765`)
- `src/pote.py`: prints do pote 3D aberto e fechado em várias larguras

## Publicar
Projeto estático: na Vercel, importe o repositório sem build command, com a raiz como diretório de saída.
