// Todos os textos visíveis da página. Mecânicas conferidas com o manuscrito (v.0.0.2).
export const nav = [
  { href: '#o-delta', rotulo: 'O jogo' },
  { href: '#sistema', rotulo: 'Sistema' },
  { href: '#arquetipos', rotulo: 'Arquétipos' },
  { href: '#juke-joint', rotulo: 'Juke Joint' },
];

export const hero = {
  indicacao: 'RPG de mesa • Horror sobrenatural • d6',
  chamada: 'Toda canção tem um preço',
  texto:
    'No Delta do Mississippi, entre encruzilhadas, fantasmas e acordes proibidos, sua música pode salvar uma alma — ou cobrar a sua.',
  ctaPrimario: 'Conheça no itch.io',
  ctaSecundario: 'Descubra o jogo',
  alt: 'Ilustração de uma encruzilhada de terra ao anoitecer: ao longe, uma pessoa com um estojo de violão está parada sob a lua cheia, entre algodoais, postes de madeira e névoa.',
};

export const lembra = {
  titulo: 'O Delta lembra',
  texto:
    'Entre 1920 e 1940, o Delta do Mississippi guarda histórias que a terra se recusa a esquecer. Músicos itinerantes, curandeiras, pregadores, investigadores e fugitivos descobrem que o mundo invisível está mais perto do que imaginavam. Os mortos têm assuntos inacabados. A música abre caminhos. E sobreviver exige mais do que coragem: exige comunidade, memória e escolhas difíceis.',
  alt: 'Ilustração de um Juke Joint iluminado à noite: uma cantora na porta aberta, um violonista na varanda, um casal dançando, uma pessoa sentada ouvindo e um adulto chegando de mãos dadas com uma criança.',
};

export const sistema = {
  titulo: 'Um sistema com ritmo próprio',
  itens: [
    { icone: 'dado', nome: 'Consonância', texto: 'Role d6, combine notas e forme acordes. Perícias permitem ajustar o tom dos dados.' },
    { icone: 'nota', nome: 'Blue Note', texto: 'Arrisque um dado adicional para buscar um feito extraordinário. O preço pode ser a sua Resiliência.' },
    { icone: 'onda', nome: 'Call & Response', texto: 'Conflitos são trocas de ação e resposta, em que cada acorde pode mudar o confronto.' },
    { icone: 'chama', nome: 'Vigor e Resiliência', texto: 'Ferimentos, exaustão e horror deixam marcas; o corpo e a alma podem ceder antes que a canção termine.' },
  ],
  exemplo: {
    titulo: 'Afinando uma rolagem',
    texto: 'Um Ponto de Ajuste de Perícia leva o 4 até 5. Três notas iguais formam uma Tríade.',
    resultado: 'Tríade',
    alt: 'Exemplo com três dados mostrando 4, 5 e 5. Um ajuste muda o dado 4 para 5, e o resultado é uma Tríade: três dados com a face 5.',
  },
};

export const arquetipos = {
  titulo: 'Quem você será?',
  frase: 'Sua Canção da Alma, seu Segredo e sua Ancoragem dizem mais sobre você do que qualquer número na ficha.',
  lista: [
    { icone: 'violao', nome: 'Bluesman', texto: 'Andarilho de violão nas costas, que sabe que a música abre portas sem fechadura.' },
    { icone: 'pilao', nome: 'Curandeira de Raiz', texto: 'Parteira, conselheira e guardiã das ervas: a espinha espiritual da comunidade.' },
    { icone: 'livro', nome: 'Pregador', texto: 'Caminha entre a fé formal e aquilo que a Igreja oficial não reconhece.' },
    { icone: 'lanterna', nome: 'Investigador Cético', texto: 'Chegou por razões práticas e descobriu, a um custo alto, que o folclore tem dentes.' },
    { icone: 'microfone', nome: 'Cantora de Juke Joint', texto: 'Domina uma sala só com a voz e entende muito das pessoas que a escutam.' },
    { icone: 'algodao', nome: 'Fugitivo do Algodão', texto: 'Rompeu um contrato de servidão e vive no caminho, entre o pântano e quem o acolhe.' },
    { icone: 'martelo', nome: 'Artesão', texto: 'Faz e conserta com as mãos, e muitas vezes percebe o sobrenatural naquilo em que trabalha.' },
  ],
};

export const juke = {
  titulo: 'O Juke Joint',
  frase: 'Nem toda batalha é vencida sozinho. Às vezes, o que mantém você vivo é o lugar para onde pode voltar.',
  texto: 'O grupo constrói junto o seu lugar seguro. Ele evolui com o que acontece na história, e também pode entrar em declínio.',
  atributos: [
    { nome: 'Reputação', texto: 'O quanto a casa é conhecida, respeitada e temida.' },
    { nome: 'Música', texto: 'A qualidade sonora e espiritual do que se toca ali.' },
    { nome: 'Proteção', texto: 'A resistência a ameaças mundanas e sobrenaturais.' },
  ],
  escala: 'Cada atributo começa em 1 e pode chegar a 5.',
};

export const final = {
  titulo: 'O Delta está esperando sua canção.',
  alt: 'Ilustração de um violão ressonador encostado ao lado de uma porta entreaberta, de onde sai uma luz quente.',
};

export const rodape = {
  ficcao: 'Delta Blues é um RPG de mesa ficcional. Seus efeitos sobrenaturais pertencem ao mundo do jogo.',
  sensiveis: 'O jogo trata de racismo, violência racial, superstição, pobreza e dor espiritual. Conversem sobre limites antes de jogar.',
  respeito: 'O blues e o hoodoo nasceram em comunidades afro-americanas. A essa origem, e a quem a mantém viva, todo o nosso respeito.',
  semLoja: 'Página da loja em breve',
};

export const ui = {
  pular: 'Pular para o conteúdo',
  secoes: 'Seções da página',
  creditos: 'Créditos',
  contato: 'Contato',
  privacidade: 'Política de privacidade',
};
