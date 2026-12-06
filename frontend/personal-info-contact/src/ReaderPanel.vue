<script setup>
defineProps({ t: Object, state: { type: String, default: 'connecting' }, details: Object, available: Boolean })
defineEmits(['signin', 'retry'])
</script>

<template>
  <section id="future-plans" class="section-block reader-section" aria-labelledby="reader-heading">
    <h2 id="reader-heading">{{ t.readerTitle }}</h2>
    <div id="background-details">
      <template v-if="state === 'ready'">
        <section v-if="details.goals?.length || details.futurePlans" id="future-plans-details" class="reader-plans">
          <h3>{{ t.plans }}</h3>
          <ul v-if="details.goals?.length" class="goal-list"><li v-for="goal in details.goals" :key="goal">{{ goal }}</li></ul>
          <p v-if="details.futurePlans">{{ details.futurePlans }}</p>
        </section>
        <section v-if="details.work?.length">
          <h3>{{ t.workReader }}</h3>
          <details v-for="role in details.work" :key="role.id" class="disclosure reader-role">
            <summary lang="en">{{ role.title }}</summary>
            <ul class="facts"><li v-for="point in role.highlights" :key="point">{{ point }}</li></ul>
          </details>
        </section>
        <section v-if="details.background"><h3>{{ t.backgroundReader }}</h3><p>{{ details.background }}</p></section>
        <p v-if="!details.goals?.length && !details.work?.length && !details.background && !details.futurePlans">{{ t.empty }}</p>
      </template>
      <div v-else id="future-plans-details" class="reader-panel">
        <p v-if="state === 'loading'" role="status">{{ t.loading }}</p>
        <template v-else-if="state === 'error'"><p role="alert">{{ t.readerError }}</p><button type="button" class="btn quiet" @click="$emit('retry')">{{ t.tryAgain }}</button></template>
        <template v-else>
          <p>{{ t.reader }}</p>
          <button v-if="available && state === 'guest'" type="button" class="btn quiet" @click="$emit('signin')">{{ t.signin }}</button>
          <span v-else-if="state === 'unavailable'" class="subtle">{{ t.signUnavailable }}</span>
        </template>
      </div>
    </div>
  </section>
</template>

<style scoped>
.reader-section section { margin: 1.3rem 0; }
.reader-section h3 { margin-bottom: .6rem; }
.reader-section .reader-panel { margin-top: .75rem; justify-items: start; }
.reader-role .facts { padding: 0 1rem 1rem 2.5rem; }
.reader-role + .reader-role { margin-top: .4rem; }
</style>
