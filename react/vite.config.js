import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Build 100 % statique et autonome : un seul bundle JS inline-able, base relative './'
// pour fonctionner en file:// (hors ligne, ZIP, GitHub Pages).
export default defineConfig({
  base: './',
  plugins: [react()],
  build: {
    outDir: '../dist-react',
    emptyOutDir: true,
    assetsInlineLimit: 100000000, // images/SVG en base64 dans le bundle (hors ligne)
    cssCodeSplit: false,
  },
});
