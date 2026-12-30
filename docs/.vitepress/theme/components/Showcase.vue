<script setup lang="ts">
import { computed, ref, watch, onMounted, onBeforeUnmount } from 'vue'
import { withBase } from 'vitepress'
import entries from '../../i18n.json'
import samples from '../samples.json'
import deviceProfiles from '../../../../device-profiles.json'
import fontPresets from '../../../../google-font-presets.json'
import Segmented from './Segmented.vue'
import FitPassage from './FitPassage.vue'
import { googleCss, cssCoverage, type SavedFont } from '../customFonts'
import { designLabel, artLabel } from '../designLabels'
import localeCharacters from '../locale-characters.json'

const props = withDefaults(defineProps<{ lang?: string }>(), { lang: 'es-ES' })
type Entry = { native: string; route: string; lang: string; dir: string; ui: Record<string,string> }
type Sample = { quote: string; highlight: string; title: string; author: string; locale: string; time: string }
const languages = entries as Record<string,Entry>
const u = computed(() => languages[props.lang]?.ui || languages['es-ES'].ui)
const t = (key: string) => u.value[key] || key
const locales = Object.keys(languages)
const data = samples as Record<string,Record<string,Sample>>
const devices = deviceProfiles as Record<string, {name: string; width: number; height: number}>
const device = ref('paperwhite-1'), customWidth = ref(758), customHeight = ref(1024)
const layout = ref('vertical'), font = ref('serif'), theme = ref('light')
watch(device, (next, previous) => {
  if (next === 'custom' && devices[previous]) {
    const { width, height } = devices[previous]
    customWidth.value = layout.value === 'vertical' ? width : height
    customHeight.value = layout.value === 'vertical' ? height : width
  }
})
watch(layout, () => {
  if (device.value === 'custom') [customWidth.value, customHeight.value] = [customHeight.value, customWidth.value]
})
const dimensions = computed(() => {
  if (device.value === 'custom') return [customWidth.value, customHeight.value]
  const {width, height} = devices[device.value]
  return layout.value === 'vertical' ? [width, height] : [height, width]
})
const sizeValid = computed(() => {
  const [w, h] = dimensions.value
  return [w, h].every(n => Number.isInteger(n) && n >= 200 && n <= 4096) &&
    (layout.value === 'vertical' ? w < h : w > h)
})
const centered = ref(false), bold = ref(false)
const bodyAlign = computed(() => centered.value ? 'center' : 'auto')
const header = ref('time'), headerText = ref('')
const headerAlign = ref('center'), attribution = ref('title_author'), creditAlign = ref('right')
const mode = ref('single'), locale = ref(props.lang), selected = ref([props.lang])
const inspect = ref(props.lang), custom = ref(false)
type Palette = [string,string,string]
const palettes: Palette[] = [
  ['#17365d','#c03d21','#f7e8c5'], ['#253b31','#a33b20','#e4ecdb'],
  ['#e8d9b5','#ffffff','#17212d'], ['#424242','#000000','#ffffff'],
  ['#ead9e8','#ffcc80','#241b35'], ['#70425c','#a31550','#fce8f2']
]
const colors = ref<Palette>([...palettes[0]])
function applyPalette(p: Palette) { colors.value = [...p]; custom.value = true }
function label(l: string) {
  try { return new Intl.DisplayNames([props.lang], { type: 'language' }).of(l) + ' · ' + l }
  catch { return languages[l]?.native || l }
}
const paletteStyle = computed(() => {
  const [ink,strong,paper] = custom.value ? colors.value : theme.value === 'dark'
    ? ['#a3a3a3','#ffffff','#000000'] : ['#707070','#000000','#ffffff']
  return { '--ink': ink, '--strong': strong, '--paper': paper, '--decoration': custom.value ? ink : theme.value === 'dark' ? '#ffffff' : '#000000' }
})
watch(selected, list => { if (!list.includes(inspect.value)) inspect.value = list[0] || props.lang }, { deep: true })
watch(mode, value => {
  if (value === 'rotate') {
    if (!selected.value.includes(locale.value)) selected.value = [locale.value, ...selected.value]
    inspect.value = locale.value
  }
})
const active = computed(() => mode.value === 'single' ? locale.value : selected.value.includes(inspect.value) ? inspect.value : selected.value[0] || locale.value)
const sample = computed(() => data['12:00'][active.value])
const direction = computed<'rtl'|'ltr'>(() => languages[active.value].dir as 'rtl'|'ltr')
const parts = computed(() => {
  const s = sample.value
  const i = s.highlight ? s.quote.toLocaleLowerCase().indexOf(s.highlight.toLocaleLowerCase()) : -1
  return i < 0 ? [s.quote,'',''] : [s.quote.slice(0,i),s.quote.slice(i,i+s.highlight.length),s.quote.slice(i+s.highlight.length)]
})
function expandHeader(value: string) {
  return value.replace(/\{\{time\}\}|\{\{locale\}\}|\{\{language\}\}/g, token => (({
    '{{time}}': '12:00', '{{locale}}': active.value, '{{language}}': languages[active.value].native
  } as Record<string, string>)[token] || token))
}
const headerSides = computed(() => header.value === 'text' && headerText.value.split('||').length === 2
  ? headerText.value.split('||').map(s => expandHeader(s.trim())) : null)
const headerValid = computed(() => header.value !== 'text' || headerText.value.split('||').length <= 2)
const head = computed(() => {
  switch (header.value) {
    case 'time': return '12:00'
    case 'locale': return active.value
    case 'language': return languages[active.value].native
    case 'time_locale': return '12:00 · ' + active.value
    case 'time_language': return '12:00 · ' + languages[active.value].native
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
const googleName = ref('')
const fontNotice = ref('')
const fontLoading = ref(false)
const fontFailed = ref(false)
const fontAttempt = ref(0)
const fontStatusText = (es: string, en: string) => props.lang === 'es-ES' ? es : en
const cssCache = new Map<string, Promise<string>>()
function cachedGoogleCss(name: string) {
  let request = cssCache.get(name)
  if (!request) {
    request = fetch(googleCss(name)).then(r => {
      if (!r.ok) throw Error('Google Fonts')
      return r.text()
    }).catch(error => { cssCache.delete(name); throw error })
    cssCache.set(name, request)
  }
  return request
}
const coverage = ref<((char: string) => boolean) | null>(null)
const ready = ref(false)
const customFamily = ref('')
const chosenFont = computed(() => library.value.find(f => f.key === font.value))
const family = computed(() => chosenFont.value ? customFamily.value || 'serif' : ({
  serif:'Georgia, "Noto Serif", "Noto Serif CJK SC", serif',
  sans:'system-ui, "Noto Sans CJK SC", sans-serif',
  monospace:'ui-monospace, "Noto Sans Mono", monospace'
}[font.value] || 'serif'))
let fontStyle: HTMLStyleElement | undefined
let loadedFace: FontFace | undefined
let loadVersion = 0
onMounted(() => {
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
  return { device: device.value, customWidth: customWidth.value, customHeight: customHeight.value,
    layout: layout.value, font: font.value, theme: theme.value, centered: centered.value, bold: bold.value,
    header: header.value, headerText: headerText.value, headerAlign: headerAlign.value,
    attribution: attribution.value, creditAlign: creditAlign.value, mode: mode.value, locale: locale.value,
    selected: selected.value, inspect: inspect.value, custom: custom.value, colors: colors.value,
    background: background.value, border: border.value }
}
function restoreOptions(o: Record<string, any>) {
  if (typeof o.device === 'string' && (o.device === 'custom' || devices[o.device])) device.value = o.device
  if (Number.isInteger(o.customWidth)) customWidth.value = o.customWidth
  if (Number.isInteger(o.customHeight)) customHeight.value = o.customHeight
  if (['vertical','horizontal'].includes(o.layout)) layout.value = o.layout
  if (typeof o.font === 'string' && (['serif','sans','monospace'].includes(o.font) || library.value.some(f => f.key === o.font))) font.value = o.font
  if (['light','dark'].includes(o.theme)) theme.value = o.theme
  if (typeof o.centered === 'boolean') centered.value = o.centered
  if (typeof o.bold === 'boolean') bold.value = o.bold
  if (['time','language','locale','time_language','time_locale','text','none'].includes(o.header)) header.value = o.header
  if (typeof o.headerText === 'string') headerText.value = o.headerText
  if (['left','center','right'].includes(o.headerAlign)) headerAlign.value = o.headerAlign
  if (['title_author','author_title','inline','none'].includes(o.attribution)) attribution.value = o.attribution
  if (['left','center','right'].includes(o.creditAlign)) creditAlign.value = o.creditAlign
  if (['single','rotate'].includes(o.mode)) mode.value = o.mode
  if (locales.includes(o.locale)) locale.value = o.locale
  if (Array.isArray(o.selected)) selected.value = o.selected.filter((l: unknown): l is string => typeof l === 'string' && locales.includes(l))
  if (locales.includes(o.inspect)) inspect.value = o.inspect
  if (typeof o.custom === 'boolean') custom.value = o.custom
  if (Array.isArray(o.colors) && o.colors.length === 3 && o.colors.every((c: unknown) => typeof c === 'string' && /^#[\da-f]{6}$/i.test(c))) colors.value = [...o.colors] as Palette
  if (['plain','paper','lines','dots','botanical','waves','landscape'].includes(o.background)) background.value = o.background
  if (['none','thin','double','ornament','deco'].includes(o.border)) border.value = o.border
}
watch([library, device, customWidth, customHeight, layout, font, theme, centered, bold, header, headerText,
  headerAlign, attribution, creditAlign, mode, locale, selected, inspect, custom, colors, background, border], () => {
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
  const list = mode.value === 'single' ? [locale.value] : selected.value
  const chars = localeCharacters as Record<string, {quote: string; title: string; author: string}>
  return list.filter(l => {
    const fields = chars[l]
    if (!fields) return false
    const text = fields.quote + (attribution.value === 'none' ? '' : fields.title + fields.author) +
      (header.value === 'text' ? headerText.value : '') +
      (['language', 'time_language'].includes(header.value) ? languages[l].native : '')
    return [...text].some(c => !/[\s\p{C}]/u.test(c) && !coverage.value!(c))
  })
})
function addGoogle() {
  const name = googleName.value.trim()
  if (!/^[A-Za-z0-9][A-Za-z0-9 -]{0,79}$/.test(name)) return
  const key = 'google:' + name
  if (!library.value.some(f => f.key === key)) library.value.push({key, source:'google', name})
  font.value = key; googleName.value = ''
}
const background = ref('plain'), border = ref('none')
const photo = ref<File | null>(null), photoUrl = ref('')
function removePhoto() {
  if (photoUrl.value) URL.revokeObjectURL(photoUrl.value)
  photoUrl.value = ''; photo.value = null
}
function addPhoto(event: Event) {
  const input = event.target as HTMLInputElement, file = input.files?.[0]
  if (file) { removePhoto(); photo.value = file; photoUrl.value = URL.createObjectURL(file) }
  input.value = ''
}
const textureStyle = computed(() => {
  if (photoUrl.value) return {backgroundImage: 'url("' + photoUrl.value + '")', backgroundSize:'cover', backgroundPosition:'center', filter:'grayscale(1)', opacity: .055}
  const url = textureUrl(background.value)
  if (background.value === 'paper' && url) {
    return {backgroundColor:'var(--decoration)', maskImage:'url("' + url + '")',
      maskSize:(512 / dimensions.value[0] * 100) + '% auto', maskRepeat:'repeat', maskPosition:'left top', opacity:.12}
  }
  return url ? {backgroundColor:'var(--decoration)', maskImage:'url("' + url + '")',
    maskSize:'cover', maskPosition:'center', opacity:.055} : {display:'none'}
})
const frameStyle = computed(() => {
  const url = ['ornament','deco'].includes(border.value) ? textureUrl(border.value) : ''
  return url ? {backgroundColor:'var(--decoration)', maskImage:'url("' + url + '")',
    maskSize:'100% 100%', opacity:.35} : {display:'none'}
})

onBeforeUnmount(() => {
  ++loadVersion; fontStyle?.remove()
  if (loadedFace) document.fonts.delete(loadedFace)
  removePhoto()
})

const opts = (pairs: [string,string,string?][]) => pairs.map(([value,key,icon]) => ({value,label:t(key),icon}))
const orientations = computed(() => opts([['vertical','portrait','vertical'],['horizontal','landscape','horizontal']]))
const alignments = computed(() => opts([['left','left','left'],['center','center','center'],['right','right','right']]))
const themes = computed(() => opts([['light','light','light'],['dark','dark','dark']]))
function quoteShell(s: string) { return "'" + s.replace(/'/g, "'\\''") + "'" }
const command = computed(() => {
  const lines = ['python3 clock.py', '--layout ' + layout.value, ...(!chosenFont.value ? ['--font ' + font.value] : []),
    '--body-align ' + bodyAlign.value, '--font-weight ' + (bold.value ? 'bold' : 'regular'),
    '--display ' + (custom.value ? 'color' : 'mono'), '--header ' + header.value,
    '--header-align ' + headerAlign.value, '--attribution ' + attribution.value,
    '--attribution-align ' + creditAlign.value]
  if (chosenFont.value) {
    lines.push('--google-font ' + quoteShell(chosenFont.value.name))
  }
  lines.push('--background-style ' + background.value, '--border ' + border.value)
  if (photo.value) lines.push('--background-photo ' + quoteShell(photo.value.name))
  if (device.value === 'custom') lines.splice(2, 0, '--width ' + customWidth.value, '--height ' + customHeight.value)
  else lines.splice(2, 0, '--device ' + device.value)
  if (!custom.value) lines.splice(3, 0, '--theme ' + theme.value)
  if (custom.value) lines.push('--text-color ' + quoteShell(colors.value[0]),
    '--highlight-color ' + quoteShell(colors.value[1]), '--background-color ' + quoteShell(colors.value[2]))
  if (header.value === 'text') lines.push('--header-text=' + quoteShell(headerText.value))
  const list = mode.value === 'single' ? [locale.value] : selected.value
  lines.push('generate', '--locales ' + (list.length === locales.length ? 'all' : list.join(' ')), '--mode ' + mode.value)
  return lines.join(' ' + String.fromCharCode(92) + '\n  ')
})
const commandShort = computed(() => command.value.split('\n').slice(0, 2).join(' ').trim() + ' …')
const valid = computed(() => sizeValid.value && headerValid.value && (mode.value === 'single' || selected.value.length > 0))
const copied = ref(false)
function reset() {
  layout.value = 'vertical'
  device.value = 'paperwhite-1'
  customWidth.value = 758
  customHeight.value = 1024
  font.value = 'serif'
  background.value = 'plain'; border.value = 'none'; removePhoto()
  centered.value = false
  bold.value = false
  theme.value = 'light'
  header.value = 'time'
  headerText.value = ''
  headerAlign.value = 'center'
  attribution.value = 'title_author'
  creditAlign.value = 'right'
  mode.value = 'single'
  locale.value = props.lang
  selected.value = [props.lang]
  inspect.value = props.lang
  custom.value = false
  colors.value = [...palettes[0]]
  copied.value = false
}
async function copy() {
  try { await navigator.clipboard.writeText(command.value) }
  catch {
    const el = document.createElement('textarea')
    el.value = command.value; document.body.appendChild(el); el.select()
    const ok = document.execCommand('copy'); el.remove()
    if (!ok) return
  }
  copied.value = true
  setTimeout(() => { copied.value = false }, 1800)
}
const previewLink = computed(() => {
  const route = languages[props.lang].route
  return withBase((route ? '/' + route : '') + '/guide/generate#python-preview')
})
</script>

<template>
  <div class="showcase" :dir="languages[lang]?.dir || 'ltr'">
    <div class="command-box">
      <div class="command-head">
        <p>{{ t('purpose') }}</p>
        <div class="command-actions">
          <button type="button" @click="reset">{{ t('reset') }}</button>
          <button type="button" class="copy-button" :disabled="!valid" @click="copy">{{ t(copied ? 'copied' : 'copy') }}</button>
        </div>
      </div>
      <details class="command-details">
        <summary :aria-label="t('command')"><code dir="ltr">{{ commandShort }}</code></summary>
        <pre dir="ltr" :aria-label="t('command')"><code>{{ command }}</code></pre>
      </details>
    </div>
    <div class="workspace">
      <div class="controls">
        <div class="device-orientation">
        <fieldset><legend>{{ t('device') }}</legend>
          <label class="select-wrap"><select v-model="device" :aria-label="t('device')">
            <option v-for="(profile, id) in devices" :key="id" :value="id">{{ profile.name }} · {{ profile.width }} × {{ profile.height }}</option>
            <option value="custom">{{ t('customSize') }}</option>
          </select></label>
          <div v-if="device === 'custom'" class="size-inputs">
            <label>{{ t('width') }} <input type="number" v-model.number="customWidth" min="200" max="4096" /></label>
            <label>{{ t('height') }} <input type="number" v-model.number="customHeight" min="200" max="4096" /></label>
          </div>
          <p v-if="!sizeValid" class="header-error" role="alert">{{ t('sizeError') }}</p>
        </fieldset>
          <fieldset><legend>{{ t('orientation') }}</legend>
            <Segmented v-model="layout" :label="t('orientation')" :options="orientations" icon-only />
          </fieldset>
        </div>
        <div class="layout-theme">
          <fieldset :disabled="custom"><legend>{{ t('theme') }}</legend>
            <Segmented v-model="theme" :label="t('theme')" :options="themes" />
          </fieldset>
        <fieldset><legend>{{ t('font') }}</legend>
          <div class="font-controls">
            <label class="select-wrap font-select"><select v-model="font" :aria-label="t('font')">
              <option v-for="[v,k] in [['serif','serif'],['sans','sans'],['monospace','mono']]" :key="v" :value="v">{{ t(k) }}</option>
              <option v-for="f in library" :key="f.key" :value="f.key">{{ f.name }}</option>
            </select></label>
            <button type="button" class="bold-toggle" :class="{ active: centered }" :aria-pressed="centered"
              :aria-label="t('centerText')" :title="t('centerText')" @click="centered = !centered">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18M6 10h12M3 15h18M6 20h12" /></svg>
            </button>
            <button type="button" class="bold-toggle" :class="{ active: bold }" :aria-pressed="bold"
              :aria-label="t('bold')" :title="t('bold')" @click="bold = !bold"><strong>B</strong></button>
          </div>
          <div class="font-add"><input v-model="googleName" :placeholder="dl(0)" :aria-label="dl(0)" @keydown.enter.prevent="addGoogle">
            <button type="button" @click="addGoogle">{{ dl(0) }}</button></div>
          <p v-if="affected.length" class="font-warning" role="status">{{ dl(13) }} {{ affected.join(', ') }}. {{ dl(14) }}</p>
          <p v-if="fontNotice && !fontFailed" class="font-warning" role="status">{{ fontNotice }}</p>
          <p v-if="chosenFont" class="note">{{ dl(14) }} {{ dl(15) }}</p>
        </fieldset>
        </div>
        <fieldset><legend>{{ t('header') }}</legend>
          <div class="select-alignment">
          <label class="select-wrap"><select v-model="header" :aria-label="t('header')">
            <option v-for="[v,k] in [['time','time'],['language','language'],['locale','code'],['time_language','timeLanguage'],['time_locale','timeCode'],['text','text'],['none','none']]" :key="v" :value="v">{{ t(k) }}</option>
          </select></label>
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
            <option v-for="[v,k] in [['title_author','titleAuthor'],['author_title','authorTitle'],['inline','inline'],['none','none']]" :key="v" :value="v">{{ t(k) }}</option>
          </select></label>
          <Segmented v-if="attribution !== 'none'" v-model="creditAlign" :label="t('creditAlign')" :options="alignments" icon-only />
          </div>
        </fieldset>
        <fieldset><legend>{{ t('mode') }}</legend>
          <Segmented v-model="mode" :label="t('mode')" :options="opts([['single','single'],['rotate','rotate']])" />
          <label v-if="mode === 'single'" class="select-wrap"><select v-model="locale" :aria-label="t('select')">
            <option v-for="l in locales" :key="l" :value="l">{{ label(l) }}</option>
          </select></label>
          <template v-else>
            <div class="actions"><button @click="selected = [...locales]">{{ t('all') }}</button><button @click="selected = []">{{ t('clear') }}</button></div>
            <div class="languages"><label v-for="l in locales" :key="l"><input type="checkbox" v-model="selected" :value="l"> {{ label(l) }}</label></div>
          </template>
        </fieldset>
        <fieldset><legend>{{ dl(2) }}</legend>
          <label class="select-wrap"><select v-model="background" :aria-label="dl(2)" :disabled="!!photo">
            <option v-for="[v,i] in [['plain',3],['paper',4],['lines',5],['dots',6]]" :key="v" :value="v">{{ dl(i) }}</option>
            <option v-for="[v,i] in [['botanical',0],['waves',1],['landscape',2]]" :key="v" :value="v">{{ al(i) }}</option>
          </select></label>
          <details class="extra-options">
            <summary>{{ dl(7) }} <span v-if="photo">· {{ photo.name }}</span></summary>
            <label class="file-label"><input type="file" accept="image/png,image/jpeg,image/webp" @change="addPhoto"></label>
            <button v-if="photo" type="button" @click="removePhoto">{{ dl(8) }}</button>
          </details>
        </fieldset>
        <details class="extra-options">
          <summary>{{ dl(9) }}</summary>
          <label class="select-wrap"><select v-model="border" :aria-label="dl(9)">
            <option v-for="[v,i] in [['none',10],['thin',11],['double',12]]" :key="v" :value="v">{{ dl(i) }}</option>
            <option v-for="[v,i] in [['ornament',3],['deco',4]]" :key="v" :value="v">{{ al(i) }}</option>
          </select></label>
        </details>
        <fieldset><legend>{{ t('palette') }}</legend>
          <label><input type="checkbox" v-model="custom"> {{ t('custom') }}</label>
          <template v-if="custom">
            <p class="note">{{ t('colorNote') }}</p>
            <p>{{ t('presets') }}</p>
            <div class="swatches">
              <button v-for="(p,i) in palettes" :key="i" class="swatch" :aria-label="t('presets') + ' ' + (i+1)" @click="applyPalette(p)">
                <span v-for="c in p" :key="c" :style="{ background:c }"></span>
              </button>
            </div>
            <div class="colors">
              <label>{{ t('textColor') }} <input type="color" v-model="colors[0]"></label>
              <label>{{ t('highlightColor') }} <input type="color" v-model="colors[1]"></label>
              <label>{{ t('backgroundColor') }} <input type="color" v-model="colors[2]"></label>
            </div>
          </template>
        </fieldset>
      </div>
      <aside class="preview">
        <template v-if="mode === 'rotate' && selected.length">
        <fieldset>
          <label class="select-wrap">
            <select v-model="inspect" :aria-label="t('select')"><option v-for="l in selected" :key="l" :value="l">{{ label(l) }}</option></select>
          </label>
        </fieldset>
        </template>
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
            <template v-if="attribution === 'inline'">{{ sample.title }}, {{ sample.author }}</template>
            <template v-else><div>{{ attribution === 'author_title' ? sample.author : sample.title }}</div><div>{{ attribution === 'author_title' ? sample.title : sample.author }}</div></template>
          </div>
        </div>
        <p class="note">{{ t('note') }} <a :href="previewLink">{{ t('preview') }}</a></p>

      </aside>
    </div>
  </div>
</template>
<style scoped>
.showcase{max-width:1120px;margin:auto;padding:20px 24px 48px;color:var(--vp-c-text-1)}
.command-box{border:1px solid var(--vp-c-divider);border-radius:12px;padding:14px 16px;margin-bottom:22px;background:var(--vp-c-bg-soft)}
.command-head{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.command-head p{flex:1;min-width:180px;margin:0;font-weight:600}
button{cursor:pointer;border:1px solid var(--vp-c-divider);border-radius:8px;padding:6px 12px;color:var(--vp-c-text-1);background:var(--vp-c-bg)}
.command-actions{display:flex;gap:8px;flex-wrap:wrap}.command-head .copy-button{background:var(--vp-c-brand-1);color:var(--vp-c-white);border-color:transparent}
button:disabled{opacity:.5;cursor:not-allowed}
.command-details{margin-top:10px;min-width:0}
.command-details summary{cursor:pointer;display:list-item;list-style-position:inside;font-size:13px;padding:8px 10px;border-radius:8px;background:var(--vp-c-bg);color:var(--vp-c-text-2)}
.command-details summary code{direction:ltr;unicode-bidi:isolate;white-space:nowrap}
.command-details summary:focus-visible{outline:2px solid var(--vp-c-brand-1)}
.command-details pre{margin:8px 0 0}
pre{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.5;padding:12px;background:var(--vp-c-bg);border-radius:8px;font-size:13px;text-align:left}
.workspace{display:grid;grid-template-columns:minmax(0,1fr) minmax(250px,.9fr);gap:28px;align-items:start}
.device-orientation,.layout-theme{display:grid;gap:8px;min-width:0;align-items:start}.device-orientation{grid-template-columns:minmax(0,1fr) auto}.layout-theme{grid-template-columns:minmax(90px,1fr) minmax(0,2fr)}.device-orientation .select-wrap{margin:4px 0 0}.device-orientation :deep(.segments button){min-width:36px}fieldset:disabled{opacity:.5}.controls{display:grid;gap:12px;min-width:0}fieldset{min-width:0;border:0;padding:0;margin:0}
legend{font-size:13px;font-weight:650;padding:0;margin-bottom:4px;color:var(--vp-c-text-2)}
.font-select{flex:1;min-width:100px}
.font-add{display:flex;gap:6px;align-items:center;flex-wrap:wrap}.font-add input{flex:1;min-width:100px}
.file-label{display:block;font-size:13px;margin:6px 0}.file-label input{height:auto!important;padding:5px!important;font-size:12px!important;appearance:auto!important}
.font-warning{font-size:13px;color:var(--vp-c-warning-1);line-height:1.5}
.font-controls{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.layout-theme fieldset :deep(.segments){margin:0}
.font-controls :deep(.segments){margin-top:0;flex:1 1 auto}
.layout-theme .select-wrap,.layout-theme select{width:100%}
.bold-toggle{height:38px;padding:0 10px;border-radius:8px}
.bold-toggle svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round}
.bold-toggle.active{background:var(--vp-c-brand-soft);color:var(--vp-c-brand-1)}
.size-inputs{display:flex;gap:8px}.size-inputs label{flex:1;min-width:0;font-size:13px}
.select-alignment{display:flex;align-items:center;gap:8px;min-width:0}
.select-alignment .select-wrap{flex:1;min-width:0}
.select-alignment .select-wrap{margin:4px 0 0}
.select-alignment :deep(.segments){margin:4px 0 0}
.layout-theme .select-wrap{margin:4px 0 0}
.select-alignment :deep(.segments){flex-wrap:nowrap}
.select-alignment :deep(.segments button){padding:8px;min-width:30px}
.select-wrap{position:relative;display:block;margin:5px 0;min-width:0}
.select-wrap::after{content:"";position:absolute;inset-inline-end:13px;top:50%;width:8px;height:8px;border-inline-end:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-65%) rotate(45deg);pointer-events:none;color:var(--vp-c-text-2)}
select,input:not([type=checkbox]):not([type=color]){appearance:none;width:100%;height:38px;border:1px solid var(--vp-c-divider);border-radius:8px;padding:0 32px 0 10px;background:var(--vp-c-bg);color:var(--vp-c-text-1);font:inherit}
fieldset :deep(.segments){margin-top:4px}.languages{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:4px;font-size:13px;margin-top:8px}
.actions,.swatches,.colors{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.swatch{display:flex;padding:3px;gap:2px}.swatch span{width:17px;height:22px;border-radius:3px;border:1px solid #8885}
.colors label{font-size:13px}.colors input{display:block;width:45px;height:30px}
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
.screen.border-thin::after{border-width:1px}.screen.border-double::after{border:3px double var(--ink)}
.screen.vertical{aspect-ratio:758/1024;max-width:380px}.screen.horizontal{aspect-ratio:1024/758;max-width:600px}
.header-hint,.header-error{font-size:12px;line-height:1.5;margin:5px 0;color:var(--vp-c-text-2)}
.header-error{color:var(--vp-c-danger-1)}
.head-sides{display:flex;justify-content:space-between;gap:12px;text-align:left}
.head-sides span{width:calc(50% - 6px);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.head-sides span:last-child{text-align:right}
.head{color:var(--strong);font-size:calc(var(--short-side) * .045);flex:none;min-height:8%}
.credit{flex:none;color:var(--strong);font-size:calc(var(--short-side) * .05);line-height:1.25;overflow-wrap:anywhere}
.note{font-size:13px;line-height:1.45;color:var(--vp-c-text-2)}
@media(max-width:760px){.layout-theme{grid-template-columns:1fr 1fr}.workspace{display:flex;flex-direction:column-reverse;gap:16px}.preview{position:static;width:100%}.controls{width:100%}.showcase{padding:12px}.screen.vertical{max-width:300px}}
</style>
