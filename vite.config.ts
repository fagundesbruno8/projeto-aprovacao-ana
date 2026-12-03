/// <reference types="vitest/config" />
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  // GitHub Pages serve em /<repo>/; localmente fica na raiz
  base: process.env.BASE_PATH ?? '/',
  plugins: [react()],
  server: { host: '127.0.0.1', port: 5173 },
  preview: { host: '127.0.0.1', port: 4173 },
  build: { chunkSizeWarningLimit: 1200 },
  test: { environment: 'node', globals: true, include: ['src/tests/**/*.test.ts'] },
});
