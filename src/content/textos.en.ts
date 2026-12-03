// All visible text of the English page. Same shape as textos.ts; game terms follow the English edition of the book.
export const nav = [
  { href: '#o-delta', rotulo: 'The game' },
  { href: '#sistema', rotulo: 'System' },
  { href: '#arquetipos', rotulo: 'Archetypes' },
  { href: '#juke-joint', rotulo: 'Juke Joint' },
];

export const hero = {
  indicacao: 'Tabletop RPG • Supernatural horror • d6',
  chamada: 'Every song has a price',
  texto:
    'In the Mississippi Delta, among crossroads, ghosts and forbidden chords, your music can save a soul — or collect yours.',
  ctaPrimario: 'Visit on itch.io',
  ctaSecundario: 'Discover the game',
  alt: 'Illustration of a dirt crossroads at dusk: in the distance, a person with a guitar case stands under the full moon, among cotton fields, wooden poles and fog.',
};

export const lembra = {
  titulo: 'The Delta remembers',
  texto:
    'Between 1920 and 1940, the Mississippi Delta holds stories the land refuses to forget. Traveling musicians, rootworkers, preachers, investigators and fugitives discover that the unseen world is closer than they imagined. The dead have unfinished business. Music opens paths. And surviving takes more than courage: it takes community, memory and hard choices.',
  alt: 'Illustration of a Juke Joint lit up at night: a singer in the open doorway, a guitar player on the porch, a couple dancing, a seated person listening and an adult arriving hand in hand with a child.',
};

export const sistema = {
  titulo: 'A system with its own rhythm',
  itens: [
    { icone: 'dado', nome: 'Consonance', texto: 'Roll d6s, combine notes and form chords. Skills let you adjust the pitch of your dice.' },
    { icone: 'nota', nome: 'Blue Note', texto: 'Risk an extra die to reach for an extraordinary feat. The price may be your Resilience.' },
    { icone: 'onda', nome: 'Call & Response', texto: 'Conflicts are exchanges of action and answer, where every chord can turn the confrontation.' },
    { icone: 'chama', nome: 'Vigor and Resilience', texto: 'Wounds, exhaustion and horror leave marks; body and soul may give way before the song ends.' },
  ],
  exemplo: {
    titulo: 'Tuning a roll',
    texto: 'One Skill Adjustment Point takes the 4 up to 5. Three matching notes form a Triad.',
    resultado: 'Triad',
    alt: 'Example with three dice showing 4, 5 and 5. One adjustment turns the 4 into a 5, and the result is a Triad: three dice showing 5.',
  },
};

export const arquetipos = {
  titulo: 'Who will you be?',
  frase: 'Your Soul Song, your Secret and your Anchor say more about you than any number on the sheet.',
  lista: [
    { icone: 'violao', nome: 'Bluesman', texto: 'A wanderer with a guitar on his back who knows music opens doors that have no locks.' },
    { icone: 'pilao', nome: 'Root Healer', texto: 'Midwife, counselor and keeper of herbs: the spiritual backbone of the community.' },
    { icone: 'livro', nome: 'Preacher', texto: 'Walks between formal faith and what the official Church does not recognize.' },
    { icone: 'lanterna', nome: 'Skeptical Investigator', texto: 'Came for practical reasons and found out, at great cost, that folklore has teeth.' },
    { icone: 'microfone', nome: 'Juke Joint Singer', texto: 'Commands a room with her voice alone and understands a great deal about those who listen.' },
    { icone: 'algodao', nome: 'Cotton Fugitive', texto: 'Broke a contract of servitude and lives on the road, between the swamp and whoever takes them in.' },
    { icone: 'martelo', nome: 'Craftsman', texto: 'Makes and mends by hand, and often senses the supernatural in the work itself.' },
  ],
};

export const juke = {
  titulo: 'The Juke Joint',
  frase: 'Not every battle is won alone. Sometimes what keeps you alive is the place you can go back to.',
  texto: 'The group builds its safe place together. It grows with what happens in the story, and it can also fall into decline.',
  atributos: [
    { nome: 'Reputation', texto: 'How well the house is known, respected and feared.' },
    { nome: 'Music', texto: 'The sonic and spiritual quality of what gets played there.' },
    { nome: 'Protection', texto: 'Its resistance to mundane and supernatural threats.' },
  ],
  escala: 'Each attribute starts at 1 and can reach 5.',
};

export const final = {
  titulo: 'The Delta is waiting for your song.',
  alt: 'Illustration of a resonator guitar leaning beside a half-open door, with warm light spilling out.',
};

export const rodape = {
  ficcao: 'Delta Blues is a fictional tabletop RPG. Its supernatural effects belong to the world of the game.',
  sensiveis: 'The game deals with racism, racial violence, superstition, poverty and spiritual pain. Talk about limits before you play.',
  respeito: 'The blues and hoodoo were born in African American communities. To that origin, and to those who keep it alive, all our respect.',
  semLoja: 'Store page coming soon',
};

export const ui = {
  pular: 'Skip to content',
  secoes: 'Page sections',
  creditos: 'Credits',
  contato: 'Contact',
  privacidade: 'Privacy policy',
};
