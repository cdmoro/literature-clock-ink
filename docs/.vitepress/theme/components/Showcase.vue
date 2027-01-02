<script setup lang="ts">
import { computed, ref, watch, onMounted, onBeforeUnmount } from 'vue'
import { withBase } from 'vitepress'
import entries from '../../i18n.json'
import samples from '../samples.json'
import fontPresets from '../../../../google-font-presets.json'
import Segmented from './Segmented.vue'
import FitPassage from './FitPassage.vue'
import { googleCss, cssCoverage, type SavedFont } from '../customFonts'
import { designLabel, artLabel } from '../designLabels'
import localeCharacters from '../locale-characters.json'
import showcaseLabels from '../../showcase-labels.json'
import { downloadInfo, downloadClock, pluginDownload } from '../clockDownloads'

const props = withDefaults(defineProps<{ lang?: string }>(), { lang: 'es-ES' })
type Entry = { native: string; route: string; lang: string; dir: string; ui: Record<string,string> }
type Sample = { quote: string; highlight: string; title: string; author: string; locale: string; time: string }
const languages = entries as Record<string,Entry>
const sampleAttributions: Record<string, { title: string; author: string }> = {
  'ar-AE': { title: 'دون كيجوت دي لا مانشا', author: 'ميغيل دي سرفانتس' },
  'de-DE': { title: 'Don Quijote', author: 'Miguel de Cervantes' },
  'el-GR': { title: 'Δον Κιχώτης', author: 'Μιγκέλ ντε Θερβάντες' },
  'eo': { title: 'Don Kiĥoto de la Manĉo', author: 'Miguel de Cervantes' },
  'en-GB': { title: 'Don Quixote of La Mancha', author: 'Miguel de Cervantes' },
  'en-US': { title: 'Don Quixote of La Mancha', author: 'Miguel de Cervantes' },
  'es-ES': { title: 'Don Quijote de la Mancha', author: 'Miguel de Cervantes' },
  'fr-FR': { title: 'Don Quichotte de la Manche', author: 'Miguel de Cervantes' },
  'he-IL': { title: 'דון קישוט איש לה מנצ׳ה', author: 'מיגל דה סרוונטס' },
  'it-IT': { title: 'Don Chisciotte della Mancha', author: 'Miguel de Cervantes' },
  'ja-JP': { title: 'ドン・キホーテ・デ・ラ・マンチャ', author: 'ミゲル・デ・セルバンテス' },
  'ko-KR': { title: '돈키호테', author: '미겔 데 세르반테스' },
  'pl-PL': { title: 'Don Kichot z La Manchy', author: 'Miguel de Cervantes Saavedra' },
  'pt-BR': { title: 'Dom Quixote de La Mancha', author: 'Miguel de Cervantes' },
  'pt-PT': { title: 'Dom Quixote de La Mancha', author: 'Miguel de Cervantes' },
  'ru-RU': { title: 'Дон Кихот', author: 'Мигель де Сервантес' },
  'zh-CN': { title: '堂吉诃德', author: '米格尔·德·塞万提斯' }
}
const u = computed(() => languages[props.lang]?.ui || languages['es-ES'].ui)
const t = (key: string) => u.value[key] || key
const locales = Object.keys(languages)
const data = samples as Record<string,Record<string,Sample>>
const layout = ref('vertical'), font = ref('serif'), theme = ref('light')
const dimensions = computed(() => layout.value === 'vertical' ? [758, 1024] : [1024, 758])
const centered = ref(false), bold = ref(false)
const bodyAlign = computed(() => centered.value ? 'center' : 'auto')
const header = ref('time'), headerText = ref('')
const headerAlign = ref('center'), timeFormat = ref('24'), attribution = ref('title_author'), creditAlign = ref('right')
const selected = ref([props.lang])
const multipleLanguages = ref(false)
const mode = computed(() => selected.value.length > 1 ? 'rotate' : 'single')
const custom = ref(false)
const themeMode = computed({
  get: () => custom.value ? 'color' : theme.value,
  set: (value: string) => {
    custom.value = value === 'color'
    if (value === 'light' || value === 'dark') theme.value = value
  }
})
type Palette = [string,string,string]
const palettes: Palette[] = [
  ['#17365d','#c03d21','#f7e8c5'], ['#253b31','#a33b20','#e4ecdb'],
  ['#e8d9b5','#ffffff','#17212d'], ['#145b63','#c7462d','#f3d9a3'],
  ['#ead9e8','#ffcc80','#241b35'], ['#70425c','#a31550','#fce8f2']
]
const colors = ref<Palette>([...palettes[0]])
const activePalette = computed(() => palettes.findIndex(palette => palette.every((color, index) => color.toLowerCase() === colors.value[index].toLowerCase())))
function applyPalette(p: Palette) { colors.value = [...p]; custom.value = true }
const showcaseHint = computed(() => (showcaseLabels as Record<string, {interfaceOnly: string}>)[props.lang] || (showcaseLabels as Record<string, {interfaceOnly: string}>)['en-US'])
const textFontInstallHint = computed(() => props.lang === 'es-ES'
  ? 'Para usar esta fuente en KOReader, instalala primero en el dispositivo; el plugin usa una fuente genérica si todavía no está disponible.'
  : 'To use this font in KOReader, install it on the device first; the plugin falls back to a generic family until it is available.')
const languagePicker = ref<HTMLDetailsElement | null>(null)
const fontPicker = ref<HTMLDetailsElement | null>(null)
function closePickersOutside(event: PointerEvent) {
  const target = event.target as Node
  if (languagePicker.value && !languagePicker.value.contains(target)) languagePicker.value.open = false
  if (fontPicker.value && !fontPicker.value.contains(target)) fontPicker.value.open = false
}
function label(l: string) {
  try { return new Intl.DisplayNames([props.lang], { type: 'language' }).of(l.split('-')[0]) + ' (' + l + ')' }
  catch { return (languages[l]?.native || l) + ' (' + l + ')' }
}
function flagCode(l: string) {
  const region = l.split('-')[1]?.toUpperCase()
  return region && /^[A-Z]{2}$/.test(region) ? region.toLowerCase() : ''
}
const paletteStyle = computed(() => {
  const [ink,strong,paper] = custom.value ? colors.value : theme.value === 'dark'
    ? ['#a3a3a3','#ffffff','#000000'] : ['#707070','#000000','#ffffff']
  return { '--ink': ink, '--strong': strong, '--paper': paper, '--decoration': custom.value ? ink : theme.value === 'dark' ? '#ffffff' : '#000000' }
})
const active = computed(() => selected.value[0] || props.lang)
const selectedSummary = computed(() => selected.value.length
  ? selected.value.map(label).join(', ')
  : t('languages'))
function toggleLanguage(locale: string) {
  if (!multipleLanguages.value) {
    selected.value = [locale]
    return
  }
  if (selected.value.includes(locale)) {
    if (selected.value.length > 1) selected.value = selected.value.filter(value => value !== locale)
  } else selected.value = [...selected.value, locale]
}
function selectAllLanguages() {
  const first = selected.value[0] || props.lang
  selected.value = [first, ...locales.filter(locale => locale !== first)]
}
function selectInterfaceLanguage() {
  selected.value = [props.lang]
  multipleLanguages.value = true
}
function toggleLanguageSelectionMode() {
  if (multipleLanguages.value) {
    selected.value = [selected.value[0] || (locales.includes(props.lang) ? props.lang : locales[0])]
    multipleLanguages.value = false
  } else {
    if (!selected.value.length) selected.value = [locales.includes(props.lang) ? props.lang : locales[0]]
    multipleLanguages.value = true
  }
}
const sample = computed(() => data['12:00'][active.value])
const localizedAttribution = (sample: Sample, locale: string) =>
  sample.title === 'Don Quijote de la Mancha' && sample.author === 'Miguel de Cervantes'
    ? sampleAttributions[locale] || { title: sample.title, author: sample.author }
    : { title: sample.title, author: sample.author }
const shownAttribution = computed(() => localizedAttribution(sample.value, active.value))
const shownTime = computed(() => {
  const [hours, minutes] = sample.value.time.split(':').map(Number)
  if (timeFormat.value !== '12') return sample.value.time
  return `${hours % 12 || 12}:${String(minutes).padStart(2, '0')} ${hours >= 12 ? 'PM' : 'AM'}`
})
const direction = computed<'rtl'|'ltr'>(() => languages[active.value].dir as 'rtl'|'ltr')
const parts = computed(() => {
  const s = sample.value
  const i = s.highlight ? s.quote.toLocaleLowerCase().indexOf(s.highlight.toLocaleLowerCase()) : -1
  return i < 0 ? [s.quote,'',''] : [s.quote.slice(0,i),s.quote.slice(i,i+s.highlight.length),s.quote.slice(i+s.highlight.length)]
})
function expandHeader(value: string) {
  return value.replace(/\{\{time\}\}|\{\{locale\}\}|\{\{language\}\}/g, token => (({
    '{{time}}': shownTime.value, '{{locale}}': active.value, '{{language}}': languages[active.value].native
  } as Record<string, string>)[token] || token))
}
const headerSides = computed(() => header.value === 'text' && headerText.value.split('||').length === 2
  ? headerText.value.split('||').map(s => expandHeader(s.trim())) : null)
const headerValid = computed(() => header.value !== 'text' || headerText.value.split('||').length <= 2)
const head = computed(() => {
  switch (header.value) {
    case 'time': return shownTime.value
    case 'locale': return active.value
    case 'language': return languages[active.value].native
    case 'time_locale': return shownTime.value + ' · ' + active.value
    case 'time_language': return shownTime.value + ' · ' + languages[active.value].native
    case 'text': return expandHeader(headerText.value)
    default: return ''
  }
})
const dl = (index: number) => designLabel(props.lang, index)
const al = (index: number) => artLabel(props.lang, index)
const textureFiles = import.meta.glob<string>('../../../../assets/textures/*.png', { eager: true, query: '?url', import: 'default' })
function textureUrl(name: string) { return textureFiles['../../../../assets/textures/' + name + '.png'] }
const presets = fontPresets
const library = ref<SavedFont[]>(presets.map(name => ({key: 'google:' + name, source: 'google', name})))
const fontNotice = ref('')
const fontLoading = ref(false)
const fontFailed = ref(false)
const fontAttempt = ref(0)
const fontStatusText = (es: string, en: string) => props.lang === 'es-ES' ? es : en
const cssCache = new Map<string, Promise<string>>()
function cachedGoogleCss(name: string) {
  let request = cssCache.get(name)
  if (!request) {
    request = fetch(googleCss(name, true)).then(r => {
      if (!r.ok) throw Error('Google Fonts weights')
      return r.text()
    }).catch(() => fetch(googleCss(name)).then(r => {
      if (!r.ok) throw Error('Google Fonts')
      return r.text()
    })).catch(error => { cssCache.delete(name); throw error })
    cssCache.set(name, request)
  }
  return request
}
const coverage = ref<((char: string) => boolean) | null>(null)
const ready = ref(false)
const customFamily = ref('')
const background = ref('plain'), border = ref('none')
const quoteSet = ref('one')
const downloadMetadata = ref<Awaited<ReturnType<typeof downloadInfo>> | null>(null)
const downloadUnavailable = ref(false)
const clockName = ref(''), downloading = ref(false), downloadError = ref(false)
const validClockName = computed(() => !clockName.value.trim() || (/^[a-zA-Z0-9 _-]{1,80}$/.test(clockName.value.trim()) && /[a-zA-Z0-9]/.test(clockName.value)))
function resolvedClockName() {
  const entered = clockName.value.trim().replace(/ +/g, '-')
  if (entered) return entered
  const now = new Date(), pad = (value: number) => String(value).padStart(2, '0')
  return `clock-${now.getFullYear()}${pad(now.getMonth() + 1)}${pad(now.getDate())}-${pad(now.getHours())}${pad(now.getMinutes())}${pad(now.getSeconds())}`
}
onMounted(async () => {
  try { downloadMetadata.value = await downloadInfo() } catch { downloadUnavailable.value = true }
})
async function saveTextClock() {
  if (!downloadMetadata.value || !valid.value || !validClockName.value || downloading.value) return
  downloading.value = true; downloadError.value = false
  try {
    const [width, height] = dimensions.value
    await downloadClock({
      name: resolvedClockName(), locales: [...selected.value],
      quoteSet: quoteSet.value as 'one' | 'all', info: downloadMetadata.value,
      design: {
        layout: layout.value, width, height, theme: theme.value,
        font: ['serif', 'sans', 'monospace'].includes(font.value) ? font.value : 'serif',
        // Leave this out when no custom font is selected. KOReader's JSON
        // decoder represents explicit null as a function sentinel in Lua.
        font_name: chosenFont.value?.name,
        font_weight: bold.value ? 'bold' : 'regular', body_align: bodyAlign.value,
        header: { content: header.value, text: headerText.value, align: headerAlign.value, time_format: timeFormat.value },
        attribution: { style: attribution.value, align: creditAlign.value },
        ink: .36, highlight: 0, max_font_size: 160,
        colors: custom.value ? { text: colors.value[0], highlight: colors.value[1], background: colors.value[2] }
          : { text: null, highlight: null, background: null },
        background_style: background.value, border: border.value,
      },
    })
  } catch { downloadError.value = true }
  finally { downloading.value = false }
}
const chosenFont = computed(() => library.value.find(f => f.key === font.value))
const fontOptions = computed(() => [
  {value:'serif', label:t('serif')}, {value:'sans', label:t('sans')},
  {value:'monospace', label:t('mono')}, ...library.value.map(spec => ({value:spec.key, label:spec.name}))
])
function fontOptionFamily(value: string) {
  if (value === 'serif') return 'Georgia, "Noto Serif", serif'
  if (value === 'sans') return 'system-ui, sans-serif'
  if (value === 'monospace') return 'ui-monospace, monospace'
  const spec = library.value.find(f => f.key === value)
  return spec ? '"' + spec.name.replace(/["\\]/g, '') + '", serif' : 'serif'
}
const family = computed(() => chosenFont.value ? customFamily.value || 'serif' : ({
  serif:'Georgia, "Noto Serif", "Noto Serif CJK SC", serif',
  sans:'system-ui, "Noto Sans CJK SC", sans-serif',
  monospace:'ui-monospace, "Noto Sans Mono", monospace'
}[font.value] || 'serif'))
let fontStyle: HTMLStyleElement | undefined
let loadedFace: FontFace | undefined
const menuFontStyles = new Map<string, HTMLStyleElement>()
let loadVersion = 0
async function loadFontMenuStyles() {
  await Promise.all(library.value.map(async spec => {
    if (menuFontStyles.has(spec.key)) return
    try {
      const css = await cachedGoogleCss(spec.name)
      const style = document.createElement('style')
      style.textContent = css
      document.head.appendChild(style)
      menuFontStyles.set(spec.key, style)
      const family = spec.name.replace(/["\\]/g, '')
      await Promise.all([document.fonts.load('16px "' + family + '"'), document.fonts.load('700 16px "' + family + '"')])
    } catch { /* Keep the option visible with its fallback font. */ }
  }))
}
function onFontPickerToggle(event: Event) {
  if ((event.currentTarget as HTMLDetailsElement).open) void loadFontMenuStyles()
}
function chooseFont(value: string) {
  font.value = value
  if (fontPicker.value) fontPicker.value.open = false
}
onMounted(() => {
  document.addEventListener('pointerdown', closePickersOutside)
  try {
    const saved = JSON.parse(localStorage.getItem('literary-clock-fonts') || '{}')
    if (Array.isArray(saved.fonts)) {
      for (const f of saved.fonts as SavedFont[]) {
        if (f && f.source === 'google' && typeof f.key === 'string' &&
            typeof f.name === 'string' && !library.value.some(x => x.key === f.key)) library.value.push(f)
      }
    }
    if (saved.options && typeof saved.options === 'object') restoreOptions(saved.options)
    else if (['serif','sans','monospace'].includes(saved.selected) || library.value.some(f => f.key === saved.selected)) font.value = saved.selected
  } catch {}
  ready.value = true
})
function currentOptions() {
  return { layout: layout.value, font: font.value, theme: theme.value, centered: centered.value, bold: bold.value,
    header: header.value, headerText: headerText.value, headerAlign: headerAlign.value, timeFormat: timeFormat.value,
    attribution: attribution.value, creditAlign: creditAlign.value, mode: mode.value, locale: selected.value[0] || props.lang,
    selected: selected.value, custom: custom.value, colors: colors.value,
    background: background.value, border: border.value, quoteSet: quoteSet.value }
}
function restoreOptions(o: Record<string, any>) {
  if (['vertical','horizontal'].includes(o.layout)) layout.value = o.layout
  if (typeof o.font === 'string' && (['serif','sans','monospace'].includes(o.font) || library.value.some(f => f.key === o.font))) font.value = o.font
  if (['light','dark'].includes(o.theme)) theme.value = o.theme
  if (typeof o.centered === 'boolean') centered.value = o.centered
  if (typeof o.bold === 'boolean') bold.value = o.bold
  if (['time','language','locale','time_language','time_locale','text','none'].includes(o.header)) header.value = o.header
  if (typeof o.headerText === 'string') headerText.value = o.headerText
  if (['left','center','right'].includes(o.headerAlign)) headerAlign.value = o.headerAlign
  if (['12','24'].includes(o.timeFormat)) timeFormat.value = o.timeFormat
  if (['title_author','author_title','inline','title','author','none'].includes(o.attribution)) attribution.value = o.attribution
  if (['left','center','right'].includes(o.creditAlign)) creditAlign.value = o.creditAlign
  if (Array.isArray(o.selected)) {
    const restored = o.selected.filter((l: unknown): l is string => typeof l === 'string' && locales.includes(l))
    selected.value = restored.length ? restored : [props.lang]
  } else if (locales.includes(o.locale)) selected.value = [o.locale]
  if (typeof o.custom === 'boolean') custom.value = o.custom
  if (Array.isArray(o.colors) && o.colors.length === 3 && o.colors.every((c: unknown) => typeof c === 'string' && /^#[\da-f]{6}$/i.test(c))) colors.value = [...o.colors] as Palette
  if (['plain','paper','lines','dots','botanical','waves','landscape'].includes(o.background)) background.value = o.background
  if (['none','thin','rounded','double','ornament','deco'].includes(o.border)) border.value = o.border
  if (['all','one'].includes(o.quoteSet || o.imageSet)) quoteSet.value = o.quoteSet || o.imageSet
}
watch([library, layout, font, theme, centered, bold, header, headerText, timeFormat, quoteSet,
  headerAlign, attribution, creditAlign, selected, custom, colors, background, border], () => {
  if (ready.value) try { localStorage.setItem('literary-clock-fonts', JSON.stringify({fonts: library.value, selected: font.value, options: currentOptions()})) } catch {}
}, {deep: true})
watch([chosenFont, ready, fontAttempt], async ([f, isReady]) => {
  if (!isReady) return
  const version = ++loadVersion
  coverage.value = null; customFamily.value = ''; fontNotice.value = ''; fontFailed.value = false; fontLoading.value = !!f
  fontStyle?.remove(); fontStyle = undefined
  if (loadedFace) { document.fonts.delete(loadedFace); loadedFace = undefined }
  if (!f) return
  try {
    if (f.source === 'google') {
      const css = await cachedGoogleCss(f.name)
      if (version !== loadVersion) return
      fontStyle = document.createElement('style')
      fontStyle.textContent = css
      document.head.appendChild(fontStyle)
      customFamily.value = '"' + f.name.replace(/["\\]/g, '') + '", serif'
      coverage.value = cssCoverage(css) || null
      await document.fonts.load('16px "' + f.name + '"', sample.value.quote)
      await document.fonts.load('700 16px "' + f.name + '"', sample.value.quote)
    }
  } catch {
    if (version === loadVersion) {
      fontFailed.value = true
      fontNotice.value = fontStatusText('No se pudo cargar la fuente. Revisá el archivo o la conexión.', 'Could not load the font. Check the file or internet connection.')
    }
  } finally {
    if (version === loadVersion) fontLoading.value = false
  }
}, {immediate: true})
const affected = computed(() => {
  if (!chosenFont.value || !coverage.value) return []
  const list = selected.value
  const chars = localeCharacters as Record<string, {quote: string; title: string; author: string}>
  return list.filter(l => {
    const fields = chars[l]
    if (!fields) return false
    const credit = localizedAttribution(fields, l)
    const text = fields.quote + (attribution.value === 'none' ? '' : credit.title + credit.author) +
      (header.value === 'text' ? headerText.value : '') +
      (['language', 'time_language'].includes(header.value) ? languages[l].native : '')
    return [...text].some(c => !/[\s\p{C}]/u.test(c) && !coverage.value!(c))
  })
})
const textureStyle = computed(() => {
  const url = textureUrl(background.value)
  if (background.value === 'paper' && url) {
    return {backgroundColor:'var(--decoration)', maskImage:'url("' + url + '")',
      maskSize:(512 / dimensions.value[0] * 100) + '% auto', maskRepeat:'repeat', maskPosition:'left top', opacity:.12}
  }
  return url ? {backgroundColor:'var(--decoration)', maskImage:'url("' + url + '")',
    maskSize:'cover', maskPosition:'center', opacity:background.value === 'botanical' ? .075 : .055} : {display:'none'}
})
const frameStyle = computed(() => {
  const url = ['ornament','deco'].includes(border.value) ? textureUrl(border.value) : ''
  return url ? {backgroundColor:'var(--decoration)', maskImage:'url("' + url + '")',
    maskSize:'100% 100%', opacity:.35} : {display:'none'}
})

onBeforeUnmount(() => {
  document.removeEventListener('pointerdown', closePickersOutside)
  ++loadVersion; fontStyle?.remove()
  for (const style of menuFontStyles.values()) style.remove()
  if (loadedFace) document.fonts.delete(loadedFace)
})

const opts = (pairs: [string,string,string?][]) => pairs.map(([value,key,icon]) => ({value,label:t(key),icon}))
const orientations = computed(() => opts([['vertical','portrait','vertical'],['horizontal','landscape','horizontal']]))
const alignments = computed(() => opts([['left','left','left'],['center','center','center'],['right','right','right']]))
const themes = computed(() => opts([['light','light','light'],['dark','dark','dark'],['color','color','color']]))
const quoteSetOptions = computed(() => props.lang === 'es-ES'
  ? [{ value: 'one', label: 'Una cita' }, { value: 'all', label: 'Todas' }]
  : [{ value: 'one', label: 'One quote' }, { value: 'all', label: 'All quotes' }])
const valid = computed(() => headerValid.value && selected.value.length > 0)
function reset() {
  layout.value = 'vertical'
  font.value = 'serif'
  background.value = 'plain'; border.value = 'none'
  quoteSet.value = 'one'
  centered.value = false
  bold.value = false
  theme.value = 'light'
  header.value = 'time'
  timeFormat.value = '24'
  headerText.value = ''
  headerAlign.value = 'center'
  attribution.value = 'title_author'
  creditAlign.value = 'right'
  selected.value = [props.lang]
  custom.value = false
  colors.value = [...palettes[0]]
}
const previewLink = computed(() => {
  const route = languages[props.lang].route
  return withBase((route ? '/' + route : '') + '/guide/generate#interactive-preview')
})
</script>

<template>
  <div class="showcase" :dir="languages[lang]?.dir || 'ltr'">
    <div class="download-box">
      <div class="download-head">
        <p>{{ t('purpose') }}</p>
        <div class="command-actions">
          <button type="button" @click="reset">{{ t('reset') }}</button>
        </div>
      </div>
      <div class="download-row">
        <div v-if="downloadMetadata" class="command-actions">
          <button class="download-button primary" type="button" :disabled="!valid || !validClockName || downloading" @click="saveTextClock">
            <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M12 3v12m-5-5 5 5 5-5M4 17v4h16v-4" /></svg>
            {{ props.lang === 'es-ES' ? 'Descargar reloj · instalar en LiteratureClock/clocks/' : 'Download clock · install in LiteratureClock/clocks/' }}
          </button>
          <a class="download-button secondary" :href="pluginDownload(downloadMetadata.plugin_version)">
            <svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 11h-1V7a2 2 0 0 0-2-2h-4V4a2 2 0 1 0-4 0v1H5a2 2 0 0 0-2 2v4h1a2 2 0 1 1 0 4H3v4a2 2 0 0 0 2 2h4v-1a2 2 0 1 1 4 0v1h4a2 2 0 0 0 2-2v-4h1a2 2 0 1 0 0-4Z" /></svg>
            {{ props.lang === 'es-ES' ? 'Descargar plugin · instalar en koreader/plugins/' : 'Download plugin · install in koreader/plugins/' }}
          </a>
        </div>
      </div>
      <details class="name-details">
        <summary>{{ props.lang === 'es-ES' ? 'Personalizar nombre del archivo (opcional)' : 'Customize file name (optional)' }}</summary>
        <label>{{ props.lang === 'es-ES' ? 'Nombre del reloj' : 'Clock name' }}
          <input v-model="clockName" maxlength="80" :placeholder="props.lang === 'es-ES' ? 'Se genera automáticamente si queda vacío' : 'Generated automatically when empty'" :aria-invalid="!validClockName" />
        </label>
      </details>
      <div class="download-notes">
        <p v-if="downloadError" role="alert">{{ props.lang === 'es-ES' ? 'No se pudo preparar la descarga. Intentá de nuevo.' : 'Could not prepare the download. Please try again.' }}</p>
        <p v-if="downloadUnavailable" role="alert">{{ props.lang === 'es-ES' ? 'Las descargas no están disponibles en este momento.' : 'Downloads are currently unavailable.' }}</p>
        <p class="note">{{ props.lang === 'es-ES' ? 'El paquete incluye instrucciones. Tus relojes se guardan fuera del plugin.' : 'The package includes instructions. Your clocks are stored outside the plugin.' }}</p>
      </div>
    </div>
    <div class="workspace">
      <div class="controls">
        <fieldset>
          <p class="note">{{ props.lang === 'es-ES'
            ? 'El reloj descargado guarda estas opciones como valores iniciales. Mientras está abierto, podés cambiar temporalmente la fuente, la alineación del texto y la visibilidad y alineación de cabecera y atribución desde el plugin. La paleta queda guardada en el reloj; el plugin no permite editar colores, fondos ni bordes. La vista previa es aproximada.'
            : 'The downloaded clock saves these options as its initial settings. While it is open, you can temporarily change the font, text alignment, and the visibility and alignment of the header and attribution from the plugin. The palette is saved in the clock; the plugin cannot edit colors, backgrounds, or borders. Preview is approximate.' }}</p>
        </fieldset>
        <div class="layout-theme">
          <fieldset><legend>{{ t('orientation') }}</legend>
            <Segmented v-model="layout" :label="t('orientation')" :options="orientations" icon-only />
          </fieldset>
          <fieldset class="theme-field"><legend>{{ t('theme') }}</legend>
            <Segmented v-model="themeMode" :label="t('theme')" :options="themes" />
          </fieldset>
        </div>
        <fieldset v-if="custom" class="palette-field">
          <p class="note">{{ t('colorNote') }}</p>
          <p>{{ t('presets') }}</p>
          <div class="swatches">
            <button v-for="(p,i) in palettes" :key="i" class="swatch" :class="{active:activePalette === i}" :aria-label="t('presets') + ' ' + (i+1)" :aria-pressed="activePalette === i" @click="applyPalette(p)">
              <span v-for="c in p" :key="c" :style="{ background:c }"></span>
            </button>
          </div>
          <div class="colors">
            <label>{{ t('textColor') }} <input type="color" v-model="colors[0]"></label>
            <label>{{ t('highlightColor') }} <input type="color" v-model="colors[1]"></label>
            <label>{{ t('backgroundColor') }} <input type="color" v-model="colors[2]"></label>
          </div>
        </fieldset>
        <div class="font-field">
        <fieldset><legend>{{ t('font') }}</legend>
          <div class="font-controls">
            <details ref="fontPicker" class="font-picker font-select" @toggle="onFontPickerToggle">
              <summary :aria-label="t('font')"><span :style="{fontFamily: fontOptionFamily(font)}">{{ chosenFont?.name || t(font === 'serif' ? 'serif' : font === 'sans' ? 'sans' : 'mono') }}</span></summary>
              <div class="font-menu">
                <button v-for="option in fontOptions" :key="option.value" type="button" class="font-option"
                  :class="{active:font === option.value}" :style="{fontFamily:fontOptionFamily(option.value)}" @click="chooseFont(option.value)">
                  <span>{{ option.label }}</span><span v-if="font === option.value" aria-hidden="true">✓</span>
                </button>
              </div>
            </details>
            <button type="button" class="bold-toggle" :class="{ active: centered }" :aria-pressed="centered"
              :aria-label="t('centerText')" :title="t('centerText')" @click="centered = !centered">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18M6 10h12M3 15h18M6 20h12" /></svg>
            </button>
            <button type="button" class="bold-toggle" :class="{ active: bold }" :aria-pressed="bold"
              :aria-label="t('bold')" :title="t('bold')" @click="bold = !bold"><strong>B</strong></button>
          </div>
          <p v-if="affected.length" class="font-warning" role="status">{{ dl(13) }} {{ affected.join(', ') }}. {{ dl(14) }}</p>
          <p v-if="fontNotice && !fontFailed" class="font-warning" role="status">{{ fontNotice }}</p>
          <p v-if="chosenFont" class="note">{{ textFontInstallHint }}</p>
        </fieldset>
        </div>
        <fieldset><legend>{{ t('header') }}</legend>
          <div class="select-alignment">
          <label class="select-wrap"><select v-model="header" :aria-label="t('header')">
            <option v-for="[v,k] in [['time','time'],['language','language'],['locale','code'],['time_language','timeLanguage'],['time_locale','timeCode'],['text','text'],['none','none']]" :key="v" :value="v">{{ t(k) }}</option>
          </select></label>
          <Segmented v-if="header !== 'none'" v-model="timeFormat" :label="t('timeFormat')" :options="[{value:'12',label:'12'},{value:'24',label:'24'}]" />
          <Segmented v-if="header !== 'none' && !headerSides" v-model="headerAlign" :label="t('headerAlign')" :options="alignments" icon-only />
          </div>
          <template v-if="header === 'text'">
            <input v-model="headerText" maxlength="120" :aria-label="t('text')" :aria-invalid="!headerValid" />
            <p class="header-hint">{{ t('headerHint') }} <code>||</code> · <code v-pre>{{time}}</code> · <code v-pre>{{locale}}</code> · <code v-pre>{{language}}</code></p>
            <p v-if="!headerValid" class="header-error" role="alert">{{ t('headerError') }}</p>
          </template>
        </fieldset>
        <fieldset><legend>{{ t('attribution') }}</legend>
          <div class="select-alignment">
          <label class="select-wrap"><select v-model="attribution" :aria-label="t('attribution')">
            <option v-for="[v,k] in [['title_author','titleAuthor'],['author_title','authorTitle'],['inline','inline'],['title','bookOnly'],['author','authorOnly'],['none','none']]" :key="v" :value="v">{{ k === 'bookOnly' ? (props.lang === 'es-ES' ? 'Solo libro' : 'Book only') : k === 'authorOnly' ? (props.lang === 'es-ES' ? 'Solo autor' : 'Author only') : t(k) }}</option>
          </select></label>
          <Segmented v-if="attribution !== 'none'" v-model="creditAlign" :label="t('creditAlign')" :options="alignments" icon-only />
          </div>
        </fieldset>
        <fieldset><legend>{{ t('languages') }}</legend>
          <details ref="languagePicker" class="language-picker">
            <summary :aria-label="t('languages')"><span>{{ selectedSummary }}</span></summary>
            <div class="language-menu">
              <div class="actions">
                <button @click="toggleLanguageSelectionMode">{{ multipleLanguages ? (props.lang === 'es-ES' ? 'Seleccionar un idioma' : 'Single language') : (props.lang === 'es-ES' ? 'Selección múltiple' : 'Multiple selection') }}</button>
                <button v-if="multipleLanguages" @click="selectAllLanguages">{{ t('all') }}</button>
                <button @click="selectInterfaceLanguage">{{ props.lang === 'es-ES' ? 'Seleccionar solo idioma de la interfaz' : showcaseHint.interfaceOnly }}</button>
              </div>
              <div class="languages"><label v-for="l in locales" :key="`${multipleLanguages ? 'multiple' : 'single'}-${l}`"><input :type="multipleLanguages ? 'checkbox' : 'radio'" :checked="selected.includes(l)" :disabled="multipleLanguages && selected.length === 1 && selected.includes(l)" @change="toggleLanguage(l)"><img v-if="flagCode(l)" class="language-flag" :src="withBase('/flags/' + flagCode(l) + '.png')" alt=""><span v-else class="language-flag" aria-hidden="true">🌐</span><span class="language-name">{{ label(l) }}</span></label></div>
            </div>
          </details>
        </fieldset>
        <div class="background-border">
          <fieldset><legend>{{ dl(2) }}</legend>
            <label class="select-wrap"><select v-model="background" :aria-label="dl(2)">
              <option v-for="[v,i] in [['plain',3],['paper',4],['lines',5],['dots',6]]" :key="v" :value="v">{{ dl(i) }}</option>
              <option v-for="[v,i] in [['botanical',0],['waves',1],['landscape',2]]" :key="v" :value="v">{{ al(i) }}</option>
            </select></label>
          </fieldset>
          <fieldset><legend>{{ dl(9) }}</legend>
            <label class="select-wrap"><select v-model="border" :aria-label="dl(9)">
              <option v-for="[v,i] in [['none',10],['thin',11]]" :key="v" :value="v">{{ dl(i) }}</option>
              <option value="rounded">{{ props.lang === 'es-ES' ? 'Fino redondeado' : 'Thin rounded' }}</option>
              <option :value="'double'">{{ dl(12) }}</option>
              <option v-for="[v,i] in [['ornament',3],['deco',4]]" :key="v" :value="v">{{ al(i) }}</option>
            </select></label>
          </fieldset>
        </div>
        <p v-if="background !== 'plain' || border !== 'none'" class="note">{{ props.lang === 'es-ES'
          ? 'El fondo y el borde se guardan como imagen dentro del ZIP; no se pueden cambiar desde los controles del plugin.'
          : 'The background and border are saved as an image in the ZIP; they cannot be changed from the plugin controls.' }}</p>
        <fieldset class="quote-set-field">
          <legend>{{ props.lang === 'es-ES' ? 'Citas por minuto' : 'Quotes per minute' }}</legend>
          <Segmented v-model="quoteSet" :label="props.lang === 'es-ES' ? 'Citas por minuto' : 'Quotes per minute'" :options="quoteSetOptions" />
          <p class="note">{{ quoteSet === 'all'
            ? (props.lang === 'es-ES' ? 'Conserva todas las variantes. El reloj puede mostrar una cita distinta para el mismo minuto en otros días; el catálogo ocupa más espacio.' : 'Keeps every available variant. The clock can show a different quote for the same minute on another day; the catalogue uses more space.')
            : (props.lang === 'es-ES' ? 'Conserva una cita por minuto. El catálogo ocupa menos espacio y la cita de cada minuto no cambia.' : 'Keeps one quote per minute. The catalogue uses less space and each minute keeps the same quote.') }}</p>
        </fieldset>
      </div>
      <aside class="preview">
        <div class="screen" :class="[layout, 'border-' + border, { 'font-pending': fontLoading || fontFailed }]" :style="[paletteStyle, { fontFamily: family, aspectRatio: dimensions[0] + ' / ' + dimensions[1], paddingTop: header === 'none' ? '7%' : undefined, '--short-side': Math.min(1, dimensions[1] / dimensions[0]) * 100 + 'cqw' }]">
          <div v-if="fontLoading || fontFailed" class="font-overlay" role="status" aria-live="polite">
            <template v-if="fontLoading">{{ fontStatusText('Cargando fuente…', 'Loading font…') }}</template>
            <template v-else>
              <span>{{ fontNotice }}</span>
              <button type="button" @click="fontAttempt++">{{ fontStatusText('Reintentar', 'Retry') }}</button>
            </template>
          </div>
          <div class="texture" :style="textureStyle" aria-hidden="true"></div>
          <div class="art-frame" :style="frameStyle" aria-hidden="true"></div>
          <div v-if="header !== 'none'" class="head" :style="{ textAlign: headerAlign as any }">
            <div v-if="headerSides" class="head-sides" dir="ltr"><span dir="auto">{{ headerSides[0] }}</span><span dir="auto">{{ headerSides[1] }}</span></div>
            <template v-else>{{ head }}</template>
          </div>
          <FitPassage :parts="parts" :direction="direction" :family="family" :alignment="centered ? 'center' : (direction === 'rtl' ? 'right' : 'left')" :bold="bold" />
          <div v-if="attribution !== 'none'" class="credit" :style="{ textAlign: creditAlign as any }">
            <template v-if="attribution === 'inline'">{{ shownAttribution.title }}, {{ shownAttribution.author }}</template>
            <template v-else-if="attribution === 'title'">{{ shownAttribution.title }}</template>
            <template v-else-if="attribution === 'author'">{{ shownAttribution.author }}</template>
            <template v-else><div>{{ attribution === 'author_title' ? shownAttribution.author : shownAttribution.title }}</div><div>{{ attribution === 'author_title' ? shownAttribution.title : shownAttribution.author }}</div></template>
          </div>
        </div>
        <p class="note">{{ t('note') }} <a :href="previewLink">{{ t('preview') }}</a></p>

      </aside>
    </div>
  </div>
</template>
<style scoped>
.showcase{max-width:1120px;margin:auto;padding:20px 24px 48px;color:var(--vp-c-text-1)}
.download-box{border:1px solid var(--vp-c-divider);border-radius:12px;padding:14px 16px;margin-bottom:22px;background:var(--vp-c-bg-soft)}
.download-row{display:flex;align-items:center;gap:10px;margin-top:12px}
.name-details{margin-top:10px;font-size:13px;color:var(--vp-c-text-2)}.name-details summary{display:inline-block;cursor:pointer;text-decoration:underline;text-underline-offset:3px}.name-details label{display:grid;gap:4px;max-width:360px;margin-top:8px;font-size:13px}.name-details input{font-size:14px}
.download-notes{display:grid;gap:4px;margin-top:8px}.download-notes p{margin:0}.download-notes [role=alert]{color:var(--vp-c-danger-1);font-size:13px}
.download-head{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.download-head p{flex:1;min-width:180px;margin:0;font-weight:600}
button{cursor:pointer;border:1px solid var(--vp-c-divider);border-radius:8px;padding:6px 12px;color:var(--vp-c-text-1);background:var(--vp-c-bg)}
.command-actions{display:flex;gap:8px;flex-wrap:wrap}
.download-button{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:38px;padding:7px 12px;border:1px solid var(--vp-c-divider);border-radius:8px;font:inherit;line-height:1.25;text-decoration:none;white-space:nowrap}
.download-button svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}
.download-button.primary{background:var(--vp-c-brand-1);border-color:var(--vp-c-brand-1);color:var(--vp-c-white)}
.download-button.secondary{background:var(--vp-c-bg);color:var(--vp-c-text-1)}
.download-button.secondary:hover{border-color:var(--vp-c-brand-1);color:var(--vp-c-brand-1)}
.download-button:disabled{opacity:.5;cursor:not-allowed}
button:disabled{opacity:.5;cursor:not-allowed}
pre{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.5;padding:12px;background:var(--vp-c-bg);border-radius:8px;font-size:13px;text-align:left}
.workspace{display:grid;grid-template-columns:minmax(0,1fr) minmax(250px,.9fr);gap:28px;align-items:start}
.layout-theme{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;align-items:end;min-width:0}.layout-theme :deep(.segments){margin:0}.layout-theme :deep(.segments button){min-width:32px}.controls{display:grid;gap:12px;min-width:0}fieldset{min-width:0;border:0;padding:0;margin:0}
legend{font-size:13px;font-weight:650;padding:0;margin-bottom:4px;color:var(--vp-c-text-2)}
.font-select{flex:1;min-width:100px}
.font-picker{position:relative;min-width:0}.font-picker>summary{position:relative;display:flex;align-items:center;height:38px;padding:0 32px 0 10px;border:1px solid var(--vp-c-divider);border-radius:8px;background:var(--vp-c-bg);color:var(--vp-c-text-1);cursor:pointer;list-style:none;font-size:14px}
.font-picker>summary::-webkit-details-marker{display:none}.font-picker>summary::after{content:"";position:absolute;inset-inline-end:13px;top:14px;width:8px;height:8px;border-inline-end:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);color:var(--vp-c-text-2)}
.font-picker>summary span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.font-menu{position:absolute;z-index:6;inset-inline:0;top:calc(100% + 4px);max-height:260px;overflow-y:auto;padding:5px;border:1px solid var(--vp-c-divider);border-radius:8px;background:var(--vp-c-bg);box-shadow:0 8px 24px #0002}
.font-option{display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;min-height:42px;padding:8px 10px;border:0;border-radius:6px;background:transparent;color:var(--vp-c-text-1);font-size:15px;text-align:start}
.font-option:hover,.font-option.active{background:var(--vp-c-bg-soft)}.font-option.active{color:var(--vp-c-brand-1)}
.file-label{display:block;font-size:13px;margin:6px 0}.file-label input{height:auto!important;padding:5px!important;font-size:12px!important;appearance:auto!important}
.font-warning{font-size:13px;color:var(--vp-c-warning-1);line-height:1.5}
.font-controls{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.theme-field :deep(.segments){margin:0;flex-wrap:nowrap}
.font-controls :deep(.segments){margin-top:0;flex:1 1 auto}
.font-field .select-wrap,.font-field select{width:100%}
.bold-toggle{height:38px;padding:0 10px;border-radius:8px}
.bold-toggle svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round}
.bold-toggle.active{background:var(--vp-c-brand-soft);color:var(--vp-c-brand-1)}
.size-inputs{display:flex;gap:8px}.size-inputs label{flex:1;min-width:0;font-size:13px}
.background-border{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;min-width:0}
.select-alignment{display:flex;align-items:center;gap:8px;min-width:0}
.select-alignment .select-wrap{flex:1;min-width:0}
.select-alignment .select-wrap{margin:4px 0 0}
.select-alignment :deep(.segments){margin:4px 0 0}
.font-field .select-wrap{margin:4px 0 0}
.select-alignment :deep(.segments){flex-wrap:nowrap}
.select-alignment :deep(.segments button){padding:8px;min-width:30px}
.select-wrap{position:relative;display:block;margin:5px 0;min-width:0}
.select-wrap::after{content:"";position:absolute;inset-inline-end:13px;top:50%;width:8px;height:8px;border-inline-end:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-65%) rotate(45deg);pointer-events:none;color:var(--vp-c-text-2)}
select,input:not([type=checkbox]):not([type=radio]):not([type=color]):not([type=range]){appearance:none;width:100%;height:38px;border:1px solid var(--vp-c-divider);border-radius:8px;padding:0 32px 0 10px;background:var(--vp-c-bg);color:var(--vp-c-text-1);font:inherit}
fieldset :deep(.segments){margin-top:4px}.language-picker{position:relative;margin:5px 0;min-width:0}
.language-picker>summary{position:relative;display:flex;align-items:center;height:38px;padding:0 32px 0 10px;border:1px solid var(--vp-c-divider);border-radius:8px;background:var(--vp-c-bg);color:var(--vp-c-text-1);cursor:pointer;list-style:none;font-size:14px}
.language-picker>summary::-webkit-details-marker{display:none}.language-picker>summary::after{content:"";position:absolute;inset-inline-end:13px;top:14px;width:8px;height:8px;border-inline-end:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);color:var(--vp-c-text-2)}
.language-picker>summary span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.language-menu{position:absolute;z-index:5;inset-inline:0;top:calc(100% + 4px);max-height:260px;overflow-y:auto;padding:8px 10px;border:1px solid var(--vp-c-divider);border-radius:8px;background:var(--vp-c-bg);box-shadow:0 8px 24px #0002}
.language-menu .actions{margin:0 0 6px}.languages{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 8px;font-size:13px}
.languages label{display:flex;align-items:center;gap:7px;min-width:0;white-space:nowrap}.language-flag{width:20px;height:15px;flex:none;object-fit:cover;text-align:center}.language-name{overflow:hidden;text-overflow:ellipsis}
.actions,.swatches,.colors{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.swatch{display:flex;padding:4px;gap:3px;border-radius:10px;border-color:var(--vp-c-divider);transition:border-color .15s,box-shadow .15s}.swatch.active{border-color:var(--vp-c-brand-1);box-shadow:0 0 0 1px var(--vp-c-brand-1)}.swatch span{width:19px;height:24px;border-radius:5px;border:1px solid #8885}
.colors{gap:12px;margin-top:12px}.colors label{display:grid;gap:5px;font-size:12px;color:var(--vp-c-text-2)}.colors input{appearance:none;display:block;width:46px;height:36px;padding:3px;border:1px solid var(--vp-c-divider);border-radius:9px;background:var(--vp-c-bg);cursor:pointer}
.colors input::-webkit-color-swatch-wrapper{padding:0}.colors input::-webkit-color-swatch{border:0;border-radius:5px}.colors input::-moz-color-swatch{border:0;border-radius:5px}
.preview{position:sticky;top:85px;min-width:0}
.screen{position:relative;container-type:inline-size;isolation:isolate;display:flex;flex-direction:column;gap:4%;padding:5% 6%;border:8px solid #393939;border-radius:13px;margin:14px auto 8px;overflow:hidden;background:var(--paper);color:var(--ink);box-shadow:0 4px 15px #0002;min-width:0}
.font-pending > :not(.font-overlay){visibility:hidden}
.font-overlay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:24px;text-align:center;font:14px system-ui,sans-serif;color:var(--vp-c-text-1);background:var(--vp-c-bg-soft);z-index:2}
.font-pending::after{display:none}
.texture,.art-frame{position:absolute;inset:0;pointer-events:none}
.texture{z-index:-1}.art-frame{z-index:1}
.extra-options{font-size:13px;color:var(--vp-c-text-2);min-width:0}
.extra-options summary{cursor:pointer;font-weight:650;padding:4px 0}
.extra-options select{color:var(--vp-c-text-1)}
.screen::after{content:"";position:absolute;inset:2%;pointer-events:none;border:0 solid var(--ink);opacity:.35}
.screen.border-thin::after{border-width:1px}.screen.border-rounded::after{border-width:1px;border-radius:2%}.screen.border-double::after{border:3px double var(--ink)}
.screen.vertical{aspect-ratio:758/1024;max-width:380px}.screen.horizontal{aspect-ratio:1024/758;max-width:600px}
.header-hint,.header-error{font-size:12px;line-height:1.5;margin:5px 0;color:var(--vp-c-text-2)}
.header-error{color:var(--vp-c-danger-1)}
.head-sides{display:flex;justify-content:space-between;gap:12px;text-align:left}
.head-sides span{width:calc(50% - 6px);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.head-sides span:last-child{text-align:right}
.head{color:var(--strong);font-size:calc(var(--short-side) * .045);flex:none;min-height:8%}
.credit{flex:none;color:var(--strong);font-size:calc(var(--short-side) * .05);line-height:1.25;overflow-wrap:anywhere}
.note{font-size:13px;line-height:1.45;color:var(--vp-c-text-2)}
.note a{text-decoration:underline;text-underline-offset:2px;color:var(--vp-c-brand-1)}
@media(max-width:760px){.layout-theme{grid-template-columns:1fr 1fr}.workspace{display:flex;flex-direction:column-reverse;gap:16px}.preview{position:static;width:100%}.controls{width:100%}.showcase{padding:12px}.screen.vertical{max-width:300px}.download-row{align-items:stretch;flex-wrap:wrap}}
</style>
