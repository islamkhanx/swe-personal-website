<script setup>
import { computed, watchEffect } from 'vue'
import inventory from '../../../content/site/projects.json'
import { copy } from './copy'
import { languages, voicePath } from './routes'
import VoiceWorkspace from './VoiceWorkspace.vue'
import VoiceSession from './VoiceSession.vue'
import './voice.css'

const props = defineProps({ route: { type: Object, required: true }, auth: { type: Object, required: true } })
const project = inventory.projects.find(project => project.demo.id === 'CNT-DEMO-02')
const text = computed(() => copy[props.route.locale])
watchEffect(() => {
  const { locale, view } = props.route
  document.documentElement.lang = locale
  document.title = text.value[view === 'demo' ? 'demo' : view === 'session' ? 'session' : 'workspace'] + ' · ' + text.value.title
  document.querySelector('meta[name="description"]')?.setAttribute('content', project.description[locale])
})
</script>

<template>
  <div class="vi">
    <a class="vi-skip" href="#voice-main">{{ text.skip }}</a>
    <header class="vi-top">
      <div class="vi-top-inner">
        <a class="vi-brand" :href="'/' + route.locale + '/'">
          <i class="vi-brand-mark" aria-hidden="true"></i><span>Islamkhan Serikbayev</span>
        </a>
        <nav :aria-label="text.nav">
          <a :href="voicePath(route.locale, 'demo')" :aria-current="route.view === 'demo' ? 'page' : undefined">{{ text.demo }}</a>
          <a :href="voicePath(route.locale, 'workspace')" :aria-current="route.view !== 'demo' ? 'page' : undefined">{{ text.workspace }}</a>
        </nav>
        <div class="vi-langs" role="group" :aria-label="text.pageLang">
          <a v-for="(name, lang) in languages" :key="lang" :href="voicePath(lang, route.view, route.id)"
             :lang="lang" :hreflang="lang" :aria-label="lang.toUpperCase() + ' · ' + name" :aria-current="route.locale === lang ? 'true' : undefined">{{ lang.toUpperCase() }}</a>
        </div>
        <button v-if="auth.state.status === 'member'" class="vi-account" type="button" @click="auth.signOut()">{{ text.signOut }}</button>
      </div>
    </header>
    <main id="voice-main" tabindex="-1">
      <template v-if="route.view === 'demo'">
        <div class="vi-intro"><h1>{{ text.title }}</h1><p>{{ project.description[route.locale] }}</p></div>
        <div class="vi-grid">
          <article class="vi-panel">
            <div class="vi-panel-head"><h2>{{ text.demo }}</h2><span>{{ text.sample }}</span></div>
            <div class="vi-line"><h3>{{ text.question }}</h3><p class="vi-question">{{ project.demo.question[route.locale] }}</p></div>
            <div class="vi-line"><h3>{{ text.answer }}</h3><p>{{ project.demo.answer[route.locale] }}</p></div>
            <div class="vi-line vi-coach"><h3>{{ text.coaching }}</h3><p>{{ project.demo.feedback[route.locale] }}</p></div>
            <div class="vi-line"><h3>{{ text.followUp }}</h3><p>{{ project.demo.followUp[route.locale] }}</p></div>
          </article>
          <aside class="vi-aside"><h2>{{ text.startTitle }}</h2><p>{{ text.startDescription }}</p>
            <a class="vi-primary" :href="voicePath(route.locale, 'workspace')">{{ text.open }} <span aria-hidden="true">↗</span></a>
          </aside>
        </div>
      </template>
      <template v-else-if="auth.state.status !== 'member'">
        <div class="vi-intro"><h1>{{ text.workspace }}</h1><p>{{ text.signedOut }}</p></div>
        <section class="vi-auth vi-panel"><p v-if="auth.state.status === 'loading'" role="status">{{ text.loading }}</p>
          <template v-else-if="auth.state.status === 'unavailable'"><p role="status">{{ text.unavailableAuth }}</p>
            <button @click="auth.load()">{{ text.retry }}</button></template>
          <button v-else class="vi-primary" @click="auth.signIn()">{{ text.signIn }}</button>
        </section>
      </template>
      <VoiceWorkspace v-else-if="route.view === 'workspace'" :key="auth.state.user + route.locale" :auth="auth" :locale="route.locale" />
      <VoiceSession v-else :key="auth.state.user + route.id + route.locale" :auth="auth" :locale="route.locale" :id="route.id" />
    </main>
  </div>
</template>
