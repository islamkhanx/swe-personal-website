<script setup>
import { languages } from './copy.js'
import ProjectModules from './ProjectModules.vue'
import Background from './Background.vue'
import ReaderPanel from './ReaderPanel.vue'
const { m } = defineProps({ m: Object })
const path = slug => '/' + m.locale + '/' + slug
const topics = [['projects', 'selected'], ['background', 'background'], ['achievements', 'achievements'], ['interests', 'interests'], ['future-plans', 'plans'], ['contact', 'contact']]
const localePath = code => '/' + code + '/' + (m.page === 'home' || ['404', 'unavailable'].includes(m.page) ? '' : m.page)
</script>
<template>
  <a class="skip" href="#main-content">{{ m.t.skip }}</a>
  <header class="topbar"><div class="bar-inner">
    <a class="brand" :href="path('')"><i class="brand-mark" aria-hidden="true"></i><span>{{ m.name }}</span></a>
    <nav class="primary" :aria-label="m.t.mainNav">
      <a v-for="[slug, key] in [['', 'profile'], ['projects', 'projects'], ['contact', 'contact']]" :key="key"
        :href="path(slug)" :aria-current="(m.page === (slug || 'home')) ? 'page' : null">{{ m.t[key] }}</a>
    </nav>
    <nav class="languages" :aria-label="m.t.language"><a v-for="(name, code) in languages" :key="code" :lang="code" :hreflang="code"
      :href="localePath(code)" :aria-label="name" :title="name" :aria-current="m.locale === code ? 'true' : null">{{ code.toUpperCase() }}</a></nav>
    <div id="profile-auth"><a class="account" :href="path('#background-details')">{{ m.t.readerPage }}</a></div>
  </div></header>

  <main v-if="m.page === 'home'" id="main-content" tabindex="-1" class="page-layout">
    <aside class="sidebar"><nav :aria-label="m.t.contents"><p class="micro">{{ m.t.contents }}</p>
      <a v-for="[id, key] in topics" :key="id" :href="'#' + id">{{ m.t[key] }}</a></nav></aside>
    <div class="profile-body">
      <div class="hero"><span class="place"><i aria-hidden="true"></i>{{ m.location }}</span><h1>{{ m.name }}</h1><p>{{ m.info.introduction.text }}</p></div>
      <section id="projects" class="selected-projects"><h2>{{ m.t.selected }}</h2><ProjectModules :model="m"/></section>
      <Background :m="m"/>
      <div id="profile-reader"><ReaderPanel :t="m.t"/></div>
      <section id="contact" class="section-block contact-strip"><div><h2>{{ m.t.contact }}</h2><p>{{ m.t.contactShort }}</p></div>
        <a class="btn quiet" :href="path('contact')">{{ m.t.contact }} <span aria-hidden="true">→</span></a>
      </section>
    </div>
  </main>

  <main v-else id="main-content" class="subpage" tabindex="-1">
    <a class="back" :href="path('')"><span aria-hidden="true">←</span> {{ m.t.returnProfile }}</a>
    <template v-if="m.page === 'projects'"><div class="sub-hero"><h1>{{ m.t.projects }}</h1><p>{{ m.t.projectsDesc }}</p></div><ProjectModules :model="m" heading-level="h2"/></template>
    <template v-else-if="m.page === 'contact'">
      <div class="sub-hero"><h1>{{ m.contact.title }}</h1><p>{{ m.contact.text }}</p></div>
      <div class="contact-card"><div class="contact-account"><i class="brand-mark" aria-hidden="true"></i><div><strong>GitHub</strong><span>@islamkhanx</span></div></div>
        <a class="btn amber" :href="m.contact.url" rel="me noreferrer">{{ m.contact.label }} <span aria-hidden="true">↗</span></a></div>
      <div class="privacy-short"><h2>{{ m.t.privacy }}</h2><p>{{ m.t.contactPrivacy }}</p><a class="text-link" :href="path('privacy')">{{ m.t.readPrivacy }} <span aria-hidden="true">→</span></a></div>
    </template>
    <template v-else-if="m.page === 'privacy'"><article class="notice"><div class="sub-hero"><h1>{{ m.notice[0].title }}</h1><p>{{ m.notice[0].text }}</p></div>
      <section v-for="part in m.notice.slice(1)" :key="part.title"><h2>{{ part.title }}</h2><p>{{ part.text }}</p></section>
      <a class="text-link" :href="path('contact')">{{ m.t.contact }} <span aria-hidden="true">→</span></a></article></template>
    <div v-else-if="m.page === 'unavailable'" class="sub-hero"><h1>{{ m.t.serviceOffline }}</h1><p>{{ m.t.serviceOfflineCopy }}</p></div>
    <div v-else class="sub-hero"><h1>{{ m.t.missing }}</h1><p>{{ m.t.missingCopy }}</p></div>
  </main>

  <footer class="site-footer"><div><span>{{ m.name }}</span><nav :aria-label="m.t.footerNav"><a :href="path('contact')">{{ m.t.contact }}</a><a :href="path('privacy')">{{ m.t.privacy }}</a></nav></div></footer>
</template>
