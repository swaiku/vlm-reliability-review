import { defineConfig } from 'vite'

// Garder les guillemets et apostrophes tels qu'ils sont tapés dans les slides.
export default defineConfig({
  slidev: {
    markdown: {
      markdownSetup(md) {
        md.options.typographer = false
      },
    },
  },
})
