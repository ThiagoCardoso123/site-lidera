# Lidera Esquadrias — site institucional

Site estático (HTML, CSS e JavaScript puros), sem dependências externas: fontes, imagens e ícones
estão dentro da pasta. Basta abrir `index.html` para navegar, ou publicar a pasta em qualquer hospedagem.

## Páginas

| Página | Arquivo | Rota original preservada |
|---|---|---|
| Home | `index.html` | `/` |
| Sobre Nós | `sobre-nos.html` | `/sobre-nos` |
| Contato | `contact.html` | `/contact` |
| Projetos | `projetos.html` | `/projetos` |
| Nossas Soluções | `nossas-solucoes.html` | `/nossas-solucoes` |
| Localização | `localizacao.html` | `/localizacao` |

`404.html`, `sitemap.xml`, `robots.txt` e `vercel.json` (URLs limpas, cache e redirecionamentos) já estão incluídos.

## Como editar os conteúdos

Todos os textos, links, telefones, endereços, títulos de SEO e descrições das fotos ficam em
`fonte/conteudo.json`. Depois de editar:

    python3 fonte/build.py

O comando regenera as seis páginas, o sitemap e o robots. Use `--clean` para gerar links sem `.html`.

Para trocar ou acrescentar fotos, ajuste a lista em `fonte/imagens.py` e rode
`python3 fonte/imagens.py CAMINHO/DO/KIT/assets` (precisa de Pillow e NumPy). O script cria as versões
WebP em vários tamanhos; os arquivos originais do kit nunca são alterados.

## Meta Pixel, Google Analytics e GTM

Em `fonte/conteudo.json`, bloco `integracoes`, preencha os IDs e rode o build. Com os campos vazios
nenhum script de rastreamento é carregado. Todos os botões de WhatsApp, Instagram e mapas já disparam
eventos (`clique_whatsapp`, `clique_instagram`, `clique_mapa`) com o local do clique; no Meta Pixel o
clique de WhatsApp vira o evento `Contact`.

## Publicação

- **Vercel**: importe a pasta/repositório como projeto estático (sem build). O `vercel.json` cuida das
  URLs limpas e do cache. A pasta `fonte/` não é publicada (`.vercelignore`).
- **Outra hospedagem**: envie tudo, exceto `fonte/`.

## Origem das imagens

Todas as imagens vêm do kit de migração (site original). Onde a arte original trazia texto embutido,
o texto foi passado para HTML (editável e legível no celular) e a arte foi recortada para manter só a
fotografia ou os selos. A tabela completa (arquivo de origem e recorte de cada imagem) está em
`fonte/imagens.json`. O logotipo não foi redesenhado: o símbolo e a marca horizontal branca foram
isolados da arte final original (`img_2488`), apenas tornando o fundo transparente.
