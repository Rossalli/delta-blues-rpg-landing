// Configuração editável do site. Textos ficam em src/content/textos.ts.
const env = import.meta.env;

export const ITCH_URL: string = env.PUBLIC_ITCH_URL || '{{ITCH_URL}}';

export const site = {
  nome: 'Delta Blues',
  /** Domínio confirmado, com https://. Vazio = sem canonical nem hreflang. */
  url: (env.PUBLIC_SITE_URL || '') as string,
  /** Links do rodapé. Só aparecem os que forem preenchidos aqui. */
  links: {
    creditos: '',
    contato: '', // ex.: 'mailto:...'
    privacidade: '',
  },
};

export type Idioma = 'pt' | 'en';

/** Metadados e textos configuráveis de cada idioma. */
export const porIdioma = {
  pt: {
    lang: 'pt-BR',
    locale: 'pt_BR',
    subtitulo: 'Um RPG de horror, magia hoodoo e canções assombradas',
    edicao: 'Edição v.0.0.2',
    estagio: 'versão de playtest',
    titulo: 'Delta Blues RPG — Toda canção tem um preço',
    descricao:
      'Um RPG de mesa de horror sobrenatural no Delta do Mississippi. Descubra a Consonância, a Blue Note e o preço de sobreviver ao invisível.',
    /** Só troque para "Adquirir o RPG" se o produto estiver à venda e o autor confirmar. */
    textoCtaFinal: 'Ver Delta Blues no itch.io',
    imagemSocial: 'og.jpg',
    imagemSocialAlt: 'Delta Blues: toda canção tem um preço. Uma encruzilhada ao anoitecer sob a lua cheia.',
    outro: { href: 'en/index.html', lang: 'en', rotulo: 'English' },
  },
  en: {
    lang: 'en',
    locale: 'en_US',
    subtitulo: 'A roleplaying game of horror, hoodoo magic and haunted songs',
    edicao: 'Edition v.0.0.2',
    estagio: 'playtest version',
    titulo: 'Delta Blues RPG — Every song has a price',
    descricao:
      'A tabletop RPG of supernatural horror in the Mississippi Delta. Discover Consonance, the Blue Note and the price of surviving the unseen.',
    /** Only switch to "Get the RPG" if the product is on sale and the author confirms. */
    textoCtaFinal: 'See Delta Blues on itch.io',
    imagemSocial: 'og-en.jpg',
    imagemSocialAlt: 'Delta Blues: every song has a price. A crossroads at dusk under a full moon.',
    outro: { href: '../index.html', lang: 'pt-BR', rotulo: 'Português' },
  },
};
