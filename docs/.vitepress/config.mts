import { defineConfig } from 'vitepress'
import data from './i18n.json'

const locales = Object.fromEntries(Object.entries(data).map(([id, entry]) => {
  const u = entry.ui
  const prefix = entry.route ? '/' + entry.route : ''
  const link = (page: string) => prefix + '/' + page
  return [entry.route || 'root', {
    label: entry.native,
    lang: entry.lang,
    dir: entry.dir,
    themeConfig: {
      nav: [{ text: u.designClock, link: link('design-your-clock') }, { text: u.guide, link: link('guide/start') }],
      sidebar: [
        { text: u.home, items: [
          { text: u.start, link: link('guide/start') },
          { text: u.designClock, link: link('design-your-clock') },
          { text: u.preview, link: link('guide/preview') },
          { text: u.releases, link: link('guide/releases') }
        ] },
        { text: u.guide, items: [
          { text: u.kindle, link: link('guide/kindle') },
          { text: u.eink, link: link('guide/eink') }
        ] }
      ]
    }
  }]
}))

export default defineConfig({
  title: 'Literature Clock Ink',
  description: 'Multilingual literary clocks for e-ink displays',
  base: process.env.DOCS_BASE || '/',
  cleanUrls: true,
  locales,
  themeConfig: { search: { provider: 'local' } }
})
