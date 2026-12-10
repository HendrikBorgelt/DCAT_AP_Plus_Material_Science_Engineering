import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The trainer is built as one ES module plus one stylesheet into the MkDocs docs folder:
//
//   docs/training/app/trainer.js    loaded on demand by docs/js/trainer-loader.js
//   docs/training/app/trainer.css   added to the page by the same loader
//
// The pages and the schema are not bundled: the module fetches them at run time from
// docs/training/patterns/ and docs/training/schema/, relative to its own URL.
//
// A plain entry build (not library mode) is used because library mode does not minify the
// whitespace of ES modules.
export default defineConfig(({ mode }) => ({
  plugins: [react()],
  define: {
    'process.env.NODE_ENV': JSON.stringify(mode === 'development' ? 'development' : 'production'),
  },
  build: {
    outDir: '../docs/training/app',
    emptyOutDir: true,
    sourcemap: false,
    minify: mode !== 'development',
    cssCodeSplit: false,
    // one bundle on purpose (~515 kB, ~165 kB gzipped), loaded only on training pages
    chunkSizeWarningLimit: 800,
    modulePreload: false,
    rollupOptions: {
      input: 'src/main.jsx',
      preserveEntrySignatures: 'exports-only',
      output: {
        format: 'es',
        entryFileNames: 'trainer.js',
        assetFileNames: 'trainer[extname]',
        inlineDynamicImports: true,
      },
    },
  },
}));
