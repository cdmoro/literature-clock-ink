import DefaultTheme from 'vitepress/theme'
import Showcase from './components/Showcase.vue'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('ClockShowcase', Showcase)
  }
}
