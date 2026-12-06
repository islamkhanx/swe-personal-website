const OUTPUT_RATE = 16000
const MAX_SECONDS = 90

function wave(chunks, inputRate, total) {
  const source = new Float32Array(total)
  let offset = 0
  for (const chunk of chunks) { source.set(chunk, offset); offset += chunk.length }
  const ratio = inputRate / OUTPUT_RATE
  const count = Math.min(Math.floor(total / ratio), MAX_SECONDS * OUTPUT_RATE)
  const bytes = new ArrayBuffer(44 + count * 2)
  const header = new DataView(bytes)
  const string = (pos, value) => [...value].forEach((c, i) => header.setUint8(pos + i, c.charCodeAt(0)))
  string(0, 'RIFF'); header.setUint32(4, bytes.byteLength - 8, true); string(8, 'WAVE')
  string(12, 'fmt '); header.setUint32(16, 16, true); header.setUint16(20, 1, true)
  header.setUint16(22, 1, true); header.setUint32(24, OUTPUT_RATE, true)
  header.setUint32(28, OUTPUT_RATE * 2, true); header.setUint16(32, 2, true)
  header.setUint16(34, 16, true); string(36, 'data'); header.setUint32(40, count * 2, true)
  for (let i = 0; i < count; i++) {
    const start = Math.floor(i * ratio)
    const end = Math.min(total, Math.max(start + 1, Math.floor((i + 1) * ratio)))
    let sum = 0
    for (let j = start; j < end; j++) sum += source[j]
    header.setInt16(44 + 2 * i, Math.round(Math.max(-1, Math.min(1, sum / (end - start))) * 32767), true)
  }
  return new Blob([bytes], { type: 'audio/wav' })
}

export async function openMicrophone({ signal, onLevel, onEnd, onReady, onError }) {
  if (!navigator.mediaDevices?.getUserMedia || !window.AudioContext) {
    throw new Error('unsupported')
  }
  const ctx = new AudioContext()
  let stream, node, source, stopped = false, total = 0, voiced = 0, lastVoice = 0
  const chunks = []
  function stop(submit = false) {
    if (stopped) return
    stopped = true
    signal.removeEventListener('abort', cancel)
    stream?.getTracks().forEach(track => track.stop())
    node?.disconnect()
    source?.disconnect()
    void ctx.close().catch(() => {})
    if (submit) {
      if (voiced >= 0.12) onEnd(wave(chunks, ctx.sampleRate, total))
      else onError('no_speech')
    }
    chunks.length = 0
  }
  const cancel = () => stop()
  signal.addEventListener('abort', cancel, { once: true })
  try {
    await ctx.resume()
    if (signal.aborted) return
    stream = await navigator.mediaDevices.getUserMedia({ audio: { channelCount: 1, echoCancellation: true, noiseSuppression: true } })
    if (stopped) { stream.getTracks().forEach(track => track.stop()); return }
    function acceptSamples(data) {
      if (stopped) return
      chunks.push(data)
      total += data.length
      const seconds = total / ctx.sampleRate
      const rms = Math.sqrt(data.reduce((sum, x) => sum + x * x, 0) / data.length)
      if (rms > 0.012) { voiced += data.length / ctx.sampleRate; lastVoice = seconds }
      onLevel(Math.min(1, rms * 7))
      if ((voiced >= 0.12 && seconds - lastVoice > 1.25) || seconds >= MAX_SECONDS ||
          (voiced < 0.12 && seconds >= 12)) stop(true)
    }
    // Some browsers expose worklets but never finish loading one. Keep their PCM path usable.
    let timer
    try {
      if (!ctx.audioWorklet || !window.AudioWorkletNode) throw new Error('unavailable worklet')
      await Promise.race([
        ctx.audioWorklet.addModule('/voice-assets/capture.js'),
        new Promise((_, reject) => { timer = setTimeout(() => reject(new Error('worklet timeout')), 1500) }),
      ])
      if (stopped) return
      node = new AudioWorkletNode(ctx, 'voice-interview-capture')
      node.port.onmessage = ({ data }) => acceptSamples(data)
    } catch {
      if (stopped) return
      node = ctx.createScriptProcessor(2048, 1, 1)
      node.onaudioprocess = event => acceptSamples(event.inputBuffer.getChannelData(0).slice())
    } finally {
      clearTimeout(timer)
    }
    source = ctx.createMediaStreamSource(stream)
    const mute = ctx.createGain()
    mute.gain.value = 0
    source.connect(node).connect(mute).connect(ctx.destination)
    stream.getAudioTracks()[0].addEventListener('ended', () => {
      if (!stopped) { stop(); onError('mic_lost') }
    })
    onReady()
    return () => stop(true)
  } catch (error) {
    stop()
    if (!signal.aborted) throw new Error(error.name === 'NotAllowedError' ? 'mic_denied' : 'mic_unavailable')
  }
}
