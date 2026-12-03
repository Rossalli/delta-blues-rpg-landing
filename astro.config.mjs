import { defineConfig } from 'astro/config';

export default defineConfig({
  // CSS embutido no HTML: com os caminhos relativos de img/ e fonts/,
  // a pasta dist/ funciona em qualquer hospedagem estática, inclusive em subpasta.
  build: { inlineStylesheets: 'always' },
  devToolbar: { enabled: false },
});
