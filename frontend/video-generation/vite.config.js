import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  build: { assetsDir: 'video-assets' },
  server: { proxy: { '/api/video': 'http://127.0.0.1:8711' } },
})
