// Standalone feature hosts use their own origin. Render sets the API origin at build time.
export const apiOrigin = import.meta.env.VITE_API_ORIGIN || ''
