window.runVoiceAudit = async function (tracks) {
  const violations = (await axe.run(document.querySelector('.vi'), {
    runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']},
  })).violations.map(v => v.id + ': ' + v.nodes.map(n => n.target).join(', '))
  const ctx = new AudioContext()
  const durations = []
  try {
    for (const lang of ['en','kk','ru']) {
      for (const turn of [1,2]) {
        const reply = await fetch('/voice-assets/q1-' + lang + '-' + turn + '.mp3')
        const decoded = await ctx.decodeAudioData(await reply.arrayBuffer())
        durations.push(Number(decoded.duration.toFixed(2)))
      }
    }
  } finally { await ctx.close() }
  return JSON.stringify({violations, promptSeconds:durations, trackStates:tracks.map(t=>t.readyState),
                         viewport:innerWidth, scrollWidth:document.documentElement.scrollWidth})
}
