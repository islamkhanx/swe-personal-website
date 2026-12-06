import assert from 'node:assert/strict'
import { test } from 'node:test'
import { copy } from '../../frontend/voice-interview/src/copy.js'
import { languages, matchVoiceRoute, voicePath } from '../../frontend/voice-interview/src/routes.js'

test('VI-16 all feedback, errors and UI labels have nonempty translations', () => {
  for (const locale of Object.keys(languages)) {
    assert.deepEqual(Object.keys(copy[locale]).sort(), Object.keys(copy.en).sort())
    assert.ok(Object.values(copy[locale]).every(text => typeof text === 'string' && text.trim()))
  }
})

test('VI-17 canonical links round-trip and other feature routes fall through', () => {
  for (const locale of Object.keys(languages)) {
    for (const view of ['demo', 'workspace', 'session']) {
      const id = view === 'session' ? '1762a501-2c25-4711-9cee-fbd137c77f95' : undefined
      assert.deepEqual(matchVoiceRoute(voicePath(locale, view, id)), { locale, view, id })
    }
  }
  for (const path of ['/EN/app/interviews', '/en/app/interviews/new', '/en/projects/storyboard', '/en/profile']) {
    assert.equal(matchVoiceRoute(path), null)
  }
})
