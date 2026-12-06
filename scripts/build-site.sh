#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

# Render supplies its assigned public API hostname as a Blueprint reference.
if [[ -n "${API_HOST:-}" ]]; then
  export VITE_API_ORIGIN="https://${API_HOST}"
fi
if [[ "${RENDER:-}" == "true" ]]; then
  : "${VITE_API_ORIGIN:?Missing API host}" "${VITE_CLERK_PUBLISHABLE_KEY:?Missing public Clerk key}"
fi
export VITE_HOSTED_SPEECH=openai

for feature in personal-info-contact video-generation voice-interview; do
  npm ci --prefix "frontend/$feature" --include=dev --no-audit --no-fund
  npm run --prefix "frontend/$feature" build
done

node scripts/assemble-site.mjs
