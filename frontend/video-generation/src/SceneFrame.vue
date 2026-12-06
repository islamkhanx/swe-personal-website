<script setup>
defineProps({ scene: Object, index: Number, count: Number, t: Object, language: String })
</script>

<template>
  <figure class="vg-frame">
    <div class="vg-screen">
      <div class="vg-frame-meta"><span>{{ t.scene }} {{ index + 1 }} / {{ count }}</span><span>{{ scene.seconds == null ? '—' : scene.seconds + ' ' + t.seconds }}</span></div>
      <div class="vg-screen-text" :lang="language">
        <h3>{{ scene.title }}</h3>
        <p>{{ scene.visual }}</p>
      </div>
      <div class="vg-filmstrip" aria-hidden="true"><i v-for="n in count" :key="n" :class="{ selected: n === index + 1 }"></i></div>
    </div>
    <figcaption v-if="scene.narration"><b>{{ t.narration }}</b><p :lang="language">{{ scene.narration }}</p></figcaption>
  </figure>
</template>
