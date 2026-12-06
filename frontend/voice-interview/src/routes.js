export const languages = { en: 'English', kk: 'Қазақша', ru: 'Русский' }
export function matchVoiceRoute(pathname) {
  const match = /^\/(en|kk|ru)\/(projects\/interview|app\/interviews)(?:\/([a-fA-F\d]{8}(?:-[a-fA-F\d]{4}){3}-[a-fA-F\d]{12}))?\/?$/.exec(pathname)
  if (!match || (match[2] === 'projects/interview' && match[3])) return null
  return { locale: match[1], view: match[2] === 'projects/interview' ? 'demo' : match[3] ? 'session' : 'workspace', id: match[3] }
}
export function voicePath(locale, view, id) {
  return '/' + locale + (view === 'demo' ? '/projects/interview' : '/app/interviews' + (id ? '/' + id : ''))
}
