import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  base: './',
  plugins: [react(), tailwindcss()],
  build: {
    target: 'es2022',
    // Le moteur React peut rester en cache quand seule l’édition change.
    rollupOptions: { output: { manualChunks: { react: ['react', 'react-dom/client'] } } },
  },
})
