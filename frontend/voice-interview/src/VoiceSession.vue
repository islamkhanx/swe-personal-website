<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { copy, scoringRule } from './copy'
import { languages, voicePath } from './routes'
import { voiceApi } from './api'
import { openMicrophone } from './record'

const hostedSpeech = import.meta.env.VITE_HOSTED_SPEECH === 'openai'
const props = defineProps({ locale: String, auth: Object, id: String })
const t = copy[props.locale], api = voiceApi(props.auth), path = '/' + props.id
const state = ref(null), phase = ref('loading'), error = ref(''), info = ref(''), level = ref(0), heading = ref()
const questionHeading = ref()
const current = computed(() => state.value?.questions[state.value.answers.length])
let mic, finishRecording, player, request
let disposed = false

function stopPlayer() {
  if (player) { player.onended = null; player.pause(); player = null }
  if (phase.value === 'speaking') phase.value = 'ready'
}
function cancelMic() {
  mic?.abort()
  mic = null
  finishRecording = null
  level.value = 0
}
function discard() { cancelMic(); phase.value = 'ready'; info.value = 'paused' }
function failed(failure) {
  phase.value = 'ready'
  error.value = failure.message || failure
}
async function playback(automatic = false) {
  stopPlayer()
  if (!current.value || document.hidden) return
  error.value = ''
  const audio = new Audio(current.value.audio)
  player = audio
  audio.onended = () => { if (player === audio) stopPlayer() }
  try { await audio.play(); if (player === audio) phase.value = 'speaking' }
  catch { if (player === audio) { stopPlayer(); if (!automatic) error.value = 'playback' } }
}
async function load() {
  stopPlayer()
  cancelMic()
  request?.abort()
  const operation = new AbortController()
  request = operation
  phase.value = 'loading'
  error.value = ''
  try {
    const result = await api(path, { signal: operation.signal })
    if (operation.signal.aborted) return
    state.value = result
    phase.value = 'ready'
    if (current.value) void playback(true)
  } catch (failure) { if (!operation.signal.aborted) failed(failure) }
}
async function send(blob, number) {
  cancelMic()
  const operation = new AbortController()
  request = operation
  phase.value = 'transcribing'
  try {
    const result = await api(path + '/turns/' + number, { method: 'PUT', headers: { 'Content-Type': 'audio/wav' },
      body: blob, signal: operation.signal })
    if (operation.signal.aborted) return
    state.value = result
    phase.value = 'ready'
    await nextTick()
    const target = questionHeading.value || heading.value
    target?.focus()
    if (current.value) void playback(true)
  } catch (failure) { if (!operation.signal.aborted) failed(failure) }
}
async function record() {
  stopPlayer()
  cancelMic()
  error.value = ''
  info.value = ''
  phase.value = 'requesting'
  const number = current.value.number
  const attempt = new AbortController()
  mic = attempt
  try {
    const finish = await openMicrophone({ signal: attempt.signal, onReady: () => { phase.value = 'listening' },
      onLevel: value => { level.value = value },
      onEnd: blob => { if (!disposed) void send(blob, number) },
      onError: code => { if (!disposed) { cancelMic(); failed(code) } },
    })
    if (mic === attempt) finishRecording = finish
  } catch (failure) { if (!attempt.signal.aborted) { cancelMic(); failed(failure) } }
}
function pageHidden() {
  if (document.hidden) { stopPlayer(); if (mic) discard() }
}
function leave() { stopPlayer(); cancelMic(); request?.abort() }
onMounted(() => { void load(); document.addEventListener('visibilitychange', pageHidden); window.addEventListener('pagehide', leave) })
onBeforeUnmount(() => {
  disposed = true
  leave()
  document.removeEventListener('visibilitychange', pageHidden)
  window.removeEventListener('pagehide', leave)
})
</script>

<template>
  <a class="vi-back" :href="voicePath(locale, 'workspace')"><span aria-hidden="true">←</span> {{ t.back }}</a>
  <div class="vi-intro"><h1 ref="heading" tabindex="-1">{{ state?.assessment ? t.saved : t.session }}</h1>
    <p v-if="state"><template v-if="state.role">{{ t[state.role] }} · </template>{{ languages[state.language] }} · {{ t.progress }} {{ state.answers.length }}/{{ state.questions.length }}</p></div>
  <div v-if="error" class="vi-error" role="alert"><p>{{ t[error] || t.service_unavailable }}</p>
    <button v-if="error !== 'not_found'" @click="load">{{ t.reload }}</button></div>
  <p v-if="phase === 'loading'" role="status">{{ t.loading }}</p>
  <div v-if="current" class="vi-grid">
    <section class="vi-panel">
      <div class="vi-panel-head"><h2>{{ t.question }} {{ current.number }}</h2>
        <button v-if="['ready','speaking'].includes(phase)" @click="phase === 'speaking' ? stopPlayer() : playback()">{{ phase === 'speaking' ? t.stopPlay : t.play }}</button></div>
      <div class="vi-line"><p ref="questionHeading" class="vi-question vi-active-question" tabindex="-1" :lang="state.language">{{ current.text }}</p></div>
      <div class="vi-recorder">
        <p class="vi-state" role="status"><i aria-hidden="true" :class="{ active: phase === 'listening' }"></i>{{ t[phase] }}</p>
        <div v-if="phase === 'listening'" class="vi-meter" aria-hidden="true"><i :style="{width: (level*100)+'%'}"></i></div>
        <p>{{ t.instruction }}</p>
        <p v-if="hostedSpeech">{{ t.hostedSpeech }}</p>
        <div class="vi-actions">
          <button v-if="['ready', 'speaking'].includes(phase)" class="vi-primary" @click="record">{{ t.mic }}</button>
          <button v-if="phase === 'listening'" class="vi-primary" @click="finishRecording?.()">{{ t.finish }}</button>
          <button v-if="['requesting','listening'].includes(phase)" @click="discard">{{ t.cancel }}</button>
        </div><p v-if="info" role="status">{{ t[info] }}</p>
      </div>
    </section>
    <aside class="vi-aside"><h2>{{ state.answers.length ? t.dialogue : t.how }}</h2>
      <p v-if="!state.answers.length">{{ t.handling }}</p>
      <ol v-else class="vi-dialogue"><li v-for="(answer, i) in state.answers" :key="i">
        <h3>{{ t.question }} {{ state.questions[i].number }}</h3>
        <strong :lang="state.language">{{ state.questions[i].text }}</strong>
        <p :lang="state.language">{{ answer }}</p>
      </li></ol>
    </aside>
  </div>
  <section v-else-if="state?.assessment" class="vi-review">
    <div v-if="state.result" class="vi-result">
      <h2>{{ t.result }}</h2>
      <p class="vi-outcome">
        <strong>{{ state.result.passed ? t.pass : t.noPass }}</strong>
        <span>{{ t.score }} {{ state.result.score }}/{{ state.result.max_score }}</span>
      </p>
      <p>{{ scoringRule(t, state.result.pass_score, state.result.max_score) }}</p>
    </div>
    <div class="vi-panel">
      <div class="vi-panel-head"><h2>{{ t.coaching }}</h2></div>
      <article v-for="item in state.assessment" :key="item.turn" :data-turn="item.turn" class="vi-line vi-coach">
        <div class="vi-turn-heading">
          <h3>{{ t.question }} {{ item.turn }}</h3>
          <span v-if="item.score != null">{{ t.score }} {{ item.score }}/{{ item.max_score }}</span>
        </div>
        <p class="vi-question" :lang="state.language">{{ state.questions[item.turn - 1].text }}</p>
        <h4>{{ t.answer }}</h4>
        <blockquote :lang="state.language">{{ state.answers[item.turn - 1] }}</blockquote>
        <h4>{{ t.coaching }}</h4>
        <p :lang="state.language">{{ item.advice }}</p>
      </article>
      <p class="vi-footnote">{{ t.practiceOnly }}</p>
    </div>
  </section>
</template>
