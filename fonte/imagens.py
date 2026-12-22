#!/usr/bin/env python3
"""Gera os derivados otimizados (WebP, vários tamanhos) a partir do kit original.

Uso:  python3 fonte/imagens.py CAMINHO/Lidera_Kit_Completo_Migracao/assets
Os arquivos de origem nunca são alterados; a saída vai para assets/img e assets/marca.
Os recortes abaixo apenas isolam áreas fotográficas ou selos das artes originais
(nenhuma imagem é redesenhada, recolorida ou gerada).
"""
import json, os, shutil, sys
from PIL import Image
import numpy as np

Image.MAX_IMAGE_PIXELS = None
SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'img')
MARCA = os.path.join(ROOT, 'assets', 'marca')
os.makedirs(OUT, exist_ok=True); os.makedirs(MARCA, exist_ok=True)

P = 'projetos/whatsapp-image-2026-04-'
# slug: (arquivo de origem, recorte relativo (x0,y0,x1,y1) em fração 0-1 ou None, larguras)
FOTOS = {
 'hero':               ('home/sem-nome-post-para-instagram-45-QVcOpyAWhmHSSq5g.jpg', None, [800,1280,1920,2560]),
 'hero-madeira':       ('home/sem-nome-post-para-instagram-45-QVcOpyAWhmHSSq5g.jpg', (0,0.60,1,1), [800,1400,2000,2800]),
 'selos-home':         ('home/2.jpg-te6pTPGFm6xKBjB9.jpg', (0,0.676,1,1), [800,1400,2000,2800]),
 'selos-home-m':       ('home/2.jpg-te6pTPGFm6xKBjB9.jpg', (0.09,0.676,0.91,0.90), [800,1400,2296]),
 'selos-sobre':        ('sobre/captura-de-tela-2026-04-21-ai-s-13.09.15-MVk8YkSePLfmr3Pp.png', (0,0.676,1,1), [800,1400,2000,2800]),
 'selos-sobre-m':      ('sobre/captura-de-tela-2026-04-21-ai-s-13.09.15-MVk8YkSePLfmr3Pp.png', (0.09,0.676,0.91,0.90), [800,1400,2296]),
 'conforto-diagrama':  ('home/img_2492.jpg-p5vg2SM9TWpHOZo7.jpg', (0.012,0.505,0.988,0.992), [660,1288]),
 'cores-leque':        ('home/img_2494.jpg-ORkBzBbavtL8mBMS.jpg', (0.012,0.285,0.988,0.995), [700,1400,2000]),
 'cores-amostras':     ('home/img_2487.jpg-gIuiPzYUnDEBpW4Z.jpg', None, [800,1400,2000]),
 'universo-revestimento': ('home/fundo-eO8Mj72q2D68t57l.png', (0.512,0.672,0.991,0.995), [480,800,1340]),
 'singular':           ('home/captura-de-tela-2026-04-21-ai-s-14.28.37-lJLKBJpSJ4yqJ9IW.png', (0,0.29,1,0.885), [800,1400,2000,2800]),
 'solucoes-topo':      ('solucoes/7.jpg-jzV6Z2m8HjhEdLex.jpg', (0,0,1,0.215), [800,1400,2000,2800]),
 'solucoes-base':      ('solucoes/7.jpg-jzV6Z2m8HjhEdLex.jpg', (0,0.785,1,1), [800,1400,2000,2800]),
 'contato':            ('contato/whatsapp-image-2026-04-22-at-15.21.21-ZCafGHEZhlqHVJTT.jpg', None, [800,1400,2000,2800]),
 'projeto-residencia': ('projetos/lidera-setembro-45-2-A3QlZjEx0WUGVEKG.jpg', None, [800,1400,2000,2800]),
 'projeto-varanda':    (P+'22-at-15.21.22-1-x28NQ1tgEIS4QhDH.jpg', None, [480,800,1400,2000]),
 'projeto-fachada':    (P+'28-at-13.12.37-1-g6d4hG8aoRDbziSM.jpg', None, [480,800,1400,2000]),
 'projeto-porta-quarto': (P+'28-at-17.53.30-UmRWY4PwTn4KFDXy.jpg', None, [480,800,1400,2000,2800]),
 'projeto-macaneta':   (P+'22-at-15.21.22-2-d3S6ooEGFoQwyF2j.jpg', None, [480,854]),
 'projeto-porta-azul-detalhe': (P+'28-at-13.12.35-1-IEMn3WU1vpfDrhPa.jpg', None, [480,854]),
 'projeto-porta-azul': (P+'28-at-13.12.35-2-xILmNtFCie99qAlH.jpg', None, [480,854]),
 'projeto-fechadura':  (P+'28-at-13.12.35-4-wKdMTvcSOIGrXIRt.jpg', None, [480,854]),
 'projeto-sala':       (P+'28-at-13.12.35-5-5VWZr88LprbcKU2v.jpg', None, [640,1280]),
 'projeto-perfil-verde': (P+'28-at-13.12.35-XVqaPiXnoLG6WNaT.jpg', None, [480,854]),
 'projeto-maxim-ar':   (P+'28-at-13.12.36-1-OzXbyjX6YVfzZnuf.jpg', None, [480,854]),
 'projeto-trilho':     (P+'28-at-13.12.36-3-xW72nbhBX0WEeSG7.jpg', None, [480,854]),
 'projeto-academia':   (P+'28-at-13.12.36-4-kFcVKjrT6DGt6cKP.jpg', None, [640,1280]),
 'projeto-corredor':   (P+'28-at-13.12.36-5-THkY8t80wCdJXTjF.jpg', None, [480,854]),
 'projeto-porta-madeira': (P+'28-at-13.12.36-I6K3RyDEotYdaJuU.jpg', None, [480,854]),
 'projeto-pavilhao':   (P+'28-at-13.12.37-2-arhsHaSt9yc9o511.jpg', None, [480,1024]),
 'projeto-tela':       (P+'28-at-13.12.37-3-NuHBbPqxZBo6gzMW.jpg', None, [480,1024]),
 'projeto-piscina':    (P+'28-at-13.12.37-q6kdzzXjGUgZhwjB.jpg', None, [480,854]),
 'projeto-flores':     (P+'28-at-13.12.38-yaOlwcV50CucIKLr.jpg', None, [480,1024]),
}
ICONES = {  # ordem visual original dos dez benefícios
 'conforto-termico': 'design-sem-nome---1-1-bBtFy3tdvUInhPTc.png',
 'estanqueidade': 'design-sem-nome---2-1-joviGUd1Rp3LYJxx.png',
 'conforto-acustico': 'design-sem-nome---3-Cqgtf57Kr1yNHpq2.png',
 'economia-energia': 'design-sem-nome---4-oxUpUO8MqyMO5EXD.png',
 'longa-vida-util': 'design-sem-nome---6-QIjYHZ2usCI9r6G7.png',
 'facil-manutencao': 'design-sem-nome---7-XwCp0UHEHKj7ZUHy.png',
 'seguranca': 'design-sem-nome---8-0fCkaiOnFYBmt2e0.png',
 'sustentabilidade': 'design-sem-nome---5-h65bctOkcgT6YBYC.png',
 'flexibilidade-design': 'design-sem-nome---9-ZEWQuh267ZrfgrkG.png',
 'sofisticacao': 'design-sem-nome---10-SHxZp4PeHe8AVjxz.png',
}

manifest = {}
for slug, (rel, box, widths) in FOTOS.items():
    im = Image.open(os.path.join(SRC, rel)).convert('RGB')
    if box:
        w, h = im.size
        im = im.crop((round(box[0]*w), round(box[1]*h), round(box[2]*w), round(box[3]*h)))
    w, h = im.size
    ws = sorted({min(x, w) for x in widths})
    for x in ws:
        r = im if x == w else im.resize((x, round(h*x/w)), Image.LANCZOS)
        r.save(os.path.join(OUT, f'{slug}-{x}.webp'), 'WEBP', quality=80, method=6)
    manifest[slug] = {'w': w, 'h': h, 'larguras': ws, 'origem': 'assets/'+rel, 'recorte': box}
    print(slug, w, h, ws)

# Ícones dos benefícios: isola o pictograma preto de cada card (a legenda vira texto HTML)
for slug, f in ICONES.items():
    g = np.array(Image.open(os.path.join(SRC, 'beneficios', f)).convert('L')).astype(np.int32)
    ys, xs = np.where(g < 70)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    side = max(x1-x0, y1-y0) + 60
    cx, cy = (x0+x1)//2, (y0+y1)//2
    c = g[max(0,cy-side//2):cy+side//2, max(0,cx-side//2):cx+side//2]
    alpha = np.clip((235 - c) * 255 // 200, 0, 255).astype(np.uint8)
    rgba = np.zeros(c.shape + (4,), np.uint8); rgba[..., 3] = alpha
    Image.fromarray(rgba).resize((240, round(240*c.shape[0]/c.shape[1])), Image.LANCZOS).save(os.path.join(OUT, f'icone-{slug}.png'))

# Marca horizontal branca: extraída da arte final (img_2488), convertendo o fundo escuro em transparência
im = Image.open(os.path.join(SRC, 'home/img_2488.jpg-wrCLvnCkU2tWTmW2.jpg')).convert('L')
w, h = im.size
c = np.array(im.crop((round(.078*w), round(.052*h), round(.405*w), round(.125*h)))).astype(np.int32)
alpha = np.clip((c - 45) * 255 // 190, 0, 255).astype(np.uint8)
rgba = np.full(c.shape + (4,), 255, np.uint8); rgba[..., 3] = alpha
Image.fromarray(rgba).save(os.path.join(MARCA, 'lidera-horizontal-branca.png'))
print('logo', rgba.shape)

# Marca horizontal sem margens e símbolo branco em alta resolução.
# O símbolo do cabeçalho publicado tem só 86 px; a mesma marca aparece maior na arte final,
# por isso é isolada dali (parte esquerda da marca horizontal), sem redesenho.
lg = Image.open(os.path.join(MARCA, 'lidera-horizontal-branca.png'))
lg = lg.crop(lg.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())
lg.save(os.path.join(MARCA, 'lidera-horizontal-branca.png'))
col = (np.array(lg.getchannel('A')) > 40).sum(axis=0)
x = 40
while col[x:x+14].sum() > 0: x += 1          # primeiro vão entre o símbolo e a palavra LIDERA
sb = lg.crop((0, 0, x, lg.size[1]))
sb = sb.crop(sb.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox())
sb.save(os.path.join(MARCA, 'simbolo-branco.png'))
manifest['_marca'] = {'logo': list(lg.size), 'simbolo': list(sb.size)}
print('logo', lg.size, 'simbolo', sb.size)

for a, b in [('logo-horizontal-social.jpg','logo-horizontal-social.jpg'),
             ('favicon-16-compatibilidade.png','favicon-16.png'), ('favicon-32-compatibilidade.png','favicon-32.png'),
             ('favicon-192-compatibilidade.png','favicon-192.png'), ('apple-touch-icon-180-compatibilidade.png','apple-touch-icon.png')]:
    shutil.copyfile(os.path.join(SRC, 'marca', a), os.path.join(MARCA, b))
json.dump(manifest, open(os.path.join(ROOT, 'fonte', 'imagens.json'), 'w'), ensure_ascii=False, indent=1)
