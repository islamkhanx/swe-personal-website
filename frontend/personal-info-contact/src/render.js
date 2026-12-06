import { createSSRApp } from 'vue'
import { renderToString } from '@vue/server-renderer'
import Page from './Page.vue'
import { publicModel } from './content.js'

export async function render(locale, page) {
  const model = publicModel(locale, page)
  const title = { home: model.t.profile, projects: model.t.projects, contact: model.t.contact,
    privacy: model.t.privacy, unavailable: model.t.serviceOffline, '404': model.t.missing }[page] + ' · ' + model.name
  const description = { home: model.t.publicDesc, projects: model.t.projectsDesc, contact: model.contact.text,
    privacy: model.t.noticeDesc, unavailable: model.t.serviceOfflineCopy, '404': model.t.missingCopy }[page]
  const html = await renderToString(createSSRApp(Page, { m: model }))
  return { title, description, html }
}
