import { reactive } from 'vue'
import { apiOrigin } from '../../api-origin.js'

export function standaloneAuth() {
  const state = reactive({ status: 'loading', user: null })
  let clerk, unlisten
  function script(url, key) {
    return new Promise((resolve, reject) => {
      const tag = document.createElement('script')
      tag.src = url
      tag.crossOrigin = 'anonymous'
      if (key) tag.dataset.clerkPublishableKey = key
      tag.onload = resolve
      tag.onerror = reject
      document.head.append(tag)
    })
  }
  async function load() {
    try {
      if (!window.Clerk?.loaded) {
        let key = import.meta.env.VITE_CLERK_PUBLISHABLE_KEY
        if (!key) {
          const reply = await fetch(apiOrigin + '/api/voice/config')
          key = (await reply.json()).publishable_key
        }
        if (!key) throw new Error('missing configuration')
        const host = atob(key.replace(/^pk_(test|live)_/, '')).replace(/\$$/, '')
        if (!/^[a-z0-9.-]+$/i.test(host)) throw new Error('invalid configuration')
        const cdn = 'https://' + host + '/npm/@clerk/'
        await Promise.all([script(cdn + 'ui@1/dist/ui.browser.js'), script(cdn + 'clerk-js@6/dist/clerk.browser.js', key)])
      }
      clerk = window.Clerk
      if (!clerk.loaded) await clerk.load({ ui: { ClerkUI: window.__internal_ClerkUICtor } })
      const update = () => { state.user = clerk.user?.id || null; state.status = state.user ? 'member' : 'guest' }
      update()
      unlisten = clerk.addListener(update)
    } catch { state.user = null; state.status = 'unavailable' }
  }
  return {
    state, load,
    token: async () => clerk?.session?.getToken() ?? null,
    signIn: () => clerk?.redirectToSignIn({ signInForceRedirectUrl: location.href, signUpForceRedirectUrl: location.href }),
    signOut: () => clerk?.signOut({ redirectUrl: location.pathname }),
    dispose: () => unlisten?.(),
  }
}
