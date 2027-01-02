import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { inflateRawSync } from 'node:zlib'
import { build } from 'esbuild'

const bundle = await build({
  entryPoints: ['docs/.vitepress/theme/clockDownloads.ts'], bundle: true, write: false, format: 'esm',
  plugins: [{ name: 'base', setup(b) {
    b.onResolve({ filter: /^vitepress$/ }, () => ({ path: 'vitepress', namespace: 'stub' }))
    b.onLoad({ filter: /.*/, namespace: 'stub' }, () => ({ contents: 'export const withBase = p => p' }))
  } }],
})
const { downloadClock } = await import('data:text/javascript;base64,' + Buffer.from(bundle.outputFiles[0].text).toString('base64'))
globalThis.fetch = async path => {
  try { return new Response(await readFile('docs/public' + path)) }
  catch { return new Response(null, { status: 404 }) }
}
let result
URL.createObjectURL = blob => { result = blob; return 'blob:test' }
globalThis.setTimeout = () => 0
globalThis.document = {
  createElement: () => ({ click() {}, remove() {} }),
  body: { appendChild() {} },
}
function entries(buffer) {
  const files = new Map()
  let pos = 0
  while (buffer.readUInt32LE(pos) === 0x04034b50) {
    const method = buffer.readUInt16LE(pos + 8), length = buffer.readUInt32LE(pos + 18)
    const nameLength = buffer.readUInt16LE(pos + 26), extra = buffer.readUInt16LE(pos + 28)
    const name = buffer.toString('utf8', pos + 30, pos + 30 + nameLength)
    const start = pos + 30 + nameLength + extra, data = buffer.subarray(start, start + length)
    files.set(name, method === 8 ? inflateRawSync(data) : data)
    pos = start + length
  }
  assert.equal(buffer.readUInt32LE(pos), 0x02014b50)
  return files
}
const info = JSON.parse(await readFile('docs/public/clock-downloads/index.json', 'utf8'))
const design = { background_style: 'plain', border: 'none', body_align: 'auto', attribution: { align: 'right' } }
for (const combined of [false, true]) {
  await downloadClock({ name: 'test-clock', locales: ['es-ES', 'en-US'], quoteSet: combined ? 'all' : 'one', design, combined, info })
  const files = entries(Buffer.from(await result.arrayBuffer()))
  const prefix = 'LiteratureClock/clocks/test-clock/'
  const manifest = JSON.parse(files.get(prefix + 'manifest.json'))
  assert.deepEqual(manifest.locales, ['es-ES', 'en-US'])
  assert.equal(manifest.quote_set, combined ? 'all' : 'one')
  const quotes = JSON.parse(files.get(prefix + 'es-ES.json'))
  assert.equal(Object.keys(quotes).length, 1440)
  assert.equal(Array.isArray(quotes['0000']), combined)
  assert.equal(files.has('koreader/plugins/literatureclock.koplugin/main.lua'), combined)
  assert.ok(files.has('README.txt'))
}
