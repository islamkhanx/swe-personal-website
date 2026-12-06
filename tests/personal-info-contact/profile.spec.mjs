import { test, expect } from '@playwright/test'
import AxeBuilder from '@axe-core/playwright'
import { readFileSync } from 'node:fs'

const source = file => JSON.parse(readFileSync(new URL('../../content/' + file, import.meta.url)))
const overview = source('profile/overview.json')
const education = source('profile/education.json')
const work = source('profile/work.json')
const projects = source('site/projects.json').projects
const locales = ['kk', 'ru', 'en']

test('PC-01 · landing, identity and primary navigation', async ({ page }) => {
  await page.goto('/')
  await expect(page).toHaveURL(/\/en\/$/)
  await expect(page.getByRole('heading', { level: 1 })).toHaveText(/Islamkhan Serikbayev/i)
  const nav = page.getByRole('navigation', { name: 'Main navigation' })
  await expect(nav.getByRole('link')).toHaveText(['Profile', 'Projects', 'Contact'])
  await nav.getByRole('link', { name: 'Projects' }).click()
  await expect(page).toHaveURL(/\/en\/projects\/?$/)
  await expect(page.locator('main article')).toHaveCount(2)
  await page.getByRole('navigation', { name: 'Main navigation' }).getByRole('link', { name: 'Contact' }).click()
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Contact')
})

test('PC-02 · both modules precede background with separate demo and app routes', async ({ page }) => {
  await page.goto('/en/')
  const ids = await page.locator('main section[id]').evaluateAll(nodes => nodes.map(node => node.id))
  expect(ids.indexOf('projects')).toBeGreaterThanOrEqual(0)
  expect(ids.indexOf('background')).toBeGreaterThan(ids.indexOf('projects'))
  for (const [i, path, application] of [[0, 'storyboard', 'storyboards'], [1, 'interview', 'interviews']]) {
    const card = page.locator('#projects article').nth(i)
    await expect(card.getByRole('heading')).toContainText(projects[i].title.en)
    await expect(card.getByRole('link', { name: 'View project' })).toHaveAttribute('href', new RegExp('/en/projects/' + path + '/?$'))
    await expect(card.getByRole('link', { name: 'Open app' })).toHaveAttribute('href', new RegExp('/en/app/' + application + '/?$'))
  }
})

test('PC-03 · language switch keeps the current section and contact/privacy page', async ({ page }) => {
  await page.goto('/en/#future-plans')
  for (const target of ['ru', 'kk', 'en']) {
    await page.locator('nav a[hreflang="' + target + '"]').click()
    await expect(page).toHaveURL(new RegExp('/' + target + '/#future-plans$'))
    await expect(page.locator('html')).toHaveAttribute('lang', target)
    await expect(page.locator('#future-plans')).toBeInViewport()
  }
  for (const path of ['contact', 'privacy']) {
    await page.goto('/en/' + path)
    await page.locator('nav a[hreflang="kk"]').click()
    await expect(page).toHaveURL(new RegExp('/kk/' + path + '/?$'))
  }
})

test('PC-04 · profile facts and coursework match the authored copy in every language', async ({ page }) => {
  for (const locale of locales) {
    await page.goto('/' + locale + '/')
    const main = page.locator('main')
    for (const item of overview.items.filter(item => item.classification === 'public')) {
      if (item.kind === 'future_plans') {
        for (const goal of item.goals) await expect(main).toContainText(goal.text[locale])
      } else if (item.text) await expect(main).toContainText(item.text[locale])
    }
    for (const subject of education.selectedCompletedSubjects) await expect(main).toContainText(subject.name[locale])
    await expect(main).toContainText(education.broaderCoursework.text[locale])
    for (const role of work.employment[0].roles) {
      await expect(main).toContainText(role.officialTitle)
      for (const fact of role.highlights) await expect(main).toContainText(fact.text[locale])
    }
    await expect(main).toContainText(work.training[0].evaluationNote.text[locale])
  }
})

test('PC-05 · public contact destination and privacy are reachable in all locales', async ({ page }) => {
  const route = source('site/contact.json')
  for (const locale of locales) {
    await page.goto('/' + locale + '/contact')
    await expect(page.locator('main h1')).toHaveText(route.heading[locale])
    if (route.url) await expect(page.locator('main a').filter({ hasText: route.label[locale] })).toHaveAttribute('href', route.url)
    else await expect(page.locator('main')).toContainText(route.unavailable[locale])
    await expect(page.locator('form, main input, main textarea')).toHaveCount(0)
    await page.locator('main a[href="/' + locale + '/privacy"]').click()
    await expect(page.locator('main')).toContainText(source('site/privacy.json').sections[1].text[locale])
    await expect(page.locator('main a[href="/' + locale + '/contact"]')).toBeVisible()
  }
})

test('PC-06 · small screens and larger text retain content and usable links', async ({ page }) => {
  for (const locale of locales) {
    for (const width of [320, 768]) {
      await page.setViewportSize({ width, height: 780 })
      for (const path of ['', 'contact', 'privacy', 'projects']) {
        await page.goto('/' + locale + '/' + path)
        await page.addStyleTag({ content: 'html { font-size: 120% !important; }' })
        const sizes = await page.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth])
        expect(sizes[0], locale + '/' + path + ' overflows at ' + width).toBeLessThanOrEqual(sizes[1] + 1)
        await expect(page.locator('main h1')).toBeVisible()
        await expect(page.locator('header a[href="/' + locale + '/contact"]')).toBeVisible()
      }
    }
  }
})

test('PC-07 · keyboard skip link moves focus to main with visible focus', async ({ page }) => {
  await page.goto('/en/contact')
  await page.keyboard.press('Tab')
  const skip = page.getByRole('link', { name: 'Skip to content' })
  await expect(skip).toBeFocused()
  expect(await skip.evaluate(el => getComputedStyle(el).outlineStyle)).not.toBe('none')
  await page.keyboard.press('Enter')
  await expect(page.locator('main')).toBeFocused()
  await page.keyboard.press('Tab')
  expect(await page.evaluate(() => document.activeElement.tagName)).toBe('A')
})

test('PC-08 · WCAG A/AA automated checks on each public page', async ({ page }) => {
  for (const path of ['/en/', '/kk/contact', '/ru/privacy', '/en/projects']) {
    await page.goto(path)
    const scan = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze()
    expect(scan.violations.map(finding => ({ id: finding.id, nodes: finding.nodes.map(n => n.target) })), path).toEqual([])
  }
})

test('PC-09 · localized document metadata, headings and language alternatives', async ({ page }) => {
  const titles = new Set()
  for (const locale of locales) {
    for (const path of ['', 'projects', 'contact', 'privacy']) {
      await page.goto('/' + locale + '/' + path)
      await expect(page.locator('html')).toHaveAttribute('lang', locale)
      await expect(page.locator('h1')).toHaveCount(1)
      expect(await page.title()).toContain('Islamkhan Serikbayev')
      expect(await page.locator('meta[name=description]').getAttribute('content')).toBeTruthy()
      await expect(page.locator('head link[rel=alternate][hreflang]')).toHaveCount(3)
      titles.add(await page.title())
    }
  }
  expect(titles.size).toBe(12)
})

test('PC-10 · unknown routes have HTTP 404 and a localized recovery link', async ({ page }) => {
  const response = await page.goto('/kk/missing-page')
  expect(response.status()).toBe(404)
  await expect(page.locator('html')).toHaveAttribute('lang', 'kk')
  await page.locator('main a[href="/kk/"]').click()
  await expect(page.locator('html')).toHaveAttribute('lang', 'kk')
  await expect(page.locator('#background')).toBeVisible()
})

test('PC-11 · the public journey survives JavaScript being unavailable', async ({ browser, baseURL }) => {
  const context = await browser.newContext({ javaScriptEnabled: false, baseURL })
  const page = await context.newPage()
  await page.goto('/ru/')
  await expect(page.locator('main')).toContainText(overview.items[0].text.ru)
  await page.locator('header a[href="/ru/contact"]').click()
  await page.locator('main a[href="/ru/privacy"]').click()
  await expect(page.locator('main h1')).toBeVisible()
  await context.close()
})

test('PC-12 · guest pages contain no private material and private API denies guest', async ({ page, request }) => {
  const calls = []
  page.on('request', req => { if (req.url().includes('/api/profile/') && req.url().endsWith('/details')) calls.push(req.url()) })
  await page.goto('/en/#background-details')
  await expect(page.locator('#background-details')).toBeVisible()
  expect(calls).toEqual([])
  const result = await request.get('/api/profile/en/details')
  expect(result.status()).toBe(401)
  expect(result.headers()['cache-control']).toContain('no-store')
  await expect(page.locator('main')).not.toContainText('PRIVATE_FIXTURE_')
})

test('PC-20 · published education chart, data and source qualifications match', async ({ page }) => {
  for (const locale of locales) {
    await page.goto('/' + locale + '/')
    const details = page.locator('#academic-record')
    await details.locator('summary').click()
    const chart = details.getByRole('img', { name: education.chart.alt[locale] })
    await expect(chart).toBeVisible()
    expect(await chart.evaluate(img => img.complete && img.naturalWidth > 0)).toBeTruthy()
    await expect(details.locator('tbody tr')).toHaveCount(education.semesterGpas.terms.length)
    await expect(details.locator('tbody tr').last()).toContainText(education.labels.unreported[locale])
    await expect(details).toContainText(education.gpaWorkComparison.interpretation[locale])
    await expect(details).toContainText(education.cumulativeGpa.note[locale])
    await expect(details).toContainText(education.pp2Anecdote.text[locale])
  }
})

test('PC-21 · approved contact, interests and section links match the owner decision', async ({ page }) => {
  await page.goto('/en/')
  await expect(page.locator('#interests')).toContainText(/running/i)
  await expect(page.locator('#interests')).toContainText(/swimming/i)
  await expect(page.locator('main')).not.toContainText(/3D printing/i)
  const links = await page.locator('main a[href^="#"]').evaluateAll(nodes => nodes.map(n => n.hash))
  expect(links.length).toBeGreaterThan(2)
  for (const hash of links) await expect(page.locator(hash)).toHaveCount(1)
  await page.goto('/en/contact')
  await expect(page.locator('main a[href="https://github.com/islamkhanx"]')).toBeVisible()
})

// Replace only the browser identity provider and network for these UI-state tests.
// The Python suite exercises the real token validator separately.
async function installReader(page) {
  await page.addInitScript(() => {
    const session = { id: 'sess_browser_fixture', getToken: async () => 'ui-fixture' }
    let listener
    window.Clerk = {
      loaded: true, session,
      addListener(fn) { listener = fn; fn({ session: this.session }); return () => {} },
      async signOut() { this.session = null; listener?.({ session: null }) }
    }
  })
}

test('PC-23 · reader error can retry and private text clears on sign-out', async ({ page }) => {
  await installReader(page)
  let attempts = 0
  await page.route('**/api/profile/en/details', async route => {
    expect(route.request().headers().authorization).toBe('Bearer ui-fixture')
    attempts++
    await route.fulfill(attempts === 1 ? { status: 503, body: '{}' } : {
      json: { background: 'PRIVATE_FIXTURE_demo', futurePlans: 'PRIVATE_PLANS_demo' }
    })
  })
  await page.goto('/en/#background-details')
  await page.getByRole('button', { name: 'Try again' }).click()
  await expect(page.locator('#background-details')).toContainText('PRIVATE_FIXTURE_demo')
  await expect(page.locator('#future-plans-details')).toContainText('PRIVATE_PLANS_demo')
  await page.getByRole('button', { name: 'Sign out' }).click()
  await expect(page.locator('body')).not.toContainText('PRIVATE_FIXTURE_demo')
  await expect(page.locator('body')).not.toContainText('PRIVATE_PLANS_demo')
})

test('PC-24 · late protected responses cannot restore signed-out content', async ({ page }) => {
  await installReader(page)
  let release
  const gate = new Promise(resolve => { release = resolve })
  await page.route('**/api/profile/en/details', async route => {
    await gate
    await route.fulfill({ json: { background: 'LATE_PRIVATE_FIXTURE', futurePlans: 'late plans' } }).catch(() => {})
  })
  const started = page.waitForRequest('**/api/profile/en/details')
  await page.goto('/ru/contact')
  await page.goto('/en/')
  await started
  await page.getByRole('button', { name: 'Sign out' }).click()
  release()
  await expect(page.locator('#background-details')).toContainText(/sign in/i)
  await expect(page.locator('body')).not.toContainText('LATE_PRIVATE_FIXTURE')
})
