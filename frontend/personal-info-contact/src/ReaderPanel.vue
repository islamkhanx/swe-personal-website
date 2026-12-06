<script setup>
defineProps({ t: Object, state: { type: String, default: 'guest' }, details: Object, available: Boolean })
defineEmits(['signin', 'retry'])
</script>
<template>
  <div class="reader-panel">
    <div id="background-details"><h3>{{ t.backgroundReader }}</h3>
      <p v-if="state === 'ready'">{{ details.background || t.empty }}</p>
      <p v-else-if="state === 'loading'" role="status">{{ t.loading }}</p>
      <p v-else-if="state === 'error'" role="alert">{{ t.readerError }}</p>
      <p v-else>{{ t.reader }}</p>
    </div>
    <div id="future-plans-details"><h3>{{ t.plansReader }}</h3>
      <p v-if="state === 'ready'">{{ details.futurePlans || t.empty }}</p>
    </div>
    <div v-if="state === 'error'"><button class="btn quiet" @click="$emit('retry')">{{ t.tryAgain }}</button></div>
    <div v-else-if="state === 'guest'">
      <button v-if="available" class="btn quiet" @click="$emit('signin')">{{ t.signin }}</button>
      <span v-else class="subtle">{{ t.signUnavailable }}</span>
    </div>
  </div>
</template>
