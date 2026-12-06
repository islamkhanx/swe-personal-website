<script setup>
defineProps({ model: Object, headingLevel: { type: String, default: 'h3' } })
const waveform = [13, 20, 32, 17, 42, 60, 86, 64, 39, 54, 74, 93, 61, 35, 22, 46, 68, 44, 27, 14, 25, 39, 58, 83, 100, 73, 47, 64, 88, 53, 27, 17, 36, 61, 45, 24, 13, 20, 38, 58, 34, 16]
</script>

<template>
  <div class="project-list">
    <article v-for="card in model.cards" :key="card.slug" class="project-card">
      <div class="project-preview">
        <div class="preview-head">
          <span class="preview-type"><i class="project-icon" :class="card.slug" aria-hidden="true"></i>{{ card.slug === 'storyboard' ? model.t.storyboard : model.t.dialogue }}</span>
          <span>{{ model.t.concept }}</span>
        </div>
        <div v-if="card.scenes" class="scene-interface">
          <div class="scene-list">
            <span class="micro">{{ model.t.scenes }}</span>
            <ol>
              <li v-for="(scene, i) in card.scenes" :key="scene.title" :class="{ selected: i === 0 }">
                <span class="scene-n" aria-hidden="true">0{{ i + 1 }}</span><span>{{ scene.title }}</span>
                <small>{{ scene.seconds }}{{ model.t.sec }}</small>
              </li>
            </ol>
          </div>
          <div class="scene-frame">
            <div class="frame-copy"><span class="micro">{{ model.t.preview }}</span><strong>{{ model.t.book }}</strong></div>
            <div class="book-art" aria-hidden="true"><div class="book back"></div><div class="book front"><i></i><b></b></div></div>
          </div>
        </div>
        <div v-else class="dialogue-interface">
          <div class="sample-question"><span class="micro">{{ model.t.question }}</span><p>{{ card.question }}</p></div>
          <div class="audio-pane"><div class="wave" aria-hidden="true"><i v-for="(h, i) in waveform" :key="i" :style="{ height: h + '%' }"></i></div><span class="micro">{{ model.t.wave }}</span></div>
        </div>
      </div>
      <div class="project-detail">
        <div><component :is="headingLevel"><a :href="card.view">{{ card.title }}</a></component><p>{{ card.text }}</p></div>
        <div class="actions"><a class="btn quiet" :href="card.view">{{ model.t.view }}</a><a class="btn amber" :href="card.app">{{ model.t.open }} <span aria-hidden="true">↗</span></a></div>
      </div>
    </article>
  </div>
</template>
