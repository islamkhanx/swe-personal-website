import { apiOrigin } from '../../api-origin.js'

export function voiceApi(auth) {
  return async function request(path = '', options = {}) {
    let token
    try { token = await auth.token() } catch { throw new Error('service_unavailable') }
    if (!token) throw new Error('sign_in')
    let response
    try {
      response = await fetch(apiOrigin + '/api/voice/interviews' + path, {
        ...options, cache: 'no-store',
        headers: { ...options.headers, Authorization: 'Bearer ' + token },
      })
    } catch { throw new Error('offline') }
    const data = await response.json().catch(() => ({}))
    if (!response.ok) throw new Error(typeof data.detail === 'string' ? data.detail : 'service_unavailable')
    return data
  }
}
