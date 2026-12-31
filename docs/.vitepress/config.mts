import { defineConfig } from 'vitepress'
import data from './i18n.json'
import flowLabels from '../../scripts/guide-flow-labels.json'
import groups from '../../scripts/navigation-groups.json'

const cliLabels: Record<string, string> = {
  'ar-AE':'خيارات CLI','de-DE':'CLI-Optionen','el-GR':'Επιλογές CLI','en-GB':'CLI options','en-US':'CLI options',
  eo:'CLI-opcioj','es-ES':'Parámetros de CLI','fr-FR':'Options CLI','he-IL':'אפשרויות CLI','it-IT':'Opzioni CLI',
  'ja-JP':'CLI オプション','ko-KR':'CLI 옵션','pl-PL':'Opcje CLI','pt-BR':'Opções de CLI','pt-PT':'Opções da CLI',
  'ru-RU':'Параметры CLI','zh-CN':'CLI 选项'
}

const locales = Object.fromEntries(Object.entries(data).map(([id, entry]) => {
  const u = entry.ui
  const prefix = entry.route ? '/' + entry.route : ''
  const link = (page: string) => prefix + '/' + page
  return [entry.route || 'root', {
    label: entry.native,
    lang: entry.lang,
    dir: entry.dir,
    themeConfig: {
      nav: [
        { text: u.home, link: prefix + '/' },
        { text: u.designClock, link: link('design-your-clock') }
      ],
      sidebar: [
        { text: u.home, items: [
          { text: flowLabels[id as keyof typeof flowLabels][0], link: link('guide/start') },
          { text: u.designClock, link: link('design-your-clock') }
        ] },
        { text: u.guide, items: [
          { text: groups[id as keyof typeof groups][0], items: [
            { text: flowLabels[id as keyof typeof flowLabels][1], link: link('guide/environment') },
            { text: flowLabels[id as keyof typeof flowLabels][2], link: link('guide/generate') },
            { text: cliLabels[id], link: link('guide/cli') }
          ] },
          { text: groups[id as keyof typeof groups][1], items: [
            { text: 'E-reader', link: link('guide/ereader') },
          ] }
        ] },
        { text: u.releases, link: link('guide/releases') }
      ]
    }
  }]
}))

export default defineConfig({
  title: 'Literature Clock Ink',
  description: 'Multilingual literary clocks for e-readers',
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: (process.env.DOCS_BASE || '/').replace(/\/$/, '') + '/favicon.svg' }]
  ],
  base: process.env.DOCS_BASE || '/',
  cleanUrls: true,
  locales,
  themeConfig: {
    search: { provider: 'local' },
    socialLinks: [
      { icon: 'github', link: 'https://github.com/cdmoro/literature-clock-ink' }
    ]
  }
})
