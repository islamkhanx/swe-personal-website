import { createApp, h, shallowRef } from 'vue'
import StoryboardApp from './StoryboardApp.vue'
import { standaloneIdentity } from './identity.js'

const [, locale, section, , boardId] = location.pathname.split('/')
const demo = section === 'projects'
const identity = shallowRef({ ready: false, account: null })

createApp({
  render: () => h(StoryboardApp, { locale, demo, boardId, identity: identity.value }),
}).mount('#storyboard')

if (!demo) {
  standaloneIdentity().then(adapter => {
    identity.value = adapter.identity
    window.addEventListener('pagehide', event => {
      if (!event.persisted) adapter.dispose?.()
    }, { once: true })
  }).catch(() => { identity.value = { ready: true, account: null } })
}
