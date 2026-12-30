<script setup lang="ts">
import { withBase } from 'vitepress'
import languages from '../../i18n.json'
import flow from '../../../../scripts/guide-flow-labels.json'
import intros from '../../../../scripts/home-intros.json'
import install from '../../../../scripts/install-flow-labels.json'

const props = defineProps<{ lang: keyof typeof languages }>()
const entry = languages[props.lang]
const ui = entry.ui
const labels = flow[props.lang]
const [, , , custom, ready] = intros[props.lang]
const [installTitle, installText] = install[props.lang]
const link = (path: string) => withBase((entry.route ? '/' + entry.route : '') + '/' + path)
</script>

<template>
  <section :dir="entry.dir">
    <h2>{{ labels[3] }}</h2>
    <div class="options">
      <article class="option">
        <h3><a :href="link('design-your-clock')">{{ ui.designClock }}</a></h3>
        <p>{{ custom }}</p>
        <a :href="link('guide/environment')">{{ labels[1] }} →</a>
      </article>
      <article class="option">
        <h3><a :href="link('guide/releases')">{{ ui.releases }}</a></h3>
        <p>{{ ready }}</p>
      </article>
    </div>
    <h2>{{ installTitle }}</h2>
    <p>{{ installText }}</p>
    <ul>
      <li><a :href="link('guide/ereader')">E-reader</a></li>
    </ul>
  </section>
</template>

<style scoped>
.options {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr));
  gap: 1rem;
  margin: 1rem 0 2rem;
}
.option {
  border: 1px solid var(--vp-c-divider);
  border-radius: 12px;
  background: var(--vp-c-bg-soft);
  padding: 1.25rem;
}
.option h3 {
  font-size: 1.15rem;
  font-weight: 600;
}
.option p {
  margin: .65rem 0;
  line-height: 1.6;
  color: var(--vp-c-text-2);
}
section > h2 {
  border-top: 1px solid var(--vp-c-divider);
  margin-top: 2rem;
  padding-top: 1.25rem;
  font-size: 1.5rem;
  font-weight: 600;
}
section > p { margin: .75rem 0; }
</style>
