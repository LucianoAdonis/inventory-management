import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    // VITE_PORT lets a second checkout run alongside the default dev server
    port: Number(process.env.VITE_PORT) || 3000
  }
})
