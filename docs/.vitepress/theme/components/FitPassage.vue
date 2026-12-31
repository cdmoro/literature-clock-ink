<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount, watch, nextTick } from 'vue'
const props = defineProps<{ parts: string[]; direction: 'rtl' | 'ltr'; family: string; alignment: string; bold: boolean }>()
const area = ref<HTMLElement>()
const passage = ref<HTMLElement>()
let observer: ResizeObserver | undefined
let frame = 0
function fit() {
  const a = area.value, p = passage.value
  if (!a || !p || !a.clientHeight || !a.clientWidth) return
  let low = 5, high = 100, best = 5
  while (low <= high) {
    const mid = Math.floor((low + high) / 2)
    p.style.fontSize = mid + 'px'
    if (p.scrollHeight <= a.clientHeight && p.scrollWidth <= a.clientWidth) { best = mid; low = mid + 1 }
    else high = mid - 1
  }
  p.style.fontSize = best + 'px'
}
function schedule() { cancelAnimationFrame(frame); frame = requestAnimationFrame(fit) }
onMounted(() => {
  observer = new ResizeObserver(schedule)
  if (area.value) observer.observe(area.value)
  document.fonts?.ready.then(schedule)
  document.fonts?.addEventListener('loadingdone', schedule)
  window.addEventListener('resize', schedule)
  schedule()
})
onBeforeUnmount(() => {
  observer?.disconnect(); cancelAnimationFrame(frame)
  document.fonts?.removeEventListener('loadingdone', schedule)
  window.removeEventListener('resize', schedule)
})
watch(() => [props.parts, props.direction, props.family, props.alignment, props.bold], () => nextTick(schedule), { deep: true })
</script>
<template>
  <div ref="area" class="passage-area">
    <div ref="passage" class="passage" :dir="direction" :style="{ fontFamily: family, textAlign: alignment as any, fontWeight: bold ? 700 : 400, fontSynthesis: 'weight' }">
      <span>{{ parts[0] }}</span><span class="highlight">{{ parts[1] }}</span><span>{{ parts[2] }}</span>
    </div>
  </div>
</template>
<style scoped>
.passage-area{flex:1;min-height:0;min-width:0;overflow:hidden;display:flex;align-items:flex-start}
.passage{width:100%;line-height:1.2;font-weight:400;overflow-wrap:anywhere;text-align:start;font-size:16px}
.highlight{color:var(--strong)}
</style>
