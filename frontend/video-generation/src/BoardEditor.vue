<script setup>
import { computed, ref, watch } from 'vue'
import SceneFrame from './SceneFrame.vue'
import { languages } from './copy.js'
const props = defineProps({ board: Object, t: Object, busy: Boolean, rendering: Boolean, videoUrl: String, captionsUrl: String })
const emit = defineEmits(['save', 'create-video'])
const index = ref(0)
const tab = ref('edit')
const draft = ref({})
const invalid = ref(false)
const scene = computed(() => props.board.scenes[index.value])
watch(scene, value => { draft.value = { ...value }; invalid.value = false }, { immediate: true })
const edited = computed(() => ['title', 'visual', 'narration'].some(key => draft.value[key] !== scene.value[key]))
const duration = computed(() => {
  const narration = draft.value.narration.trim()
  if (narration === scene.value.narration.trim()) return scene.value.seconds
  if (!narration) return null
  return Math.min(60, Math.ceil(narration.split(/\s+/u).length * 60 / 150))
})
const preview = computed(() => ({ ...draft.value, seconds: duration.value }))

function submit() {
  const { title, visual, narration } = draft.value
  invalid.value = ![title, visual, narration].every(v => v.trim())
  if (!invalid.value) emit('save', index.value + 1, { title, visual, narration })
}
</script>
<template>
  <div class="vg-editor">
    <nav class="vg-shots" :aria-label="t.scenes">
      <button v-for="(s, i) in board.scenes" :key="i" type="button" :aria-pressed="index === i"
        :disabled="busy" @click="index = i"><span>{{ String(i+1).padStart(2, '0') }}</span><strong :lang="board.language">{{ s.title }}</strong></button>
    </nav>
    <div class="vg-mobile-tabs"><button v-for="v in ['edit','preview']" :key="v" type="button"
      :aria-pressed="tab === v" @click="tab = v">{{ t[v] }}</button></div>
    <div class="vg-editor-panes">
      <form class="vg-card" :class="{ 'vg-mobile-hidden': tab !== 'edit' }" novalidate @submit.prevent="submit">
        <h2>{{ t.edit }}</h2>
        <label>{{ t.title }}<input v-model="draft.title" :lang="board.language" required maxlength="100"></label>
        <label>{{ t.visual }}<textarea v-model="draft.visual" :lang="board.language" required maxlength="600" rows="2"></textarea></label>
        <label>{{ t.narration }}<textarea id="vg-narration" v-model="draft.narration" :lang="board.language" required maxlength="600" rows="4"></textarea></label>
        <div class="vg-estimate"><span id="vg-estimate-label">{{ t.duration }}</span>
          <output for="vg-narration" class="vg-duration" aria-labelledby="vg-estimate-label">{{ duration === null ? '—' : duration + ' ' + t.seconds }}</output>
        </div>
        <p v-if="invalid" role="alert">{{ t.invalidScene }}</p>
        <button class="vg-primary" :disabled="busy">{{ t.save }}</button>
      </form>
      <section :class="{ 'vg-mobile-hidden': tab !== 'preview' }" :aria-label="t.preview">
        <h2>{{ t.preview }}</h2>
        <SceneFrame :scene="preview" :index="index" :count="board.scenes.length" :t="t" :language="board.language"/>
      </section>
    </div>
    <section class="vg-render" :aria-label="t.createVideo" :aria-busy="rendering">
      <p id="vg-render-disclosure" class="vg-disclosure">{{ t.voiceDisclosure }}</p>
      <p v-if="edited" id="vg-render-unsaved">{{ t.saveBeforeVideo }}</p>
      <button class="vg-primary" type="button" :disabled="busy || rendering || edited"
        :aria-describedby="edited ? 'vg-render-disclosure vg-render-unsaved' : 'vg-render-disclosure'"
        @click="emit('create-video')">{{ rendering ? t.rendering : t.createVideo }}</button>
      <template v-if="videoUrl">
        <video :key="videoUrl" :src="videoUrl" controls playsinline preload="metadata" :aria-label="t.video">
          <track v-if="captionsUrl" kind="captions" :src="captionsUrl" :srclang="board.language" :label="languages[board.language]">
        </video>
        <a :href="videoUrl" :download="'storyboard-' + board.id + '.mp4'">{{ t.download }}</a>
      </template>
    </section>
  </div>
</template>
