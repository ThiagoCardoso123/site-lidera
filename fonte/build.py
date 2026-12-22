#!/usr/bin/env python3
"""Gera as seis páginas do site a partir de fonte/conteudo.json.

Uso:
    python3 fonte/build.py            # links com .html (abre direto do disco e em qualquer hospedagem)
    python3 fonte/build.py --clean    # links sem extensão (/sobre-nos), para hospedagens com URLs limpas

Edite os textos em fonte/conteudo.json e rode o script de novo.
"""
import html, json, os, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, 'fonte', 'conteudo.json'), encoding='utf-8'))
IMG = json.load(open(os.path.join(ROOT, 'fonte', 'imagens.json'), encoding='utf-8'))
CLEAN = '--clean' in sys.argv
S = C['site']
e = html.escape
LW, LH = IMG['_marca']['logo']
SW, SH = IMG['_marca']['simbolo']


def url(pagina):
    if pagina == 'index':
        return './' if CLEAN else 'index.html'
    return pagina if CLEAN else pagina + '.html'


def canonical(pagina):
    return S['dominio'] + ('/' if pagina == 'index' else '/' + pagina)


def alt(slug):
    return C['fotos'].get(slug, '')


def img(slug, sizes='100vw', cls='', lazy=True, alt_text=None, extra=''):
    m = IMG[slug]
    srcset = ', '.join(f'assets/img/{slug}-{w}.webp {w}w' for w in m['larguras'])
    mid = m['larguras'][min(1, len(m['larguras']) - 1)]
    a = alt(slug) if alt_text is None else alt_text
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="assets/img/{slug}-{mid}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{m["w"]}" height="{m["h"]}" alt="{e(a)}" {load}{extra}>')


def maior(slug):
    return f'assets/img/{slug}-{IMG[slug]["larguras"][-1]}.webp'


def foto(slug, sizes, cls=''):
    """Fotografia ampliável (lightbox)."""
    m = IMG[slug]
    return (f'<a class="foto {cls}" href="{maior(slug)}" data-lightbox data-w="{m["w"]}" data-h="{m["h"]}" '
            f'aria-label="Ampliar fotografia: {e(alt(slug))}" data-reveal>{img(slug, sizes)}</a>')


def ps(lista, cls=''):
    c = f' class="{cls}"' if cls else ''
    return '\n'.join(f'<p{c}>{p}</p>' for p in lista)


IC_INSTA = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">'
            '<rect x="2.8" y="2.8" width="18.4" height="18.4" rx="5.2"/><circle cx="12" cy="12" r="4.3"/>'
            '<circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>')
WA_PATH = ('M11.375 52.625L14.2745 42.0323C12.4853 38.9317 11.5452 35.4169 11.5469 31.8127C11.552 20.5445 20.7216 11.375 31.988 11.375C37.4553 11.3767 42.5875 13.5062 46.4478 17.37C50.3064 21.2337 52.4308 26.3694 52.4291 31.8316C52.4239 43.1014 43.2544 52.2709 31.988 52.2709C28.5677 52.2692 25.1972 51.4116 22.2117 49.7822L11.375 52.625ZM22.7136 46.0817C25.5942 47.7919 28.3442 48.8162 31.9811 48.818C41.3448 48.818 48.9727 41.197 48.9778 31.8281C48.9813 22.4403 41.3895 14.8297 31.9948 14.8262C22.6242 14.8262 15.0016 22.4472 14.9981 31.8144C14.9964 35.6386 16.117 38.502 17.9991 41.4978L16.282 47.7678L22.7136 46.0817ZM42.285 36.6905C42.1578 36.4773 41.8175 36.3502 41.3053 36.0941C40.7948 35.838 38.2837 34.6022 37.8145 34.432C37.347 34.2619 37.0067 34.1759 36.6647 34.6881C36.3244 35.1986 35.3447 36.3502 35.0473 36.6905C34.75 37.0308 34.4509 37.0738 33.9405 36.8177C33.43 36.5616 31.7834 36.0236 29.8327 34.2825C28.315 32.9281 27.2889 31.2558 26.9916 30.7436C26.6942 30.2331 26.9606 29.9564 27.215 29.702C27.4453 29.4734 27.7255 29.1056 27.9816 28.8066C28.2411 28.5109 28.3253 28.2978 28.4972 27.9558C28.6673 27.6155 28.5831 27.3164 28.4542 27.0603C28.3253 26.8059 27.3044 24.2914 26.8798 23.2688C26.4639 22.2736 26.0428 22.4077 25.73 22.3922L24.7503 22.375C24.41 22.375 23.8566 22.5022 23.3891 23.0144C22.9216 23.5266 21.6016 24.7606 21.6016 27.2752C21.6016 29.7897 23.432 32.2183 23.6864 32.5586C23.9425 32.8989 27.2872 38.0586 32.4108 40.2706C33.6294 40.7966 34.5816 41.1111 35.3223 41.3466C36.5461 41.735 37.6598 41.68 38.5398 41.5494C39.5212 41.4033 41.5614 40.3136 41.9877 39.1208C42.4139 37.9262 42.4139 36.9036 42.285 36.6905Z')


def ic_wa(size=22):
    return f'<svg viewBox="8 8 48 48" width="{size}" height="{size}" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>'


SETA = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'


def wa(rotulo, cls, local, icone=False):
    i = ic_wa(20) if icone else ''
    return (f'<a class="btn {cls}" href="{e(S["whatsapp_cta"])}" target="_blank" rel="noopener" '
            f'data-evento="whatsapp" data-local="{local}">{i}<span>{rotulo}</span></a>')


def integracoes():
    g = C.get('integracoes', {})
    out = []
    if g.get('google_tag_manager_id'):
        i = g['google_tag_manager_id']
        out.append("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                   "var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;"
                   f"j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{i}');</script>")
    if g.get('google_analytics_id'):
        i = g['google_analytics_id']
        out.append(f'<script async src="https://www.googletagmanager.com/gtag/js?id={i}"></script>'
                   f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{i}');</script>")
    if g.get('meta_pixel_id'):
        i = g['meta_pixel_id']
        out.append("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};"
                   "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
                   "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
                   f"fbq('init','{i}');fbq('track','PageView');</script>")
    return '\n'.join(out) or '<!-- Integrações (GTM, Google Analytics, Meta Pixel): preencha os IDs em fonte/conteudo.json -->'


def pagina(slug, corpo, body_cls='', preload=None):
    seo = C['seo'][slug]
    kw = f'\n<meta name="keywords" content="{e(seo["palavras"])}">' if seo.get('palavras') else ''
    pre = ''
    if preload:
        m = IMG[preload]
        ss = ', '.join(f'assets/img/{preload}-{w}.webp {w}w' for w in m['larguras'])
        pre = f'\n<link rel="preload" as="image" imagesrcset="{ss}" imagesizes="100vw">'
    nav = '\n'.join(
        f'<li><a href="{url(m["pagina"])}"' + (' aria-current="page"' if m['pagina'] == slug else '') + f'>{e(m["rotulo"])}</a></li>'
        for m in C['menu'])
    rod_nav = '\n'.join(f'<li><a href="{url(m["pagina"])}">{e(m["rotulo"])}</a></li>' for m in C['menu'])
    unid = '\n'.join(
        f'<div><h3>{e(u["nome"])}</h3><p>{e(u["cidade"])}<br>{"<br>".join(e(l) for l in u["endereco"])}</p></div>'
        for u in C['localizacao']['unidades'])
    fb = (f'<a href="{e(S["facebook_url"])}" target="_blank" rel="noopener">Facebook {e(S["facebook_texto"])}</a>'
          if S.get('facebook_url') else f'<span>Facebook {e(S["facebook_texto"])}</span>')
    og = S['dominio'] + '/assets/marca/logo-horizontal-social.jpg'
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(seo["titulo"])}</title>
<meta name="description" content="{e(seo["descricao"])}">{kw}
<link rel="canonical" href="{canonical(slug)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{e(S["nome"])}">
<meta property="og:title" content="{e(seo["titulo"])}">
<meta property="og:description" content="{e(seo["descricao"])}">
<meta property="og:url" content="{canonical(slug)}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(seo["titulo"])}">
<meta name="twitter:description" content="{e(seo["descricao"])}">
<meta name="twitter:image" content="{og}">
<meta name="theme-color" content="#000000">
<link rel="icon" type="image/png" sizes="32x32" href="assets/marca/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="assets/marca/favicon-16.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/marca/favicon-192.png">
<link rel="apple-touch-icon" href="assets/marca/apple-touch-icon.png">
<link rel="preload" href="assets/fontes/outfit-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fontes/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>{pre}
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.classList.add('js')</script>
{integracoes()}
</head>
<body class="{body_cls}">
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo" data-topo>
  <div class="topo__in">
    <a class="topo__logo" href="{url('index')}" aria-label="{e(S["nome"])} — página inicial">
      <img src="assets/marca/simbolo-branco.png" width="{SW}" height="{SH}" alt="">
    </a>
    <button class="topo__menu" type="button" aria-expanded="false" aria-controls="nav" aria-label="Abrir menu" data-menu>
      <span></span><span></span>
    </button>
    <nav class="nav" id="nav" aria-label="Principal">
      <ul>
{nav}
      </ul>
      <a class="nav__insta" href="{e(S["instagram_url"])}" target="_blank" rel="noopener" aria-label="Instagram da Lidera Esquadrias" data-evento="instagram" data-local="menu">{IC_INSTA}<span>{e(S["instagram_usuario"])}</span></a>
    </nav>
  </div>
</header>
<main id="conteudo">
{corpo}
</main>
<footer class="rodape">
  <div class="rodape__in">
    <div class="rodape__marca">
      <img src="assets/marca/lidera-horizontal-branca.png" width="{LW}" height="{LH}" alt="Lidera Esquadrias" loading="lazy">
      <p>{e(S["slogan"])}</p>
    </div>
    <nav aria-label="Rodapé"><h3>Navegação</h3><ul>
{rod_nav}
    </ul></nav>
    <div class="rodape__unid"><h3 class="sr">Unidades</h3>
{unid}
    </div>
    <div class="rodape__contato"><h3>Contato</h3>
      <a href="{e(S["whatsapp_cta"])}" target="_blank" rel="noopener" data-evento="whatsapp" data-local="rodape">WhatsApp {e(S["whatsapp_exibicao"])}</a>
      <a href="{e(S["instagram_url"])}" target="_blank" rel="noopener" data-evento="instagram" data-local="rodape">Instagram {e(S["instagram_usuario"])}</a>
      {fb}
    </div>
  </div>
  <div class="rodape__faixa"><p>{e(S["copyright"])}</p></div>
</footer>
<a class="wa-flutuante" href="{e(S["whatsapp_flutuante"])}" target="_blank" rel="noopener" aria-label="Falar com um especialista pelo WhatsApp" data-evento="whatsapp" data-local="flutuante">{ic_wa(34)}</a>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''


def titulo_h(tag, texto, cls='titulo', extra=''):
    return f'<{tag} class="{cls}"{extra}>{texto}</{tag}>'


def cta_final():
    s = C['home']['singular']
    return f'''<section class="chamada" aria-labelledby="chamada-t">
  <div class="chamada__foto">{img('singular', '100vw')}</div>
  <div class="chamada__in" data-reveal>
    <h2 class="titulo titulo--claro" id="chamada-t">{s["titulo"]}</h2>
    <p>{s["paragrafos"][2]}</p>
    {wa(s["botao"], 'btn--proposta', 'chamada-final')}
  </div>
</section>'''


def topo_interno(slug_img, titulo, sub='', pos='50% 50%'):
    s = f'<p class="capa__sub">{sub}</p>' if sub else ''
    return f'''<section class="capa">
  <div class="capa__foto">{img(slug_img, '100vw', lazy=False, alt_text='', extra=f' style="object-position:{pos}"')}</div>
  <div class="capa__in">
    <h1>{titulo}</h1>
    {s}
  </div>
</section>'''


# ---------------------------------------------------------------- HOME
def home():
    h = C['home']
    ben = '\n'.join(
        f'<li data-reveal style="--i:{i}"><img src="assets/img/icone-{b["icone"]}.png" width="240" height="240" alt="" loading="lazy"><span>{e(b["titulo"])}</span></li>'
        for i, b in enumerate(h['beneficios']['itens']))
    corpo = f'''<section class="hero">
  <div class="hero__foto">{img('hero', '100vw', lazy=False)}</div>
  <h1 class="sr">{e(h["hero"]["h1"])}</h1>
  <div class="hero__acao">{wa(h["hero"]["botao"], 'btn--contate', 'hero')}</div>
  <p class="hero__slogan">{e(S["slogan"])}</p>
</section>

<section class="empresa" id="empresa" aria-labelledby="empresa-t">
  <div class="cx empresa__grade">
    <div data-reveal>
      <p class="rotulo">{e(h["empresa"]["rotulo"])}</p>
      <h2 class="frase" id="empresa-t">{h["empresa"]["titulo"]}</h2>
    </div>
    <div class="texto texto--claro" data-reveal>
      {ps(h["empresa"]["paragrafos"])}
      <a class="link-seta" href="{url('sobre-nos')}">{e(h["empresa"]["link"])} {SETA}</a>
    </div>
  </div>
  <div class="cx kommerling" data-reveal>
    <h2 class="titulo titulo--claro">{h["kommerling"]["titulo"]}</h2>
    <div class="kommerling__texto texto texto--claro">{ps(h["kommerling"]["paragrafos"])}</div>
  </div>
  <picture class="selos">
    <source media="(max-width: 760px)" srcset="{', '.join(f'assets/img/selos-home-m-{w}.webp {w}w' for w in IMG['selos-home-m']['larguras'])}" sizes="100vw">
    {img('selos-home', '100vw', alt_text=h["kommerling"]["alt_selos"])}
  </picture>
</section>

<section class="conforto" aria-label="Conforto e acabamentos">
  <div class="cx conforto__grade">
    <article data-reveal>
      <h2 class="titulo">{h["conforto"]["titulo"]}</h2>
      <div class="texto">{ps(h["conforto"]["paragrafos"])}</div>
      {img('conforto-diagrama', '(max-width: 900px) 92vw, 560px', cls='conforto__img', alt_text=h["conforto"]["alt"])}
    </article>
    <article data-reveal>
      <h2 class="titulo">{h["cores"]["titulo"]}</h2>
      <div class="texto">{ps(h["cores"]["paragrafos"])}</div>
      {img('cores-leque', '(max-width: 900px) 92vw, 560px', cls='conforto__img', alt_text=h["cores"]["alt"])}
    </article>
  </div>
</section>

<section class="universo" aria-labelledby="universo-t">
  <div class="universo__grade">
    <div class="universo__foto u1" data-reveal>{img('projeto-fechadura', '(max-width: 760px) 50vw, 33vw')}</div>
    <div class="universo__foto u2" data-reveal>{img('projeto-tela', '(max-width: 760px) 50vw, 33vw')}</div>
    <div class="universo__foto u3" data-reveal>{img('projeto-trilho', '(max-width: 760px) 100vw, 34vw', extra=' style="object-position:50% 78%"')}
      <div class="universo__txt">
        <h2 id="universo-t">{e(h["universo"]["titulo"])}</h2>
        <p>{e(h["universo"]["texto"])}</p>
        <div class="universo__acoes">
          <a class="btn btn--projetos" href="{url('projetos')}">{e(h["universo"]["botao"])}</a>
          <a class="link-seta link-seta--claro" href="{url('nossas-solucoes')}">{e(h["universo"]["link_secundario"])} {SETA}</a>
        </div>
      </div>
    </div>
    <div class="universo__foto u4" data-reveal>{img('projeto-porta-madeira', '(max-width: 760px) 50vw, 33vw')}</div>
    <div class="universo__foto u5" data-reveal>{img('universo-revestimento', '(max-width: 760px) 50vw, 33vw')}</div>
  </div>
</section>

<section class="beneficios" aria-labelledby="ben-t">
  <div class="cx beneficios__grade">
    <div class="beneficios__intro" data-reveal>
      <h2 class="titulo" id="ben-t">{h["beneficios"]["titulo"]}</h2>
      <p>{e(h["beneficios"]["texto"])}</p>
    </div>
    <ul class="beneficios__lista">
{ben}
    </ul>
  </div>
</section>

<section class="singular" aria-labelledby="sing-t">
  <div class="singular__foto" data-reveal>{img('singular', '(max-width: 900px) 100vw, 55vw')}</div>
  <div class="singular__txt" data-reveal>
    <img class="singular__simbolo" src="assets/marca/simbolo-branco.png" width="{SW}" height="{SH}" alt="" loading="lazy">
    <h2 class="titulo titulo--claro" id="sing-t">{h["singular"]["titulo"]}</h2>
    <div class="texto texto--claro">{ps(h["singular"]["paragrafos"])}</div>
    {wa(h["singular"]["botao"], 'btn--proposta', 'singular')}
  </div>
</section>

<section class="faixa-contato" id="contatos" aria-labelledby="fc-t">
  <div class="faixa-contato__foto">{img('cores-amostras', '100vw')}</div>
  <div class="faixa-contato__in" data-reveal>
    <h2 id="fc-t">{e(h["contato"]["titulo"])}</h2>
    <p>{e(h["contato"]["texto"])}</p>
    {wa(h["contato"]["botao"], 'btn--branco', 'faixa-contato', icone=True)}
  </div>
</section>

<section class="fecho" aria-label="Lidera Esquadrias nas redes">
  <div class="fecho__foto">{img('projeto-fachada', '(max-width: 900px) 100vw, 70vw', extra=' style="object-position:60% 45%"')}</div>
  <div class="fecho__painel">
    <div class="fecho__in" data-reveal>
      <img class="fecho__logo" src="assets/marca/lidera-horizontal-branca.png" width="{LW}" height="{LH}" alt="Lidera Esquadrias" loading="lazy">
      <p class="fecho__slogan">Abrindo portas e janelas para <strong>o mundo!</strong></p>
      <ul class="fecho__redes">
        <li><a href="{e(S["instagram_url"])}" target="_blank" rel="noopener" data-evento="instagram" data-local="fecho">{IC_INSTA}<span>{e(S["instagram_usuario"])}</span></a></li>
        <li><a href="{e(S["whatsapp_cta"])}" target="_blank" rel="noopener" data-evento="whatsapp" data-local="fecho">{ic_wa(22)}<span>(47) 99107-1065</span></a></li>
      </ul>
    </div>
  </div>
</section>'''
    return pagina('index', corpo, 'p-home', preload='hero')


# ---------------------------------------------------------------- SOBRE
def sobre():
    h = C['home']
    corpo = topo_interno('hero-madeira', e(C['sobre']['titulo']), e(C['sobre']['subtitulo']), '50% 60%') + f'''
<section class="sobre" aria-labelledby="sobre-t">
  <div class="cx sobre__grade">
    <div class="sobre__lado" data-reveal>
      <p class="rotulo rotulo--escuro">{e(h["empresa"]["rotulo"])}</p>
      <h2 class="frase frase--escura" id="sobre-t">{h["empresa"]["titulo"]}</h2>
    </div>
    <div class="texto texto--grande" data-reveal>
      {ps(h["empresa"]["paragrafos"])}
    </div>
  </div>
  <div class="cx sobre__fotos">
    {foto('projeto-porta-madeira', '(max-width: 760px) 50vw, 30vw')}
    {foto('projeto-sala', '(max-width: 760px) 100vw, 45vw', 'larga')}
    {foto('projeto-maxim-ar', '(max-width: 760px) 50vw, 30vw')}
  </div>
</section>

<section class="empresa empresa--sobre" aria-labelledby="kom-t">
  <div class="cx kommerling" data-reveal>
    <h2 class="titulo titulo--claro" id="kom-t">{h["kommerling"]["titulo"]}</h2>
    <div class="kommerling__texto texto texto--claro">{ps(h["kommerling"]["paragrafos"])}</div>
  </div>
  <picture class="selos">
    <source media="(max-width: 760px)" srcset="{', '.join(f'assets/img/selos-sobre-m-{w}.webp {w}w' for w in IMG['selos-sobre-m']['larguras'])}" sizes="100vw">
    {img('selos-sobre', '100vw', alt_text=h["kommerling"]["alt_selos"])}
  </picture>
</section>

<section class="qualidade" aria-label="Qualidade construtiva">
  <div class="cx qualidade__in" data-reveal>
    <p class="qualidade__frase">{e(h["beneficios"]["texto"])}</p>
    <a class="link-seta link-seta--escuro" href="{url('nossas-solucoes')}">{e(h["universo"]["link_secundario"])} {SETA}</a>
  </div>
</section>
''' + cta_final()
    return pagina('sobre-nos', corpo, 'p-interna', preload='hero-madeira')


# ---------------------------------------------------------------- CONTATO
def contato():
    c = C['contato']
    corpo = f'''<section class="contato">
  <div class="contato__foto">{img('contato', '100vw', lazy=False, extra=' style="object-position:38% 24%"')}</div>
  <div class="contato__in">
    <h1>{e(c["titulo"])}</h1>
    {ps([e(l) for l in c["linhas"]])}
    {wa(c["botao"], 'btn--consultor', 'pagina-contato')}
    <ul class="contato__extra">
      <li><a href="{e(S["whatsapp_cta"])}" target="_blank" rel="noopener" data-evento="whatsapp" data-local="pagina-contato-numero">{ic_wa(18)}<span>{e(S["whatsapp_exibicao"])}</span></a></li>
      <li><a href="{e(S["instagram_url"])}" target="_blank" rel="noopener" data-evento="instagram" data-local="pagina-contato">{IC_INSTA}<span>{e(S["instagram_usuario"])}</span></a></li>
      <li><a href="{url('localizacao')}">{SETA}<span>Ver nossas unidades</span></a></li>
    </ul>
  </div>
</section>'''
    return pagina('contact', corpo, 'p-contato', preload='contato')


# ---------------------------------------------------------------- PROJETOS
def projetos():
    p = C['projetos']
    grade = ['projeto-piscina', 'projeto-perfil-verde', 'projeto-tela', 'projeto-flores', 'projeto-varanda',
             'projeto-porta-madeira', 'projeto-trilho', 'projeto-maxim-ar', 'projeto-macaneta',
             'projeto-fechadura', 'projeto-pavilhao']
    g = '\n'.join(foto(s, '(max-width: 600px) 50vw, (max-width: 1100px) 33vw, 400px') for s in grade)

    def bloco(a, b, larga):
        return f'''<div class="cx bloco">
    {foto(a, '(max-width: 760px) 50vw, 600px')}
    {foto(b, '(max-width: 760px) 50vw, 600px')}
    {foto(larga, '(max-width: 1300px) 94vw, 1240px', 'larga')}
  </div>'''
    corpo = f'''<section class="capa capa--alta">
  <div class="capa__foto">{img('projeto-residencia', '100vw', lazy=False, extra=' style="object-position:50% 38%"')}</div>
</section>
<section class="galeria" aria-labelledby="proj-t">
  <div class="cx galeria__topo" data-reveal>
    <h1 id="proj-t">{e(p["titulo"])}</h1>
    <p>{e(p["subtitulo"])}</p>
  </div>
  <div class="cx galeria__grade">
{g}
  </div>
</section>
<section class="porta" aria-labelledby="porta-t">
  <div class="cx porta__grade">
    <div class="porta__txt" data-reveal>
      <h2 id="porta-t">{e(p["porta_titulo"])}</h2>
      <p>{e(p["porta_texto"])}</p>
    </div>
    {foto('projeto-porta-quarto', '(max-width: 900px) 92vw, 560px')}
  </div>
</section>
<section class="blocos" aria-label="Portas e esquadrias">
  {bloco('projeto-porta-azul-detalhe', 'projeto-porta-azul', 'projeto-sala')}
  {bloco('projeto-fachada', 'projeto-corredor', 'projeto-academia')}
</section>
''' + cta_final()
    return pagina('projetos', corpo, 'p-interna p-projetos', preload='projeto-residencia')


# ---------------------------------------------------------------- SOLUÇÕES
def solucoes():
    s = C['solucoes']
    u = C['home']['universo']
    itens = '\n'.join(
        f'<li data-reveal><span class="num" aria-hidden="true">{i:02d}</span><div><h2>{e(x["titulo"])}</h2><p>{e(x["texto"])}</p></div></li>'
        for i, x in enumerate(s['itens'], 1))
    corpo = topo_interno('solucoes-topo', e(s['titulo']), e(u['texto']), '50% 30%') + f'''
<section class="solucoes" aria-label="Lista de soluções">
  <div class="solucoes__fundo">{img('solucoes-base', '100vw', alt_text='')}</div>
  <div class="cx">
    <ol class="solucoes__painel">
{itens}
    </ol>
  </div>
</section>
<section class="tira" aria-labelledby="tira-t">
  <div class="cx tira__topo" data-reveal>
    <h2 class="titulo" id="tira-t">{e(u["titulo"])}</h2>
    <a class="btn btn--projetos btn--escuro" href="{url('projetos')}">{e(u["botao"])}</a>
  </div>
  <div class="cx tira__grade">
    {foto('projeto-trilho', '(max-width: 760px) 50vw, 300px')}
    {foto('projeto-tela', '(max-width: 760px) 50vw, 300px')}
    {foto('projeto-porta-madeira', '(max-width: 760px) 50vw, 300px')}
    {foto('universo-revestimento', '(max-width: 760px) 50vw, 300px')}
  </div>
</section>
''' + cta_final()
    return pagina('nossas-solucoes', corpo, 'p-interna', preload='solucoes-topo')


# ---------------------------------------------------------------- LOCALIZAÇÃO
def localizacao():
    L = C['localizacao']
    cards = []
    for u in L['unidades']:
        end = ', '.join(u['endereco'])
        q = quote(end)
        cards.append(f'''<article class="unidade" data-reveal>
      <h2>{e(u["nome"])}</h2>
      <p class="unidade__cidade">{e(u["cidade"])}</p>
      <div class="unidade__mapa">
        <iframe title="Mapa — {e(u["nome"])}, {e(u["cidade"])}" src="https://maps.google.com/maps?q={q}&amp;t=m&amp;z=13&amp;ie=UTF8&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      </div>
      <address>{"<br>".join(e(l) for l in u["endereco"])}</address>
      <a class="link-seta link-seta--claro" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener" data-evento="mapa" data-local="{e(u["cidade"])}">Abrir no Google Maps {SETA}</a>
    </article>''')
    corpo = f'''<section class="local">
  <div class="local__foto">{img('projeto-varanda', '100vw', lazy=False, alt_text='')}</div>
  <div class="cx local__in">
    <h1 class="rotulo">{e(L["titulo"])}</h1>
    <div class="local__grade">
    {chr(10).join(cards)}
    </div>
    <div class="local__cta" data-reveal>{wa(C["contato"]["botao"], 'btn--consultor', 'localizacao')}</div>
  </div>
</section>'''
    return pagina('localizacao', corpo, 'p-local', preload='projeto-varanda')


def nao_encontrada():
    corpo = f'''<section class="contato">
  <div class="contato__foto">{img('hero-madeira', '100vw', lazy=False, alt_text='')}</div>
  <div class="contato__in"><h1>Página não encontrada</h1><p>O endereço acessado não existe ou foi movido.</p>
  <a class="btn btn--contate" href="{url('index')}"><span>Voltar para a Home</span></a></div>
</section>'''
    C['seo']['404'] = {'titulo': 'Página não encontrada | Lidera Esquadrias', 'descricao': 'Página não encontrada.'}
    return pagina('404', corpo, 'p-contato').replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)


PAGINAS = {'index': home, 'sobre-nos': sobre, 'contact': contato, 'projetos': projetos,
           'nossas-solucoes': solucoes, 'localizacao': localizacao, '404': nao_encontrada}
for nome, fn in PAGINAS.items():
    open(os.path.join(ROOT, nome + '.html'), 'w', encoding='utf-8').write(fn())
    print('gerado', nome + '.html')

rotas = ['index', 'sobre-nos', 'contact', 'projetos', 'nossas-solucoes', 'localizacao']
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{canonical(r)}</loc></url>\n' for r in rotas) + '</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {S["dominio"]}/sitemap.xml\n')
