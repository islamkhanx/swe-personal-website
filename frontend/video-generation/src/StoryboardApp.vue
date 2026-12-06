<script setup>
import { computed, onBeforeUnmount, ref, watch, watchEffect } from 'vue'
import projects from '../../../content/site/projects.json'
import { copy, languages } from './copy.js'
import { apiOrigin } from '../../api-origin.js'
import SceneFrame from './SceneFrame.vue'
import BoardEditor from './BoardEditor.vue'
import './storyboard.css'

const props = defineProps({ locale: { type: String, required: true }, demo: Boolean, boardId: String, identity: Object })
const project = projects.projects.find(p => p.demo.id === 'CNT-DEMO-01')
const t = computed(() => copy[props.locale])
const route = (lang, id = props.boardId) => '/' + lang + (props.demo ? '/projects/storyboard' : '/app/storyboards' + (id ? '/' + id : ''))
const workspace = computed(() => '/' + props.locale + '/app/storyboards')
const demoPath = computed(() => '/' + props.locale + '/projects/storyboard')
const example = computed(() => project.demo.scenes.map(s => {
  const text = s.text[props.locale]
  const split = text.indexOf('.') + 1
  return { title: text.slice(0, split), visual: text.slice(split).trim(), seconds: s.seconds }
}))
const selected = ref(0)
const note = ref('')
const language = ref(props.locale)
const boards = ref([])
const board = ref(null)
const busy = ref(false)
const loading = ref(false)
const error = ref('')
const notice = ref('')
const videoUrl = ref('')
const captionsUrl = ref('')
const rendering = ref(false)
let renderController
let epoch = 0
let timer
let pending = null
let repeat = null

watchEffect(() => {
  document.documentElement.lang = props.locale
  document.title = (props.demo ? project.title[props.locale] : t.value.studio) + ' · ' + (props.demo ? t.value.demo : t.value.workspace)
  const meta = document.querySelector('meta[name="description"]')
  if (meta) meta.content = project.description[props.locale]
})

async function request(path = '', method = 'GET', body, signal) {
  const token = await props.identity.token?.()
  if (!token) throw new Error('signIn')
  const res = await fetch(apiOrigin + '/api/video/storyboards' + path, {
    method, signal, cache: 'no-store', headers: { Authorization: 'Bearer ' + token, ...(body && { 'Content-Type': 'application/json' }) },
    body: body && JSON.stringify(body),
  })
  if (!res.ok) {
    const code = { 401: 'signIn', 403: 'signIn', 404: 'missing', 409: method === 'POST' && path === '' ? 'mismatch' : 'conflict',
      422: method === 'PUT' ? 'invalidScene' : 'invalid', 429: 'renderBusy' }[res.status]
    throw new Error(code || 'unavailable')
  }
  return res
}

async function api(path, method, body) {
  return (await request(path, method, body)).json()
}

function clearVideo() {
  renderController?.abort()
  renderController = undefined
  rendering.value = false
  if (videoUrl.value) URL.revokeObjectURL(videoUrl.value)
  if (captionsUrl.value) URL.revokeObjectURL(captionsUrl.value)
  videoUrl.value = captionsUrl.value = ''
}

watch(() => board.value?.revision, clearVideo)

function failure(e, retryAction = null) {
  error.value = Object.hasOwn(t.value, e.message) ? e.message : 'unavailable'
  repeat = retryAction
}

async function load() {
  const active = epoch
  loading.value = true
  error.value = ''
  clearTimeout(timer)
  try {
    const data = await api(props.boardId ? '/' + props.boardId : '')
    if (active !== epoch) return
    if (props.boardId) {
      board.value = data
      if (['queued', 'running'].includes(data.status)) timer = setTimeout(load, 900)
    } else boards.value = data
  } catch (e) { if (active === epoch) failure(e, load) }
  finally { if (active === epoch) loading.value = false }
}

watch(() => [props.identity?.account, props.identity?.ready, props.boardId, props.demo], () => {
  epoch++
  clearVideo()
  clearTimeout(timer)
  board.value = null
  boards.value = []
  note.value = ''
  pending = repeat = null
  busy.value = loading.value = false
  error.value = notice.value = ''
  if (!props.demo && props.identity?.account) load()
}, { immediate: true })
onBeforeUnmount(() => { epoch++; clearVideo(); clearTimeout(timer) })

async function mutate(action, retryAction) {
  if (busy.value) return
  const active = epoch
  busy.value = true
  error.value = notice.value = ''
  try { await action(active) }
  catch (e) { if (active === epoch) failure(e, retryAction) }
  finally { if (active === epoch) busy.value = false }
}

// Persist only a request fingerprint and UUID. An accepted job is also discoverable in history.
async function submission(owner, text, lang) {
  const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(lang + '\n' + text))
  const hash = Array.from(new Uint8Array(bytes), b => b.toString(16).padStart(2, '0')).join('')
  const key = 'video-generation:pending:' + owner
  try { pending = JSON.parse(sessionStorage.getItem(key)) || pending } catch { /* storage may be disabled */ }
  if (pending?.hash !== hash) pending = { hash, id: crypto.randomUUID() }
  try { sessionStorage.setItem(key, JSON.stringify(pending)) } catch { /* in-memory retry still works */ }
  return { key, id: pending.id }
}

async function create() {
  const text = note.value.trim()
  if (!text || text.length > 8000) { error.value = 'invalid'; return }
  await mutate(async active => {
    const lang = language.value
    const { key, id } = await submission(props.identity.account, text, lang)
    if (active !== epoch) return
    const created = await api('', 'POST', { submission_id: id, language: lang, note: text })
    if (active !== epoch) return
    try { sessionStorage.removeItem(key) } catch { /* optional retry cache */ }
    pending = null
    window.location.assign(workspace.value + '/' + created.id)
  }, create)
}
async function save(number, scene) {
  await mutate(async active => {
    const updated = await api('/' + props.boardId + '/scenes/' + number, 'PUT', { revision: board.value.revision, scene })
    if (active === epoch) { board.value = updated; notice.value = 'saved' }
  }, () => save(number, scene))
}
function narrationTrack(scenes, durationsHeader) {
  const durations = durationsHeader?.split(',').map(Number)
  if (durations?.length !== scenes.length || durations.some(seconds => !Number.isFinite(seconds) || seconds <= 0)) return ''
  const timestamp = seconds => new Date(Math.round(seconds * 1000)).toISOString().slice(11, 23)
  let start = 0
  const cues = scenes.map((scene, index) => {
    const end = start + durations[index]
    const narration = scene.narration.replace(/\s+/gu, ' ').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
    const cue = timestamp(start) + ' --> ' + timestamp(end) + '\n' + narration
    start = end
    return cue
  })
  return URL.createObjectURL(new Blob(['WEBVTT\n\n' + cues.join('\n\n') + '\n'], { type: 'text/vtt' }))
}

async function createVideo() {
  if (!board.value || busy.value || rendering.value) return
  const active = epoch
  const revision = board.value.revision
  const controller = new AbortController()
  renderController = controller
  rendering.value = true
  error.value = notice.value = ''
  repeat = null
  try {
    const response = await request('/' + props.boardId + '/video?revision=' + revision, 'POST', undefined, controller.signal)
    if (response.headers.get('content-type')?.split(';')[0] !== 'video/mp4') throw new Error('unavailable')
    const blob = await response.blob()
    if (active !== epoch || controller.signal.aborted || revision !== board.value?.revision) return
    if (!blob.size) throw new Error('unavailable')
    if (videoUrl.value) URL.revokeObjectURL(videoUrl.value)
    if (captionsUrl.value) URL.revokeObjectURL(captionsUrl.value)
    videoUrl.value = URL.createObjectURL(blob)
    captionsUrl.value = narrationTrack(board.value.scenes, response.headers.get('X-Scene-Durations'))
    notice.value = 'videoReady'
  } catch (e) {
    if (active === epoch && !controller.signal.aborted) failure(e)
  } finally {
    if (renderController === controller) {
      renderController = undefined
      rendering.value = false
    }
  }
}

async function retry() {
  await mutate(async active => {
    await api('/' + props.boardId + '/retry', 'POST')
    if (active === epoch) await load()
  }, retry)
}
async function signIn() {
  if (!props.identity.signIn) { error.value = 'unavailable'; return }
  await mutate(() => props.identity.signIn())
}
</script>

<template>
  <main class="vg">
    <header class="vg-bar"><nav :aria-label="t.studio">
      <a :href="demoPath" :aria-current="demo ? 'page' : undefined">{{ t.demo }}</a>
      <a :href="workspace" :aria-current="!demo && !boardId ? 'page' : undefined">{{ t.workspace }}</a>
      <button v-if="identity.account && identity.signOut" class="vg-signout" @click="mutate(() => identity.signOut())">{{ t.signOut }}</button>
    </nav><nav class="vg-languages" :aria-label="t.languageChoice">
      <a v-for="(name, code) in languages" :key="code" :lang="code" :href="route(code)"
        :hreflang="code" :aria-label="code.toUpperCase() + ' · ' + name" :aria-current="locale === code ? 'page' : undefined">{{ code.toUpperCase() }}</a>
    </nav></header>

    <template v-if="demo">
      <div class="vg-heading"><h1>{{ project.title[locale] }}</h1><p>{{ project.description[locale] }}</p>
        <a class="vg-primary" :href="workspace">{{ t.open }} <span aria-hidden="true">↗</span></a></div>
      <div class="vg-demo-grid">
        <section class="vg-card"><h2>{{ projects.labels.input[locale] }}</h2>
          <p class="vg-input-example">{{ project.demo.input[locale] }}</p>
          <h2>{{ t.scenes }}</h2>
          <div class="vg-scene-list">
            <button v-for="(s, i) in example" type="button" :key="i" :aria-pressed="i === selected" @click="selected = i">
              <span>{{ String(i + 1).padStart(2, '0') }}</span><strong>{{ s.title }}</strong><small>{{ s.seconds }} {{ t.seconds }}</small>
            </button>
          </div>
        </section>
        <section><h2>{{ t.example }}</h2><SceneFrame :scene="example[selected]" :index="selected" :count="example.length" :language="locale" :t="t"/>
          <p class="vg-disclosure">{{ projects.labels.disclosure[locale] }}</p>
        </section>
      </div>
    </template>

    <template v-else>
      <div class="vg-heading"><h1>{{ boardId ? t.studio : t.workspace }}</h1>
        <a v-if="boardId && identity.account" :href="workspace">{{ t.newBoard }}</a></div>
      <p v-if="!identity.ready" role="status">{{ t.loading }}</p>
      <section v-else-if="!identity.account" class="vg-card vg-gate"><p>{{ t.gate }}</p>
        <button class="vg-primary" @click="signIn">{{ t.signIn }}</button></section>
      <template v-else-if="!boardId">
        <div class="vg-workspace-grid"><form class="vg-card" novalidate @submit.prevent="create">
          <h2>{{ t.newBoard }}</h2><label for="vg-note">{{ t.note }}</label>
          <textarea id="vg-note" v-model="note" rows="5" required maxlength="8000" :placeholder="t.prompt"
            :aria-invalid="error === 'invalid'" :aria-describedby="error === 'invalid' ? 'vg-error' : 'vg-data'"></textarea>
          <fieldset class="vg-language-choice">
            <legend>{{ t.outputLanguage }}</legend>
            <div class="vg-language-options">
              <label v-for="(name, code) in languages" :key="code">
                <input v-model="language" type="radio" name="board-language" :value="code">
                <span :lang="code">{{ name }}</span>
              </label>
            </div>
          </fieldset>
          <p id="vg-data" class="vg-disclosure">{{ t.privacy }}</p>
          <button class="vg-primary" :disabled="busy">{{ busy ? t.loading : t.create }}</button>
        </form><section class="vg-history"><h2>{{ t.history }}</h2>
          <p v-if="loading" role="status">{{ t.loading }}</p><p v-else-if="!boards.length && !error">{{ t.empty }}</p>
          <ul v-else><li v-for="item in boards" :key="item.id"><a :href="workspace + '/' + item.id"><strong :lang="item.language">{{ item.title }}</strong>
            <small>{{ languages[item.language] }} · {{ t[item.status] }}</small></a></li></ul>
        </section></div>
      </template>
      <template v-else-if="board">
        <BoardEditor v-if="board.status === 'ready'" :board="board" :t="t" :busy="busy" :rendering="rendering"
          :video-url="videoUrl" :captions-url="captionsUrl" @save="save" @create-video="createVideo"/>
        <div v-else class="vg-card" aria-live="polite"><h2>{{ t[board.status] }}</h2>
          <button v-if="board.status === 'failed'" :disabled="busy" @click="retry">{{ t.retry }}</button>
          <p v-else>{{ t.pending }}</p></div>
      </template>
      <p v-else-if="loading" role="status">{{ t.loading }}</p>
    </template>
    <div v-if="error" id="vg-error" class="vg-message" role="alert"><p>{{ t[error] }}</p>
      <button v-if="identity.account && (error === 'conflict' || (error === 'unavailable' && repeat))" type="button" @click="error === 'conflict' ? load() : repeat()">
        {{ error === 'conflict' ? t.reopen : t.retry }}</button></div>
    <p role="status" class="vg-notice">{{ notice && t[notice] }}</p>
  </main>
</template>
