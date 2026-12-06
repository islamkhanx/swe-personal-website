import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  build: { assetsDir: 'voice-assets/build' },
  server: { proxy: { '/api/voice': 'http://127.0.0.1:8012' } },
})
