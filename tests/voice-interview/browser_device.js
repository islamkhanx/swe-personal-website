// Installed only by the loopback QA host. The normal build contains no fixtures.
window.Clerk = {
  loaded: true, user: { id: 'synthetic-browser' }, session: { getToken: async () => __QA_TOKEN__ },
  addListener: () => () => {},
}
const clips = __QA_RECORDINGS__
let calls = 0
const tracks = []
navigator.mediaDevices.getUserMedia = async () => {
  if (new URLSearchParams(location.search).has('denied')) throw new DOMException('Test denial', 'NotAllowedError')
  const ctx = new AudioContext()
  await ctx.resume()
  const source = ctx.createBufferSource()
  const bytes = Uint8Array.from(atob(clips[calls++ % clips.length]), x => x.charCodeAt(0))
  source.buffer = await ctx.decodeAudioData(bytes.buffer)
  const dest = ctx.createMediaStreamDestination()
  source.connect(dest)
  const ready = new MutationObserver(() => {
    if (document.querySelector('.vi-meter')) { ready.disconnect(); source.start(ctx.currentTime + .2) }
  })
  ready.observe(document, {subtree:true, childList:true})
  tracks.push(...dest.stream.getTracks())
  source.onended = () => setTimeout(() => ctx.close(), 2500)
  return dest.stream
}
window.addEventListener('DOMContentLoaded', () => {
  const bar = document.createElement('aside')
  bar.setAttribute('aria-label', 'QA controls')
  bar.style.cssText = 'background:white;color:black;padding:12px;font:15px system-ui'
  const button = document.createElement('button')
  button.textContent = 'Run local accessibility and audio checks'
  const output = document.createElement('output')
  output.style.cssText = 'display:block;white-space:pre-wrap'
  output.id = 'qa-result'
  button.onclick = async () => {
    for (const src of ['/fixture/axe.js', '/fixture/audit.js']) {
      const script = document.createElement('script')
      script.src = src
      await new Promise((resolve, reject) => { script.onload = resolve; script.onerror = reject; document.head.append(script) })
    }
    output.textContent = await window.runVoiceAudit(tracks)
  }
  bar.append(button, output)
  document.body.append(bar)
})
