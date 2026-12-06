import { createApp, h, reactive, shallowRef } from 'vue'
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
const model = reactive({ state: 'guest', details: null })
let currentRequest

function cancelDetails() {
  currentRequest?.abort()
  currentRequest = undefined
  model.details = null
  model.state = 'guest'
}

async function readDetails() {
  cancelDetails()
  if (!session.value || !reader) return
  const request = new AbortController()
  currentRequest = request
  model.state = 'loading'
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
  if (next?.id === session.value?.id) return
  session.value = next ?? null
  readDetails()
}

function signin() {
  const returnTo = window.location.href
  auth.value?.openSignIn({ forceRedirectUrl: returnTo, signUpForceRedirectUrl: returnTo })
}

async function signout() {
  cancelDetails()
  try {
    await auth.value.signOut()
    sessionChanged(null)
  } catch {
    model.state = 'error'
  }
}

if (account) createApp({
  render: () => auth.value
    ? h('button', { class: 'account', onClick: session.value ? signout : signin }, session.value ? t.signout : t.signin)
    : h('a', { class: 'account', href: '/' + locale + '/#background-details' }, t.readerPage)
}).mount(account)

if (reader) createApp({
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
  if (!clerk && !key) return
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
  clerk.addListener(({ session }) => sessionChanged(session))
  sessionChanged(clerk.session)
}
connectReader().catch(() => { auth.value = null; sessionChanged(null) })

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
window.addEventListener('pagehide', cancelDetails)
window.addEventListener('pageshow', event => {
  if (event.persisted && auth.value) {
    session.value = auth.value.session ?? null
    readDetails()
  }
})

const sectionLinks = [...document.querySelectorAll('.sidebar a')]
if (sectionLinks.length && 'IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        for (const link of sectionLinks) {
          if (link.hash === '#' + entry.target.id) link.setAttribute('aria-current', 'location')
          else link.removeAttribute('aria-current')
        }
      }
    }
  }, { rootMargin: '0px 0px -55% 0px' })
  sectionLinks.forEach(link => observer.observe(document.querySelector(link.hash)))
}
