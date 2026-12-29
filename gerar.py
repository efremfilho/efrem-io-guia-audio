"""Monta a página de downloads e os dados do tocador do site a partir de dados.json.

python3 gerar.py                        -> index.html
python3 gerar.py ../efrem.io/_data/guia_audio.yml   -> index.html e os dados do tocador
"""
import html
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(AQUI, 'dados.json'), encoding='utf-8'))
T = {
    'pt': dict(lang='pt-BR', id='portugues', h='IA sem mágica', p='Os 17 capítulos em português do Brasil.', cap='Capítulo', baixar='Baixar MP3', texto='Ler o capítulo', dec=',', horas='horas'),
    'en': dict(lang='en', id='english', h='AI Without the Magic', p='All 17 chapters in English.', cap='Chapter', baixar='Download MP3', texto='Read the chapter', dec='.', horas='hours'),
}


def mb(x, l):
    return f"{os.path.getsize(os.path.join(AQUI, x['arquivo'])) / 1e6:.1f}".replace('.', T[l]['dec'])


def pagina():
    e = html.escape
    blocos = []
    for l, t in T.items():
        horas = f"{sum(x['segundos'] for x in D[l]) / 3600:.1f}".replace('.', t['dec'])
        itens = ''.join(f"""
<li>
<h3><span>{t['cap']} {x['n']}</span> {e(x['titulo'])}</h3>
<audio controls preload="none" src="{x['arquivo']}" aria-label="{t['cap']} {x['n']}"></audio>
<p><a class="b" href="{x['arquivo']}" download>⬇ {t['baixar']}</a> <a href="https://efrem.io{x['pagina']}">{t['texto']}</a> <small>{round(x['segundos'] / 60)} min · {mb(x, l)} MB</small></p>
</li>""" for x in D[l])
        blocos.append(f"""<section id="{t['id']}" lang="{t['lang']}">
<h2>{t['h']}</h2>
<p>{t['p']} {horas} {t['horas']}.</p>
<ol>{itens}
</ol>
</section>""")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Áudio do guia IA sem mágica</title>
<meta name="description" content="Os 17 capítulos do guia IA sem mágica em áudio, em português e em inglês, para ouvir ou baixar. Leitura em voz sintética.">
<style>
:root {{ color-scheme: light dark; --bg: light-dark(#f7f8fb, #0b0d14); --tx: light-dark(#161a26, #e9ecf4); --mu: light-dark(#5c6577, #98a1b4); --ac: light-dark(#3447c7, #8da2ff); --bo: light-dark(#e3e6ee, #262a35); }}
body {{ margin: 0; background: var(--bg); color: var(--tx); font: 1.05rem/1.55 system-ui, sans-serif; }}
main {{ max-width: 46rem; margin: 0 auto; padding: 2.5rem 1.2rem 4rem; }}
h1, h2 {{ line-height: 1.2; }} h2 {{ margin-top: 3rem; }}
h3 {{ margin: 0 0 .5rem; font-size: 1.05rem; line-height: 1.35; }} h3 span {{ display: block; color: var(--mu); font-size: .85rem; font-weight: 400; }}
a {{ color: var(--ac); }} a:focus-visible {{ outline: 2px solid var(--ac); outline-offset: 2px; }}
ol {{ margin: 1.2rem 0 0; padding: 0; list-style: none; }} li {{ padding: 1.1rem 0; border-top: 1px solid var(--bo); }}
audio {{ width: 100%; height: 2.6rem; }}
li p {{ display: flex; flex-wrap: wrap; gap: .4rem 1.1rem; align-items: center; margin: .6rem 0 0; font-size: .92rem; }}
.b {{ padding: .4rem .8rem; border: 1px solid var(--ac); border-radius: 999px; text-decoration: none; }}
small, .n {{ color: var(--mu); }}
</style>
</head>
<body>
<main>
<h1>Áudio do guia</h1>
<p>Os capítulos do guia <a href="https://efrem.io/ia/">IA sem mágica</a> para ouvir ou baixar. <b>A voz é sintética</b>, não é a do autor. As referências, as notas e os experimentos ficam no texto.</p>
<p class="n" lang="en">Audio of <a href="https://efrem.io/ai/">AI Without the Magic</a>. <b>The voice is synthetic</b>, not the author’s. <a href="#english">Go to the English chapters</a>.</p>
{chr(10).join(blocos)}
</main>
</body>
</html>
"""


def tocador():
    q = lambda s: json.dumps(s, ensure_ascii=False)
    o = ['# Áudio dos capítulos (voz sintética). O tocador aparece só nos capítulos listados aqui.',
         '# Gerado pelo gerar.py do repositório efrem-io-guia-audio, onde moram os MP3. Não edite à mão.', f"base: {q(D['base'])}"]
    for l in T:
        o.append(f'{l}:')
        for x in D[l]:
            o += [f"  {x['ref']}:", f"    file: {x['arquivo']}", f"    seconds: {x['segundos']}", f"    sync: sincronia/{l}-{x['n']:02d}.json", f'    mb: {q(mb(x, l))}', '    parts:']
            o += [f'      - [{a}, {q(b)}]' for a, b in x['partes']]
    return '\n'.join(o) + '\n'


open(os.path.join(AQUI, 'index.html'), 'w', encoding='utf-8').write(pagina())
if len(sys.argv) > 1:
    open(sys.argv[1], 'w', encoding='utf-8').write(tocador())
