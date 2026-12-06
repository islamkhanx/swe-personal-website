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
  await go('/en/')
  const sections = all('main section[id]').map(e => e.id)
  check(sections.indexOf('projects') < sections.indexOf('background'), 'Work order')
  const links = all('#projects .actions a').map(a => new URL(a.href).pathname)
  check(links.join('|') === '/en/projects/storyboard|/en/app/storyboards|/en/projects/interview|/en/app/interviews', 'Feature handoff')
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
    check(all('#background .subject-list li').length === 3 && all('.role').length === 5, 'Subjects or employment')
    check(all('#future-plans .goal-list li').length === 3 && find('#interests').textContent.trim(), 'Activities and goals')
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
    const record = find('#academic-record')
    record.open = true; record.scrollIntoView()
    const image = record.querySelector('img')
    await until(() => image.naturalWidth === 2550, 'Chart load')
    check(image.alt.length > 150 && record.querySelectorAll('tbody tr').length === 11 && record.textContent.includes('PP2'), 'Accessible chart and table')
  }
})
await test('PC-21', async () => {
  await go('/en/')
  check(/running and swimming/i.test(find('#interests').textContent), 'Public interests')
  check(all('.sidebar a').every(a => doc().getElementById(a.hash.slice(1))), 'Broken section link')
  await go('/en/contact'); check(find('main a[rel~=me]').href === 'https://github.com/islamkhanx', 'Contact URL')
})

async function readerFixture(mode) {
  const html = await (await fetch('/en/')).text()
  const init = function (mode) {
    let listener, attempts = 0
    const session = { id: 'fixture', getToken: async () => 'browser-fixture' }
    window.Clerk = { loaded: true, session, addListener(fn) { listener = fn; fn({ session }) },
      async signOut() { this.session = null; listener({ session: null }) } }
    const original = window.fetch.bind(window)
    window.fetch = async (url, options) => {
      if (url !== '/api/profile/en/details') return original(url, options)
      if (options.headers.Authorization !== 'Bearer browser-fixture') throw Error('Missing token')
      if (mode === 'retry' && ++attempts === 1) return new Response('{}', { status: 503 })
      if (mode === 'late') await new Promise(resolve => { window.releaseFixture = resolve })
      return Response.json({ background: 'PRIVATE_FIXTURE_bg', futurePlans: 'PRIVATE_FIXTURE_plans' })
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
  check(find('#future-plans-details').textContent.includes('PRIVATE_FIXTURE_plans'), 'Private plans')
  find('#profile-auth button').click()
  await until(() => !find('#profile-reader').textContent.includes('PRIVATE_FIXTURE'), 'Sign-out cleanup')
})
await test('PC-24', async () => {
  await readerFixture('late')
  await until(() => !!frame.contentWindow.releaseFixture, 'Request started')
  find('#profile-auth button').click()
  frame.contentWindow.releaseFixture()
  await nextFrame(); await nextFrame()
  check(find('#background-details').textContent.includes('Sign in') && !find('#profile-reader').textContent.includes('PRIVATE_FIXTURE'), 'Late private text after sign-out')
})
const summary = { browser, completed: new Date().toISOString(), viewportMeasurements, results }
await fetch('/_checks/report', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(summary) })
output.textContent += '\nComplete · ' + results.filter(r => r.result === 'Pass').length + '/' + results.length
