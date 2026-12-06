<script setup>
import { computed, ref, watch } from 'vue'
import SceneFrame from './SceneFrame.vue'
const props = defineProps({ board: Object, t: Object, busy: Boolean })
const emit = defineEmits(['save'])
const index = ref(0)
const tab = ref('edit')
const draft = ref({})
const invalid = ref(false)
const scene = computed(() => props.board.scenes[index.value])
watch(scene, value => { draft.value = { ...value }; invalid.value = false }, { immediate: true })
function submit() {
  const { title, visual, narration, seconds } = draft.value
  invalid.value = ![title, visual, narration].every(v => v.trim()) ||
    !Number.isInteger(seconds) || seconds < 1 || seconds > 60
  if (!invalid.value) emit('save', index.value + 1, { ...draft.value })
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
        <label>{{ t.narration }}<textarea v-model="draft.narration" :lang="board.language" required maxlength="600" rows="2"></textarea></label>
        <label>{{ t.duration }}<input v-model.number="draft.seconds" type="number" min="1" max="60" step="1" required></label>
        <p v-if="invalid" role="alert">{{ t.invalidScene }}</p>
        <button class="vg-primary" :disabled="busy">{{ t.save }}</button>
      </form>
      <section :class="{ 'vg-mobile-hidden': tab !== 'preview' }" :aria-label="t.preview">
        <h2>{{ t.preview }}</h2>
        <SceneFrame :scene="scene" :index="index" :count="board.scenes.length" :t="t" :language="board.language"/>
      </section>
    </div>
  </div>
</template>
