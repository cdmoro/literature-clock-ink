export type SavedFont = { key: string; source: 'google' | 'local'; name: string }

export function googleCss(name: string, includeBold = false) {
  const family = encodeURIComponent(name).replace(/%20/g, '+')
  return 'https://fonts.googleapis.com/css2?family=' + family + (includeBold ? ':wght@400;700' : '') + '&display=swap'
}

export function fontFile(key: string, file?: File): Promise<ArrayBuffer | undefined> {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open('literary-clock-fonts', 1)
    request.onupgradeneeded = () => request.result.createObjectStore('fonts')
    request.onerror = () => reject(request.error)
    request.onsuccess = () => {
      const db = request.result
      const tx = db.transaction('fonts', file ? 'readwrite' : 'readonly')
      const store = tx.objectStore('fonts')
      const op = file ? store.put(file, key) : store.get(key)
      let result: ArrayBuffer | undefined
      op.onsuccess = async () => {
        try {
          if (!file) {
            if (op.result) result = await (op.result as Blob).arrayBuffer()
            db.close(); resolve(result)
          }
        } catch (error) { reject(error) }
      }
      tx.oncomplete = () => { if (file) { db.close(); resolve(undefined) } }
      tx.onerror = () => { db.close(); reject(tx.error) }
    }
  })
}

export function supportsCharacters(bytes: ArrayBuffer): (char: string) => boolean {
  const v = new DataView(bytes)
  const u16 = (p: number) => v.getUint16(p)
  const u32 = (p: number) => v.getUint32(p)
  let cmap = 0
  for (let i = 0; i < u16(4); i++) {
    const p = 12 + 16*i
    if (u32(p) === 0x636d6170) cmap = u32(p+8)
  }
  if (!cmap) throw Error('Missing cmap')
  const chars = new Set<number>()
  for (let i = 0; i < u16(cmap+2); i++) {
    const r = cmap+4+8*i, platform = u16(r), encoding = u16(r+2)
    if (platform !== 0 && !(platform === 3 && [1,10].includes(encoding))) continue
    const s = cmap+u32(r+4), format = u16(s)
    if (format === 12) {
      for (let j = 0; j < u32(s+12); j++) {
        const p = s+16+12*j, first = u32(p), last = u32(p+4), glyph = u32(p+8)
        if (last > 0x10ffff) throw Error('Invalid cmap')
        for (let c = first + (glyph === 0 ? 1 : 0); c <= last; c++) chars.add(c)
      }
    } else if (format === 4) {
      const n = u16(s+6)/2, ends = s+14, starts = ends+2*n+2, deltas = starts+2*n, offsets = deltas+2*n
      for (let j = 0; j < n; j++) {
        const start = u16(starts+2*j), end = u16(ends+2*j), delta = u16(deltas+2*j), offset = u16(offsets+2*j)
        for (let c = start; c <= Math.min(end, 0xfffe); c++) {
          let glyph = offset ? u16(offsets+2*j+offset+2*(c-start)) : (c+delta)&0xffff
          if (offset && glyph) glyph = (glyph+delta)&0xffff
          if (glyph) chars.add(c)
        }
      }
    }
  }
  return c => chars.has(c.codePointAt(0)!)
}

export function cssCoverage(css: string): ((char: string) => boolean) | undefined {
  const ranges: [number,number][] = []
  for (const block of css.match(/@font-face\s*\{[^}]+\}/g) || []) {
    const match = block.match(/unicode-range\s*:\s*([^;]+);/i)
    if (!match) return undefined
    for (const part of match[1].split(',')) {
      const r = part.trim().match(/^U\+([\da-f?]+)(?:-([\da-f]+))?$/i)
      if (r) ranges.push([parseInt(r[1].replace(/\?/g,'0'),16), parseInt(r[2] || r[1].replace(/\?/g,'f'),16)])
    }
  }
  return ranges.length ? c => ranges.some(([a,b]) => c.codePointAt(0)! >= a && c.codePointAt(0)! <= b) : undefined
}
