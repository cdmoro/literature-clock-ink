<script setup lang="ts">
defineProps<{ modelValue: string; label: string; iconOnly?: boolean; options: { value: string; label: string; icon?: string }[] }>()
defineEmits<{ 'update:modelValue': [value: string] }>()
const paths: Record<string, string> = {
  vertical: 'M7 3h10a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Z',
  horizontal: 'M5 5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2Z',
  left: 'M3 5h18M3 10h12M3 15h18M3 20h12',
  center: 'M3 5h18M6 10h12M3 15h18M6 20h12',
  right: 'M3 5h18M9 10h12M3 15h18M9 20h12',
  light: 'M12 3v2m0 14v2M3 12h2m14 0h2M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0',
  dark: 'M20 15A8 8 0 0 1 9 4a8.5 8.5 0 1 0 11 11Z',
  mono: 'M12 3a9 9 0 1 0 0 18V3Zm0 0a9 9 0 0 1 0 18',
  color: 'M12 3a9 9 0 1 0 0 18 2 2 0 0 0 1-4c-1-1 0-3 2-3h2c3 0 4-2 4-4 0-4-4-7-9-7ZM7 10h.1M10 6h.1M15 7h.1M17 10h.1'
}
</script>
<template>
  <div class="segments" role="group" :aria-label="label">
    <button v-for="o in options" :key="o.value" type="button" :aria-pressed="modelValue === o.value" :aria-label="iconOnly ? o.label : undefined" :title="iconOnly ? o.label : undefined"
      :class="[{ active: modelValue === o.value }, 'option-' + o.value]" @click="$emit('update:modelValue', o.value)">
      <svg v-if="o.icon && paths[o.icon]" viewBox="0 0 24 24" aria-hidden="true"><path :d="paths[o.icon]" /></svg>
      <span v-if="!iconOnly">{{ o.label }}</span>
    </button>
  </div>
</template>
<style scoped>
.segments{display:flex;flex-wrap:wrap;border:1px solid var(--vp-c-divider);border-radius:9px;overflow:hidden}
button{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;min-height:36px;padding:0 8px;font-size:13px;white-space:nowrap;background:var(--vp-c-bg);color:var(--vp-c-text-2);border:0;border-inline-end:1px solid var(--vp-c-divider);cursor:pointer}
button.option-serif{font-family:Georgia, 'Noto Serif', serif}button.option-sans{font-family:system-ui, sans-serif}button.option-monospace{font-family:ui-monospace, monospace}
button:last-child{border-inline-end:0}button.active{background:var(--vp-c-brand-soft);color:var(--vp-c-brand-1);font-weight:600}
svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
button:focus-visible{outline:2px solid var(--vp-c-brand-1);outline-offset:-3px}
</style>
