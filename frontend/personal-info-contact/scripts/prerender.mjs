import { copyFile, mkdir, readFile, writeFile } from 'node:fs/promises'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { render } from '../.ssr/render.js'

const feature = fileURLToPath(new URL('../', import.meta.url))
const dist = path.join(feature, 'dist')
const root = path.resolve(feature, '../..')
const layout = await readFile(path.join(dist, 'index.html'), 'utf8')
const locales = ['kk', 'ru', 'en']
const pages = ['home', 'projects', 'contact', 'privacy', '404', 'unavailable']
const escape = value => value.replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
const url = (locale, page) => '/' + locale + '/' + (page === 'home' ? '' : page)

for (const locale of locales) {
  for (const page of pages) {
    const { title, description, html } = await render(locale, page)
    const head = [
      '<title>' + escape(title) + '</title>',
      '<meta name="description" content="' + escape(description) + '">',
      ...locales.map(code => '<link rel="alternate" hreflang="' + code + '" href="' + url(code, page) + '">')
    ]
    const folder = path.join(dist, locale, page === 'home' ? '' : page)
    await mkdir(folder, { recursive: true })
    await writeFile(path.join(folder, 'index.html'), layout.replace('lang="en"', 'lang="' + locale + '"')
      .replace('<!--profile-head-->', () => head.join('\n'))
      .replace('<!--profile-page-->', () => html))
  }
}
const edu = JSON.parse(await readFile(path.join(root, 'content/profile/education.json'), 'utf8'))
for (const chart of Object.values(edu.chart.png)) {
  await copyFile(path.join(root, chart), path.join(dist, '_profile', path.basename(chart)))
}
await copyFile(path.join(feature, 'node_modules/vue/LICENSE'), path.join(dist, '_profile/vue-license.txt'))
await copyFile(path.join(feature, 'node_modules/vite/LICENSE.md'), path.join(dist, '_profile/vite-license.txt'))
await writeFile(path.join(dist, 'index.html'), '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/en/"><title>Islamkhan Serikbayev</title></head><body><a href="/en/">English</a> · <a href="/kk/">Қазақша</a> · <a href="/ru/">Русский</a></body></html>')
console.log('Pre-rendered 12 public pages and 6 localized error pages.')
