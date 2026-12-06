import { defineConfig } from '@playwright/test'
import { fileURLToPath } from 'node:url'

const root = fileURLToPath(new URL('../../', import.meta.url))
const local = 'http://127.0.0.1:8427'
const remote = process.env.PROFILE_DEPLOY_URL

export default defineConfig({
  testDir: '.',
  testMatch: '*.spec.mjs',
  timeout: 30_000,
  expect: { timeout: 6_000 },
  workers: 3,
  retries: 0,
  reporter: 'list',
  use: { baseURL: remote || local, viewport: { width: 1440, height: 960 } },
  projects: ['chromium', 'firefox', 'webkit'].map(browserName => ({
    name: browserName, use: { browserName }
  })),
  webServer: remote ? undefined : {
    command: 'backend/personal_info_contact/.venv/bin/python -m uvicorn backend.personal_info_contact.app:app --host 127.0.0.1 --port 8427',
    cwd: root, url: local + '/en/contact', timeout: 30_000,
    reuseExistingServer: false
  }
})
