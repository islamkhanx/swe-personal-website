// Run in the browser that opens /_checks/. All traffic stays on the loopback test host.
const frame = document.querySelector('iframe')
const output = document.querySelector('#results')
const doc = () => frame.contentDocument
const find = selector => doc().querySelector(selector)
const all = selector => [...doc().querySelectorAll(selector)]
const check = (ok, message) => { if (!ok) throw new Error(message) }
const locales = ['en', 'ru', 'kk']
const pages = ['', 'projects', 'contact', 'privacy']
const results = []
const viewportMeasurements = {}
const browser = navigator.userAgent
const nextFrame = () => new Promise(resolve => setTimeout(resolve, 20))

async function until(fn, label) {
  const stop = performance.now() + 7000
  while (!fn()) {
    if (performance.now() > stop) throw new Error(label)
    await new Promise(resolve => setTimeout(resolve, 30))
  }
}

function navigation(action) {
  return new Promise((resolve, reject) => {
    const timeout = setTimeout(() => reject(new Error('page load timed out')), 9000)
    frame.onload = () => { clearTimeout(timeout); frame.onload = null; resolve() }
    action()
  })
}
async function go(url) {
  const current = frame.contentWindow.location.href
  const next = new URL(url, location.href)
  if (current.split('#')[0] === next.href.split('#')[0] && new URL(current).hash !== next.hash) {
    frame.contentWindow.location.hash = next.hash
    await until(() => frame.contentWindow.location.hash === next.hash, 'Fragment navigation')
    await nextFrame()
    return
  }
  return navigation(() => { frame.removeAttribute('srcdoc'); frame.src = url })
}
const follow = selector => navigation(() => find(selector).click())
const here = () => frame.contentWindow.location.href

async function test(id, task) {
  try { await task(); results.push({ id, result: 'Pass' }) }
  catch (error) { results.push({ id, result: 'Fail', detail: String(error.message).slice(0, 320) }) }
  output.textContent = results.map(r => [r.id, r.result, r.detail].filter(Boolean).join('  ')).join('\n')
}

await test('PC-01', async () => {
  await go('/')
  check(here().endsWith('/en/') && find('h1').textContent === 'Islamkhan Serikbayev', 'Identity or landing')
  check(all('header nav.primary a').map(a => a.textContent).join('/') === 'Profile/Projects/Contact', 'Main navigation')
  await follow('header a[href="/en/projects"]')
  check(all('main article').length === 2, 'Project directory')
  await follow('header a[href="/en/contact"]')
  check(find('h1').textContent === 'Contact', 'Contact')
})
await test('PC-02', async () => {
  for (const lang of locales) {
    await go('/' + lang + '/')
    const order = all('.hero, #achievements, #background, #interests, #profile-reader, #contact').map(e => e.id || 'hero')
    check(order.join('/') === 'hero/achievements/background/interests/profile-reader/contact', 'Biography section order')
    check(!find('main .project-card, main #projects, main .sidebar'), 'Project showcase or sidebar still on profile')
    await follow('header a[href="/' + lang + '/projects"]')
    const cards = all('article.project-card')
    check(cards.length === 2, 'Expected two projects')
    for (const [i, slug, app] of [[0, 'storyboard', 'storyboards'], [1, 'interview', 'interviews']]) {
      const card = cards[i], title = card.querySelector('h2'), actions = [...card.querySelectorAll('.actions a')]
      check(!!title?.textContent.trim() && card.getAttribute('aria-labelledby') === title.id, 'Card heading')
      check(!!card.querySelector('.project-detail p')?.textContent.trim() && !!card.querySelector('.project-preview'), 'Card grouping')
      check(actions.map(a => a.pathname).join('|') === '/' + lang + '/projects/' + slug + '|/' + lang + '/app/' + app, 'Project destinations')
    }
  }
})
await test('PC-03', async () => {
  await go('/en/#future-plans')
  for (const lang of ['ru', 'kk', 'en']) {
    await follow('nav a[hreflang="' + lang + '"]')
    check(here().endsWith('/' + lang + '/#future-plans'), 'Topic or locale lost')
  }
})
await test('PC-04', async () => {
  for (const lang of locales) {
    await go('/' + lang + '/')
    check(find('#completed-subjects')?.textContent.trim() && find('#school-background')?.textContent.trim(), 'Subjects and school')
    const roles = all('#achievements .career-timeline > li')
    check(roles.length === 5 && roles.every(role => role.querySelector('h4')?.textContent.trim() &&
      role.querySelector('.career-dates')?.textContent.trim() && role.querySelector('p')?.textContent.trim() && !role.querySelector('details')), 'Visible role history')
    check(find('.training').textContent.includes('Avito'), 'Professional training')
  }
})
await test('PC-05', async () => {
  for (const lang of locales) {
    await go('/' + lang + '/contact')
    check(find('main a[rel~=me]').href === 'https://github.com/islamkhanx' && !find('form'), 'Approved contact')
    await follow('main a[href$="/privacy"]')
    check(all('main article section').length === 7 && !!find('main a[href$="/contact"]'), 'Privacy and return')
  }
})
await test('PC-06', async () => {
  for (const width of [320, 768, 1440]) {
    frame.style.width = width + 'px'
    for (const lang of locales) for (const page of pages) {
      await go('/' + lang + '/' + page)
      doc().documentElement.style.fontSize = '120%'
      // Desktop engines may reserve a scrollbar gutter inside a sized iframe.
      const viewport = doc().documentElement
      const probe = doc().createElement('div')
      probe.style.cssText = 'position:absolute;visibility:hidden;width:100px;height:100px;overflow:scroll'
      doc().body.append(probe)
      const gutter = probe.offsetWidth - probe.clientWidth
      probe.remove()
      await until(() => Math.abs(frame.clientWidth - width) < 1 &&
        viewport.clientWidth >= width - gutter - 1 && viewport.clientWidth <= width + 1,
        'Viewport ' + [width, frame.clientWidth, viewport.clientWidth, gutter, lang, page].join('/'))
      viewportMeasurements[width] ??= []
      if (!viewportMeasurements[width].includes(viewport.clientWidth)) viewportMeasurements[width].push(viewport.clientWidth)
      check(viewport.scrollWidth <= viewport.clientWidth + 1, 'Overflow at ' + [width, lang, page].join('/'))
    }
  }
  frame.style.width = '960px'
})
await test('PC-07', async () => {
  await go('/en/contact')
  const skip = find('.skip')
  skip.focus()
  check(doc().activeElement === skip, 'Skip unreachable')
  skip.click()
  check(doc().activeElement === find('main'), 'Skip does not focus main')
})
await test('PC-08', async () => {
  for (const path of ['/en/', '/kk/contact', '/ru/privacy', '/en/projects']) {
    await go(path)
    const s = doc().createElement('script')
    const loaded = new Promise((resolve, reject) => { s.onload = resolve; s.onerror = reject })
    s.src = '/_checks/axe.js'; doc().head.append(s); await loaded
    const scan = await frame.contentWindow.axe.run(doc(), { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] })
    check(!scan.violations.length, path + ' ' + JSON.stringify(scan.violations.map(v => [v.id, v.nodes[0].target])))
  }
})
await test('PC-09', async () => {
  const titles = new Set()
  for (const lang of locales) for (const page of pages) {
    await go('/' + lang + '/' + page)
    check(find('html').lang === lang && all('h1').length === 1 && all('head link[hreflang]').length === 3, 'Language/heading/alternates')
    check(find('meta[name=description]').content && doc().title.includes('Islamkhan Serikbayev'), 'Metadata')
    titles.add(doc().title)
  }
  check(titles.size === 12, 'Duplicate titles')
})
await test('PC-10', async () => {
  check((await fetch('/kk/missing-page')).status === 404, 'Expected 404')
  await go('/kk/missing-page')
  check(find('h1').textContent === 'Бет табылмады', 'Localized missing page')
  await follow('main a[href="/kk/"]'); check(!!find('#background'), 'Recover to profile')
})
await test('PC-11', async () => {
  frame.setAttribute('sandbox', 'allow-same-origin')
  try {
    await go('/ru/'); check(find('h1').textContent === 'Islamkhan Serikbayev' && !!find('#interests'), 'Static profile')
    await follow('header a[href="/ru/contact"]'); await follow('main a[href="/ru/privacy"]')
    check(find('html').lang === 'ru' && !!find('main h1'), 'No-script public navigation')
  } finally { frame.removeAttribute('sandbox') }
})
await test('PC-12', async () => {
  await go('/en/#background-details')
  check(!!find('#background-details') && !doc().body.textContent.includes('PRIVATE_FIXTURE_'), 'Guest details')
  const result = await fetch('/api/profile/en/details')
  check(result.status === 401 && result.headers.get('cache-control').includes('no-store'), 'Guest HTTP denial')
})
await test('PC-20', async () => {
  for (const lang of locales) {
    await go('/' + lang + '/')
    const chart = find('#academic-record svg[role="img"]')
    check(chart?.getBoundingClientRect().height > 0 && !find('#academic-record img'), 'Visible native chart')
    const names = (chart.getAttribute('aria-labelledby') || '').split(/\s+/).filter(Boolean)
    check(chart.getAttribute('aria-label')?.trim() || names.some(id => doc().getElementById(id)?.textContent.trim()), 'Chart has an accessible name')
    check(all('#academic-record, #completed-subjects, #school-background').map(n => n.id).join('/') ===
      'academic-record/completed-subjects/school-background', 'Education order')
    find('#semester-data summary').click()
    const rows = all('#semester-data tbody tr')
    check(rows.length === 11 && rows[0].getBoundingClientRect().height > 0 && rows.at(-1).lastElementChild.textContent.trim(), 'Equivalent HTML table')
    check(find('#pp2-story').textContent.includes('PP2'), 'PP2 anecdote')
  }
})
await test('PC-21', async () => {
  await go('/en/')
  const sports = all('#interests .sport-card h3').map(h => h.textContent.trim().toLowerCase())
  check(sports.join('/') === 'running/swimming', 'Two separately named sport cards')
  await go('/en/contact'); check(find('main a[rel~=me]').href === 'https://github.com/islamkhanx', 'Contact URL')
})

async function readerFixture(mode, path = '/en/') {
  const html = await (await fetch(path)).text()
  const init = function (mode) {
    let listener, attempts = 0
    const session = { id: 'fixture', getToken: async () => 'browser-fixture' }
    window.Clerk = { loaded: mode !== 'delayed', session,
      async load() { await new Promise(resolve => { window.resolveIdentity = resolve }); this.loaded = true },
      addListener(fn) { listener = fn; fn({ session }) },
      async signOut() { this.session = null; listener({ session: null }) } }
    const original = window.fetch.bind(window)
    window.fetch = async (url, options) => {
      if (!String(url).endsWith('/api/profile/en/details')) return original(url, options)
      if (options.headers.Authorization !== 'Bearer browser-fixture') throw Error('Missing token')
      if (mode === 'retry' && ++attempts === 1) return new Response('{}', { status: 503 })
      if (mode === 'late') await new Promise(resolve => { window.releaseFixture = resolve })
      return Response.json({ background: 'PRIVATE_FIXTURE_bg', futurePlans: 'PRIVATE_FIXTURE_plans',
        goals: ['PRIVATE_FIXTURE_goal'], work: [{ id: 'role', title: 'Reader role', highlights: ['PRIVATE_FIXTURE_work'] }] })
    }
  }
  const boot = '<base href="/en/"><script>(' + init.toString() + ')(' + JSON.stringify(mode) + ')</script>'
  await navigation(() => { frame.srcdoc = html.replace('<head>', '<head>' + boot) })
}
await test('PC-23', async () => {
  await readerFixture('retry')
  await until(() => !!find('#profile-reader button'), 'Retry button')
  check(find('#profile-reader button').textContent === 'Try again', 'Localized retry')
  find('#profile-reader button').click()
  await until(() => find('#background-details').textContent.includes('PRIVATE_FIXTURE_bg'), 'Private background')
  check(['PRIVATE_FIXTURE_plans', 'PRIVATE_FIXTURE_goal', 'PRIVATE_FIXTURE_work'].every(value => find('#profile-reader').textContent.includes(value)), 'Member content')
  find('#profile-auth summary').click()
  find('#profile-auth button').click()
  await until(() => !find('#profile-reader').textContent.includes('PRIVATE_FIXTURE'), 'Sign-out cleanup')
})
await test('PC-24', async () => {
  await readerFixture('late')
  await until(() => !!frame.contentWindow.releaseFixture, 'Request started')
  find('#profile-auth summary').click()
  find('#profile-auth button').click()
  frame.contentWindow.releaseFixture()
  await nextFrame(); await nextFrame()
  check(find('#profile-reader').textContent.includes('Sign in') && !find('#profile-reader').textContent.includes('PRIVATE_FIXTURE'), 'Late private text after sign-out')
})
await test('PC-28', async () => {
  for (const path of ['/en/', '/en/projects', '/en/contact']) {
    await readerFixture('delayed', path)
    await until(() => !!frame.contentWindow.resolveIdentity, 'Waiting for identity')
    const summary = find('#profile-auth summary')
    check(summary?.textContent.trim() === 'Account', 'Pending header changed on ' + path)
    frame.contentWindow.resolveIdentity()
    summary.click()
    await until(() => find('#profile-auth button')?.textContent.trim() === 'Sign out', 'Member account action')
    check(find('#profile-auth summary').textContent.trim() === 'Account', 'Resolved header changed on ' + path)
  }
})
const summary = { browser, completed: new Date().toISOString(), viewportMeasurements, results }
await fetch('/_checks/report', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(summary) })
output.textContent += '\nComplete · ' + results.filter(r => r.result === 'Pass').length + '/' + results.length
