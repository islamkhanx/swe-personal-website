<script setup>
import { onMounted, onBeforeUnmount, ref } from 'vue'
import { copy } from './copy'
import { languages, voicePath } from './routes'
import { voiceApi } from './api'

const hostedSpeech = import.meta.env.VITE_HOSTED_SPEECH === 'openai'
const props = defineProps({ locale: String, auth: Object })
const t = copy[props.locale], api = voiceApi(props.auth)
const language = ref(props.locale), history = ref(null), error = ref(''), starting = ref(false)
const controller = new AbortController()
let pending = null
async function load() {
  error.value = ''
  try { history.value = await api('', { signal: controller.signal }) }
  catch (failure) { if (!controller.signal.aborted) error.value = failure.message }
}
async function start() {
  if (starting.value) return
  starting.value = true
  error.value = ''
  if (pending?.language !== language.value) pending = { session_id: crypto.randomUUID(), language: language.value }
  try {
    const result = await api('', { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(pending), signal: controller.signal })
    if (!controller.signal.aborted) location.assign(voicePath(props.locale, 'session', result.id))
  } catch (failure) { if (!controller.signal.aborted) error.value = failure.message }
  finally { starting.value = false }
}
onMounted(load)
onBeforeUnmount(() => controller.abort())
</script>

<template>
  <div class="vi-heading-row"><div class="vi-intro"><h1>{{ t.workspace }}</h1><p>{{ t.startDescription }}</p></div>
    <button class="vi-quiet" @click="auth.signOut()">{{ t.signOut }}</button></div>
  <div class="vi-grid">
    <section class="vi-panel vi-padded"><h2>{{ t.startTitle }}</h2>
      <p v-if="hostedSpeech">{{ t.hostedSpeech }}</p>
      <form @submit.prevent="start"><label for="practice-language">{{ t.practiceLang }}</label>
        <select id="practice-language" v-model="language" required :disabled="starting">
          <option v-for="(name, lang) in languages" :key="lang" :value="lang" :lang="lang">{{ name }}</option>
        </select><button class="vi-primary" :disabled="starting">{{ starting ? t.loading : t.start }}</button>
      </form>
      <div v-if="error" role="alert"><p>{{ t[error] || t.service_unavailable }}</p><button @click="load">{{ t.retry }}</button></div>
      <div class="vi-note"><h3>{{ t.how }}</h3><p>{{ t.handling }}</p></div>
    </section>
    <aside class="vi-aside"><h2>{{ t.history }}</h2>
      <p v-if="!history && !error" role="status">{{ t.loading }}</p><p v-else-if="history?.length === 0">{{ t.empty }}</p>
      <ul v-if="history?.length" class="vi-history">
        <li v-for="entry in history" :key="entry.id">
          <a :href="voicePath(locale, 'session', entry.id)">{{ entry.complete ? t.review : t.resume }} <span aria-hidden="true">↗</span></a>
          <span>{{ languages[entry.language] }} · {{ entry.completed }}/2 · {{ new Date(entry.updated_at).toLocaleString(locale) }}</span>
        </li>
      </ul>
    </aside>
  </div>
</template>
