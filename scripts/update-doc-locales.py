# -*- coding: utf-8 -*-
"""Generate localized guides from docs/.vitepress/i18n.json."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
docs=root/'docs'
data=json.loads((docs/'.vitepress/i18n.json').read_text(encoding='utf-8'))
setup="""```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```"""
web="""```sh
npm ci
npm run docs:dev
```"""
for locale, entry in data.items():
    route=entry['route']
    folder=docs/route if route else docs
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'guide').mkdir(exist_ok=True)
    u,g=entry['ui'],entry['guide']
    prefix='/'+route if route else ''
    link=lambda page: prefix+'/'+page
    if locale not in ('es-ES','en-US'):
        (folder/'index.md').write_text(
            '---\nlayout: home\nhero:\n  name: Literature Clock Ink\n  text: '+json.dumps(g['intro'],ensure_ascii=False)+
            '\n  actions:\n    - theme: brand\n      text: ' + json.dumps(u['designClock'],ensure_ascii=False) + '\n      link: '+link('design-your-clock')+
            '\n    - theme: alt\n      text: '+json.dumps(u['start'],ensure_ascii=False)+'\n      link: '+link('guide/start')+'\n---\n',encoding='utf-8')
        (folder/'design-your-clock.md').write_text('---\nlayout: page\n---\n\n<ClockShowcase lang="'+locale+'" />\n',encoding='utf-8')
        pages={
          'start':(u['start'],[g['setup'],setup,g['generate'],f'[{u["designClock"]}]({link("design-your-clock")})',
                              f'[{u["preview"]}]({link("guide/preview")})']),
          'kindle':(u['kindle'],[g['kindle'],g['generate'],f'```sh\npython3 clock.py generate --locales {locale}\n```',g['transfer'],g['player']]),
          'eink':(u['eink'],[g['eink'],f'```sh\npython3 clock.py export --locales {locale} --out catalogue.json\n```',g['export']]),
          'releases':(u['releases'],[u['downloadSteps'], f'[GitHub · {u["releases"]}](https://github.com/cdmoro/literature-clock-ink/releases)', u['downloadMissing'], f'[{u["designClock"]}]({link("design-your-clock")})']),
        }
        for slug,(title,paragraphs) in pages.items():
            if slug in ('kindle', 'eink'): continue
            (folder/'guide'/f'{slug}.md').write_text('# '+title+'\n\n'+'\n\n'.join(paragraphs)+'\n',encoding='utf-8')
    (folder/'guide/preview.md').write_text('# '+u['preview']+'\n\n'+g['preview']+
        '\n\n```sh\npython3 clock.py preview\n```\n\n'+u['note']+
        '\n\n'+f'[{u["designClock"]}]({link("design-your-clock")})\n',encoding='utf-8')

import runpy
runpy.run_path(str(root / 'scripts/update-kindle-guides.py'))
runpy.run_path(str(root / 'scripts/update-eink-guides.py'))
