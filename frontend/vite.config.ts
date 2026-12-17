import vue from '@vitejs/plugin-vue'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    // Leitet /api-Anfragen an das FastAPI-Backend weiter
    proxy: {
      '/api': 'http://127.0.0.1:8000',
    },
  },
})
