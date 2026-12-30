import DefaultTheme from 'vitepress/theme'
import Showcase from './components/Showcase.vue'
import StartOptions from './components/StartOptions.vue'
import './home.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('ClockShowcase', Showcase)
    app.component('StartOptions', StartOptions)
  }
}
