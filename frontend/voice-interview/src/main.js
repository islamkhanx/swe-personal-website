import { createApp } from 'vue'
import VoiceInterview from './VoiceInterview.vue'
import { matchVoiceRoute } from './routes'
import { standaloneAuth } from './auth'

const route = matchVoiceRoute(location.pathname)
if (route) {
  const auth = standaloneAuth()
  createApp(VoiceInterview, { route, auth }).mount('#app')
  if (route.view !== 'demo') void auth.load()
}
