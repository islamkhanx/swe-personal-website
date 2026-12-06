import { reactive } from 'vue'

// The shared shell can pass its already loaded Clerk instance to this adapter.
export function clerkIdentity(clerk) {
  const identity = reactive({
    account: clerk.user?.id || null, ready: true,
    token: () => clerk.session?.getToken(),
    signOut: () => clerk.signOut(),
    signIn: () => clerk.openSignIn({ fallbackRedirectUrl: window.location.href }),
  })
  const dispose = clerk.addListener(({ user }) => { identity.account = user?.id || null })
  return { identity, dispose }
}

function script(src, key) {
  return new Promise((resolve, reject) => {
    const el = document.createElement('script')
    el.src = src
    el.crossOrigin = 'anonymous'
    if (key) el.dataset.clerkPublishableKey = key
    el.onload = resolve
    el.onerror = reject
    document.head.append(el)
  })
}

export async function standaloneIdentity() {
  let clerk = window.Clerk
  if (!clerk) {
    const key = import.meta.env.VITE_CLERK_PUBLISHABLE_KEY
    if (!key) throw new Error('identity_unavailable')
    const domain = atob(key.split('_').pop()).replace(/\$$/, '')
    if (!/^[a-z0-9.-]+$/i.test(domain)) throw new Error('identity_unavailable')
    const origin = 'https://' + domain
    await Promise.all([
      script(origin + '/npm/@clerk/ui@1/dist/ui.browser.js'),
      script(origin + '/npm/@clerk/clerk-js@6/dist/clerk.browser.js', key),
    ])
    clerk = window.Clerk
  }
  if (!clerk.loaded) await clerk.load({ ui: { ClerkUI: window.__internal_ClerkUICtor } })
  return clerkIdentity(clerk)
}
