import { test, expect } from '@playwright/test'

test('PC-22 · HTTPS deployed revision, contact and privacy in all three locales', async ({ page, request, baseURL }) => {
  const revision = process.env.PROFILE_EXPECT_REVISION
  expect(process.env.PROFILE_DEPLOY_URL, 'provide the actual release URL').toMatch(/^https:\/\//)
  expect(['localhost', '127.0.0.1', '[::1]']).not.toContain(new URL(baseURL).hostname)
  expect(revision, 'provide the full tested Git commit').toMatch(/^[a-f\d]{40}$/)
  const apiOrigin = process.env.RELEASE_API_ORIGIN || baseURL
  const release = await request.get(new URL('/api/profile/revision', apiOrigin).href)
  expect(release.status()).toBe(200)
  expect((await release.json()).revision).toBe(revision)
  for (const locale of ['kk', 'ru', 'en']) {
    const home = await page.goto(new URL('/' + locale + '/', baseURL).href)
    expect(home.status()).toBe(200)
    await page.locator('header a[href="/' + locale + '/contact"]').click()
    await expect(page.locator('main a[href="https://github.com/islamkhanx"]')).toBeVisible()
    await page.locator('main a[href="/' + locale + '/privacy"]').click()
    await expect(page.locator('html')).toHaveAttribute('lang', locale)
    await expect(page.locator('main h1')).toBeVisible()
  }
  expect((await request.get(new URL('/api/profile/en/details', apiOrigin).href)).status()).toBe(401)
})
