import { createSSRApp, h, nextTick, reactive, shallowRef } from 'vue'
import AccountControl from './AccountControl.vue'
import ReaderPanel from './ReaderPanel.vue'
import { copyFor } from './copy.js'
import { apiOrigin } from '../../api-origin.js'
import './style.css'

const locale = document.documentElement.lang
const t = copyFor(locale)
const reader = document.getElementById('profile-reader')
const account = document.getElementById('profile-auth')
const auth = shallowRef(null)
const session = shallowRef(null)
const model = reactive({ state: 'connecting', details: null, accountStatus: 'connecting' })
let currentRequest

function cancelDetails(state = 'guest') {
  currentRequest?.abort()
  currentRequest = undefined
  model.details = null
  model.state = state
}

async function readDetails() {
  cancelDetails(session.value ? 'loading' : 'guest')
  if (!session.value || !reader) return
  const request = new AbortController()
  currentRequest = request
  try {
    const token = await session.value.getToken()
    if (!token || request.signal.aborted) throw new Error('Ended session')
    const response = await fetch(apiOrigin + '/api/profile/' + locale + '/details', {
      headers: { Authorization: 'Bearer ' + token }, cache: 'no-store',
      credentials: 'omit', signal: request.signal
    })
    if (!response.ok) throw new Error('Unavailable')
    const details = await response.json()
    if (request.signal.aborted) return
    model.details = details
    model.state = 'ready'
  } catch {
    if (!request.signal.aborted) model.state = 'error'
  }
}

function sessionChanged(next) {
  if (next?.id === session.value?.id && model.state !== 'connecting') return
  session.value = next ?? null
  readDetails()
}

function signin() {
  const returnTo = window.location.href
  auth.value?.openSignIn({ forceRedirectUrl: returnTo, signUpForceRedirectUrl: returnTo })
}

async function signout() {
  cancelDetails('loading')
  try {
    await auth.value.signOut()
    sessionChanged(null)
  } catch {
    model.state = 'error'
  }
}

if (account) createSSRApp({
  render: () => h(AccountControl, {
    t, status: model.accountStatus, signedIn: Boolean(session.value),
    onSignin: signin, onSignout: signout
  })
}).mount(account)

if (reader) createSSRApp({
  render: () => h(ReaderPanel, {
    t, state: model.state, details: model.details, available: Boolean(auth.value),
    onSignin: signin, onRetry: readDetails
  })
}).mount(reader)

function loadScript(src, key) {
  return new Promise((resolve, reject) => {
    const script = document.createElement('script')
    script.src = src
    script.crossOrigin = 'anonymous'
    if (key) script.dataset.clerkPublishableKey = key
    script.onload = resolve
    script.onerror = reject
    document.head.append(script)
  })
}

async function connectReader() {
  let clerk = window.Clerk
  const key = import.meta.env.VITE_CLERK_PUBLISHABLE_KEY
  if (!clerk && !key) {
    model.accountStatus = 'unavailable'
    model.state = 'unavailable'
    return
  }
  if (!clerk) {
    const domain = atob(key.split('_')[2]).replace(/\$$/, '')
    if (!/^[a-z\d.-]+$/i.test(domain)) throw new Error('Invalid Clerk domain')
    await Promise.all([
      loadScript('https://' + domain + '/npm/@clerk/ui@1/dist/ui.browser.js'),
      loadScript('https://' + domain + '/npm/@clerk/clerk-js@6/dist/clerk.browser.js', key)
    ])
    clerk = window.Clerk
  }
  if (!clerk.loaded) await clerk.load({ ui: { ClerkUI: window.__internal_ClerkUICtor } })
  auth.value = clerk
  model.accountStatus = 'ready'
  clerk.addListener(({ session }) => sessionChanged(session))
  sessionChanged(clerk.session)
}
connectReader().catch(() => {
  auth.value = null
  session.value = null
  model.accountStatus = 'unavailable'
  cancelDetails('unavailable')
})

document.querySelector('.skip')?.addEventListener('click', event => {
  const main = document.getElementById('main-content')
  if (!main) return
  event.preventDefault()
  main.focus({ preventScroll: true })
  main.scrollIntoView()
})

function keepTopic() {
  document.querySelectorAll('nav a[hreflang]').forEach(link => {
    const url = new URL(link.href)
    url.hash = window.location.hash
    link.href = url.href
  })
}
keepTopic()
window.addEventListener('hashchange', keepTopic)
window.addEventListener('pagehide', () => {
  if (reader) reader.hidden = true
  cancelDetails()
})
window.addEventListener('pageshow', async event => {
  if (!event.persisted) return
  if (auth.value) {
    session.value = auth.value.session ?? null
    readDetails()
  } else {
    model.state = model.accountStatus
  }
  if (reader) {
    await nextTick()
    reader.hidden = false
  }
})
