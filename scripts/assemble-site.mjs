import { cp, mkdir, readFile, rm, writeFile } from 'node:fs/promises'

// Only the three completed public builds enter Render's publish directory.
const output = 'dist/site'
await rm(output, { recursive: true, force: true })
await mkdir(output, { recursive: true })
await cp('frontend/personal-info-contact/dist', output, { recursive: true })
await cp(output + '/en/404/index.html', output + '/404.html')
for (const [feature, assets, demo, workspace] of [
  ['video-generation', 'video-assets', 'storyboard', 'storyboards'],
  ['voice-interview', 'voice-assets', 'interview', 'interviews'],
]) {
  const source = 'frontend/' + feature + '/dist/'
  await cp(source + assets, output + '/' + assets, { recursive: true })
  const entry = await readFile(source + 'index.html', 'utf8')
  for (const locale of ['en', 'kk', 'ru']) {
    for (const route of ['projects/' + demo, 'app/' + workspace]) {
      const folder = output + '/' + locale + '/' + route
      await mkdir(folder, { recursive: true })
      await writeFile(folder + '/index.html', entry.replace('lang="en"', 'lang="' + locale + '"'))
    }
  }
}
await writeFile(output + '/release.json', JSON.stringify({
  revision: process.env.RENDER_GIT_COMMIT || null,
  apiOrigin: process.env.VITE_API_ORIGIN || '',
}) + '\n')
