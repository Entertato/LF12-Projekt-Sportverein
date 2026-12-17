import vue from '@vitejs/plugin-vue'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    fs: {
      // testdaten/ liegt im Projektroot, außerhalb des Frontend-Ordners
      allow: ['.', '../../testdaten'],
    },
  },
})
