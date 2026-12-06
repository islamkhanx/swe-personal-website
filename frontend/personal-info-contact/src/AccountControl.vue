<script setup>
import { onMounted, onUnmounted, ref } from 'vue'

const props = defineProps({
  t: Object,
  status: { type: String, default: 'connecting' },
  signedIn: Boolean
})
const emit = defineEmits(['signin', 'signout'])
const menu = ref(null)

function act() {
  menu.value.open = false
  menu.value.querySelector('summary').focus()
  emit(props.signedIn ? 'signout' : 'signin')
}
function closeOutside(event) {
  if (menu.value?.open && !menu.value.contains(event.target)) menu.value.open = false
}
function closeOnEscape(event) {
  if (event.key === 'Escape' && menu.value.open) {
    menu.value.open = false
    menu.value.querySelector('summary').focus()
  }
}
onMounted(() => document.addEventListener('click', closeOutside))
onUnmounted(() => document.removeEventListener('click', closeOutside))
</script>

<template>
  <details ref="menu" class="account-menu" @keydown="closeOnEscape">
    <summary class="account">{{ t.account }}</summary>
    <div class="account-popover">
      <button v-if="status === 'ready'" type="button" class="btn quiet" @click="act">{{ signedIn ? t.signout : t.signin }}</button>
      <span v-else role="status">{{ status === 'unavailable' ? t.signUnavailable : t.checkingAccount }}</span>
    </div>
  </details>
</template>

<style scoped>
.account-menu { position: relative; }
.account-menu summary { display: flex; align-items: center; gap: .5rem; cursor: pointer; list-style: none; }
.account-menu summary::-webkit-details-marker { display: none; }
.account-menu summary::after { content: ''; width: .35rem; height: .35rem; border: solid currentColor; border-width: 0 1px 1px 0; transform: rotate(45deg) translateY(-.1rem); }
.account-popover { position: absolute; z-index: 4; inset-inline-end: 0; top: calc(100% + .4rem); width: max-content; max-width: min(19rem, 85vw); padding: .65rem; border: 1px solid var(--line); border-radius: .35rem; background: var(--surface); color: var(--text); font-size: .9rem; }
.account-popover button { width: 100%; justify-content: center; }
</style>
