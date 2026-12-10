#!/usr/bin/env python3
from pathlib import Path
from generate import DATA
ROOT=Path(__file__).resolve().parents[1]
def name(lang,theme='auto'):
 if theme=='auto':return 'README.md' if lang=='en' else 'README.pt-BR.md'
 return f'README.{lang if lang=="en" else "pt-BR"}.{theme}.md'
def pic(lang,theme,kind):
 ext='svg' if kind=='profile' else 'gif'
 alt=('Richerland — Human Operating System' if kind=='profile' else 'The Playground — animated Unix terminal: sl, aafire, pipes.sh, cbonsai, nms and sudo stop_learning')
 lines=['<picture>']
 if kind=='playground':
  if theme=='auto':lines.append(f'  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/{kind}.{lang}.dark.png">')
  lines.append(f'  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/{kind}.{lang}.{theme if theme!="auto" else "light"}.png">')
 if theme=='auto':
  lines.append(f'  <source media="(prefers-color-scheme: dark)" srcset="./assets/{kind}.{lang}.dark.{ext}">')
 lines.append(f'  <img alt="{alt}" src="./assets/{kind}.{lang}.{theme if theme!="auto" else "light"}.{ext}" width="100%">')
 return '\n'.join(lines+['</picture>'])
for lang,d in DATA.items():
 for theme in ['auto','light','dark']:
  en=lang=='en'; label='Text version' if en else 'Versão textual'
  nav=f'[English](./{name("en",theme)}) · [Português](./{name("pt",theme)}) &nbsp; | &nbsp; [{"Auto" if en else "Automático"}](./{name(lang)}) · [{"Light" if en else "Claro"}](./{name(lang,"light")}) · [{"Dark" if en else "Escuro"}](./{name(lang,"dark")})'
  text=[f'<div align="center">\n\n{nav}\n\n</div>',pic(lang,theme,'profile'),f'<div align="center">\n\n### [{"Résumé / CV" if en else "Currículo / CV"}](https://github.com/richerland/resume) · [PDF](https://github.com/richerland/resume/blob/HEAD/dist/resume-{"en" if en else "pt-BR"}.pdf)\n\n</div>',pic(lang,theme,'playground'),f'<div align="center">\n\n[Website](https://richerland.com.br) · [Email](mailto:eu@richerland.com.br) · [{"Static playground" if en else "Terminal estático"}](./assets/playground.{lang}.{theme if theme!="auto" else "light"}.png)\n\n</div>',f'<details>\n<summary>{label}</summary>\n\n# Richerland\n\n{d["sub"]}\n\n## System info\n']
  for k,v in d['rows']:
   text[-1]+=f'\n- **{k}:** {v}'+(' '+d['stack'] if k=='Stack' else '')
  text[-1]+='\n\n## Mind graph\n\n'+d['core'][0]+': '+d['core'][1]+'\n'+''.join(f'\n- {a}: {b}' for a,b in d['nodes'])+'\n\n## Manifesto\n\n'+'\n'.join(f'{a} {b}  ' for a,b in d['manifesto'])+'\n\n</details>'
  (ROOT/name(lang,theme)).write_text('\n\n'.join(text)+'\n',encoding='utf-8')
