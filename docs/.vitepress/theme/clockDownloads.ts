import { withBase } from 'vitepress'

const root = () => withBase('/clock-downloads/')
export const pluginDownload = (version: string) =>
  `https://github.com/cdmoro/literature-clock-ink/releases/download/v${encodeURIComponent(version)}/literatureclock-koplugin-v${encodeURIComponent(version)}.zip`
async function get(path: string) {
  const response = await fetch(root() + path)
  if (!response.ok) throw new Error('Download unavailable')
  return response
}
export async function downloadInfo() {
  return (await get('index.json')).json() as Promise<{plugin_version: string; locales: Record<string, string>}>
}

const crcTable = Uint32Array.from({ length: 256 }, (_, n) => {
  for (let i = 0; i < 8; i++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1
  return n >>> 0
})
function crc32(bytes: Uint8Array) {
  let crc = 0xffffffff
  for (const byte of bytes) crc = crcTable[(crc ^ byte) & 255] ^ (crc >>> 8)
  return (crc ^ 0xffffffff) >>> 0
}
const encode = (s: string) => new TextEncoder().encode(s)
type Entry = { name: string; bytes: Uint8Array }

// ZIP with standard deflate where available, and uncompressed entries otherwise.
async function zip(entries: Entry[]) {
  const parts: BlobPart[] = [], directory: BlobPart[] = []
  let offset = 0, directorySize = 0
  for (const entry of entries) {
    const name = encode(entry.name), crc = crc32(entry.bytes)
    let bytes = entry.bytes, method = 0
    try {
      const stream = new Blob([bytes as BlobPart]).stream().pipeThrough(new CompressionStream('deflate-raw'))
      const compressed = new Uint8Array(await new Response(stream).arrayBuffer())
      if (compressed.length < bytes.length) { bytes = compressed; method = 8 }
    } catch { /* Older browsers can still download a valid ZIP. */ }
    const local = new Uint8Array(30 + name.length), l = new DataView(local.buffer)
    l.setUint32(0, 0x04034b50, true); l.setUint16(4, 20, true); l.setUint16(6, 0x800, true)
    l.setUint16(8, method, true); l.setUint16(12, 33, true); l.setUint32(14, crc, true)
    l.setUint32(18, bytes.length, true); l.setUint32(22, entry.bytes.length, true)
    l.setUint16(26, name.length, true); local.set(name, 30)
    const central = new Uint8Array(46 + name.length), c = new DataView(central.buffer)
    c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true)
    c.setUint16(8, 0x800, true); c.setUint16(10, method, true); c.setUint16(14, 33, true)
    c.setUint32(16, crc, true); c.setUint32(20, bytes.length, true); c.setUint32(24, entry.bytes.length, true)
    c.setUint16(28, name.length, true); c.setUint32(42, offset, true); central.set(name, 46)
    parts.push(local, bytes as BlobPart); directory.push(central)
    offset += local.length + bytes.length; directorySize += central.length
  }
  const end = new Uint8Array(22), e = new DataView(end.buffer)
  e.setUint32(0, 0x06054b50, true); e.setUint16(8, entries.length, true)
  e.setUint16(10, entries.length, true); e.setUint32(12, directorySize, true); e.setUint32(16, offset, true)
  return new Blob([...parts, ...directory, end], { type: 'application/zip' })
}

async function mask(name: string) {
  const bitmap = await createImageBitmap(await (await get('masks/' + name + '.png')).blob())
  return bitmap
}
async function backgroundImage(design: any): Promise<Uint8Array | null> {
  if (design.background_style === 'plain' && design.border === 'none') return null
  const canvas = document.createElement('canvas')
  canvas.width = design.width; canvas.height = design.height
  const ctx = canvas.getContext('2d')!
  const dark = design.theme === 'dark', colors = design.colors
  const foreground = colors.text || (dark ? '#ffffff' : '#000000')
  const paper = colors.background || (dark ? '#000000' : '#ffffff')
  ctx.fillStyle = paper; ctx.fillRect(0, 0, canvas.width, canvas.height)
  async function tint(name: string, opacity: number, tile: boolean, frame: boolean) {
    const image = await mask(name)
    const layer = document.createElement('canvas'); layer.width = canvas.width; layer.height = canvas.height
    const l = layer.getContext('2d')!
    if (tile) {
      const pattern = l.createPattern(image, 'repeat')!
      l.fillStyle = pattern; l.fillRect(0, 0, layer.width, layer.height)
    } else if (frame) l.drawImage(image, 0, 0, layer.width, layer.height)
    else {
      const scale = Math.max(layer.width / image.width, layer.height / image.height)
      const w = image.width * scale, h = image.height * scale
      l.drawImage(image, (layer.width - w) / 2, (layer.height - h) / 2, w, h)
    }
    image.close()
    l.globalCompositeOperation = 'source-in'; l.fillStyle = foreground; l.fillRect(0, 0, layer.width, layer.height)
    ctx.globalAlpha = opacity; ctx.drawImage(layer, 0, 0); ctx.globalAlpha = 1
  }
  const style = design.background_style
  if (style !== 'plain') await tint(style, style === 'paper' || style === 'botanical' ? .10 : .075, style === 'paper', false)
  if (['ornament', 'deco'].includes(design.border)) await tint(design.border, .50, false, true)
  if (['thin', 'rounded', 'double'].includes(design.border)) {
    const rgb = (s: string) => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16))
    const a = rgb(paper), b = rgb(foreground)
    ctx.strokeStyle = 'rgb(' + a.map((v, i) => Math.round(v * .65 + b[i] * .35)).join(',') + ')'
    ctx.lineWidth = 1
    let inset = Math.max(6, Math.round(Math.min(canvas.width, canvas.height) * .018))
    const stroke = () => {
      const w = canvas.width - 2 * inset - 1, h = canvas.height - 2 * inset - 1
      if (design.border === 'rounded' && ctx.roundRect) {
        ctx.beginPath(); ctx.roundRect(inset, inset, w, h, Math.round(Math.min(canvas.width, canvas.height) * .02)); ctx.stroke()
      } else ctx.strokeRect(inset, inset, w, h)
    }
    stroke()
    if (design.border === 'double') { inset += Math.max(3, Math.round(Math.min(canvas.width, canvas.height) * .005)); stroke() }
  }
  const blob = await new Promise<Blob>((resolve, reject) => canvas.toBlob(b => b ? resolve(b) : reject(new Error('Image unavailable')), 'image/png'))
  return new Uint8Array(await blob.arrayBuffer())
}

export async function downloadClock(options: {
  name: string; locales: string[]; quoteSet: 'one' | 'all'; design: any; info: {plugin_version: string; locales: Record<string, string>}
}) {
  const { name, locales, quoteSet, design, info } = options
  const prefix = 'LiteratureClock/' + name + '/'
  const entries: Entry[] = []
  const add = (path: string, bytes: Uint8Array) => entries.push({ name: path, bytes })
  for (const locale of locales) {
    add(prefix + locale + '.json', new Uint8Array(await (await get('data/' + quoteSet + '/' + locale + '.json')).arrayBuffer()))
  }
  const background = await backgroundImage(design)
  const manifest: any = { version: 1, format: 'text', quote_set: quoteSet, mode: locales.length > 1 ? 'rotate' : 'single',
    locales, names: Object.fromEntries(locales.map(l => [l, info.locales[l]])),
    presentation: { body_align: design.body_align, attribution_align: design.attribution.align }, design }
  if (background) { manifest.background_image = 'background.png'; add(prefix + 'background.png', background) }
  add(prefix + 'manifest.json', encode(JSON.stringify(manifest, null, 2)))
  add('README.txt', encode(
    'Literature Clock / Reloj literario\n\n' +
    'Copy the clock folder inside LiteratureClock/ on Kindle storage. To add a language later, copy its locale JSON beside manifest.json; the plugin detects it when reopened. Download literatureclock.koplugin separately and copy it into koreader/plugins/. Restart KOReader and open Literature Clock.\n' +
    'Copiá la carpeta del reloj dentro de LiteratureClock/ en el Kindle. Para agregar otro idioma más adelante, copiá su JSON junto a manifest.json; el plugin lo detecta al volver a abrirlo. Descargá literatureclock.koplugin por separado y copialo dentro de koreader/plugins/. Reiniciá KOReader y abrí Literature Clock.\n'))
  const blob = await zip(entries), url = URL.createObjectURL(blob)
  const link = document.createElement('a'); link.href = url; link.download = name + '.zip'
  document.body.appendChild(link); link.click(); link.remove()
  setTimeout(() => URL.revokeObjectURL(url), 60000)
}
