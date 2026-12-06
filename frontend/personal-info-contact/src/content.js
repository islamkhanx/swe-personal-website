import overview from '../../../content/profile/overview.json'
import education from '../../../content/profile/education.json'
import work from '../../../content/profile/work.json'
import projects from '../../../content/site/projects.json'
import privacy from '../../../content/site/privacy.json'
import contact from '../../../content/site/contact.json'
import { copyFor } from './copy.js'

// This module is used by the static renderer only. Only explicitly selected
// fields reach a page. Editorial metadata and private files do not enter Vite's client graph.
export function publicModel(locale, page) {
  const t = copyFor(locale)
  const local = value => value[locale]
  const published = items => items.filter(item => item.classification === 'public')
  const info = Object.fromEntries(published(overview.items).map(item => [
    item.kind, { title: item.heading && local(item.heading), text: local(item.text) }
  ]))
  const school = published(overview.items).find(item => item.kind === 'school_background')
  info.school_background.milestones = (school.milestones ?? []).map(row => ({
    grade: local(row.grade), text: local(row.text)
  }))
  const date = value => value
    ? new Intl.DateTimeFormat(locale, { month: 'short', year: 'numeric', timeZone: 'UTC' }).format(new Date(value + '-01T00:00:00Z'))
    : local(work.labels.present)
  const org = published(work.employment)[0]
  const training = published(work.training)[0]
  const e = education
  const notice = published(privacy.sections).map(s => ({ title: local(s.title), text: local(s.text) }))
  const projectRoutes = [
    { slug: 'storyboard', app: 'storyboards' },
    { slug: 'interview', app: 'interviews' }
  ]
  const cards = published(projects.projects).map((p, i) => {
    const routes = projectRoutes[i]
    return {
      slug: routes.slug, title: local(p.title), text: local(p.description),
      view: '/' + locale + '/projects/' + routes.slug,
      app: '/' + locale + '/app/' + routes.app,
      scenes: p.demo.scenes?.map((s, j) => ({ title: [t.book, t.reserve, t.collect][j], seconds: s.seconds })),
      question: p.demo.question && local(p.demo.question)
    }
  })
  return {
    locale, page, t, name: 'Islamkhan Serikbayev', location: local(org.location), info, cards,
    sports: overview.items.find(item => item.kind === 'interests').sports.map(sport => ({
      id: sport.id, label: local(sport.label), stat: sport.stat && local(sport.stat)
    })),
    org: org.organization,
    roles: published(org.roles).map(role => ({
      id: role.id, title: role.officialTitle, dates: date(role.startDate) + ' — ' + date(role.endDate),
      summary: local(role.publicSummary)
    })),
    training: { org: training.organization, title: training.officialTitle,
      dates: date(training.startDate) + ' — ' + date(training.endDate), text: local(training.summary),
      courses: local(training.coursework.items), projects: published(training.projects).map(p => local(p.text)),
      note: local(training.evaluationNote.text) },
    workLabels: Object.fromEntries(Object.entries(work.labels).map(([key, val]) => [key, local(val)])),
    edu: {
      name: local(e.institution.name), summary: local(e.institution.text),
      labels: Object.fromEntries(Object.entries(e.labels).map(([key, val]) => [key, local(val)])),
      subjects: published(e.selectedCompletedSubjects).map(s => ({ name: local(s.name) })),
      broader: local(e.broaderCoursework.text),
      trend: local(e.gpaWorkComparison.text),
      joiningTermId: e.gpaWorkComparison.joiningTermId, cumulativeValue: e.cumulativeGpa.value,
      terms: e.semesterGpas.terms.map(term => ({
        id: term.termId, gpa: term.semesterGpa,
        label: local(term.label), value: term.semesterGpa === null ? local(e.labels.unreported)
          : new Intl.NumberFormat(locale, { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(term.semesterGpa)
      }))
    },
    contact: { url: contact.url, title: local(contact.heading), label: local(contact.label), text: local(contact.description) },
    notice
  }
}
