# Delta Blues — landing page

Página estática em português (`/`) e inglês (`/en/`), com seletor de idioma no topo, feita com Astro. Sem JavaScript no navegador, sem rastreamento e sem requisições a terceiros.

## Rodar e publicar

Requer Node 22.12 ou mais recente.

```bash
npm install
npm run dev       # desenvolvimento em http://localhost:4321
npm run build     # gera a pasta dist/
npm run preview   # confere o build localmente
```

Publique o conteúdo de `dist/` em qualquer hospedagem estática (Netlify, Vercel, Cloudflare Pages, GitHub Pages). Os caminhos são relativos, então funciona também em subpasta.

## Preencher o ITCH_URL

Copie `.env.example` para `.env` (ou defina as variáveis no painel da hospedagem):

```bash
PUBLIC_ITCH_URL=https://SEU-USUARIO.itch.io/SEU-PROJETO
PUBLIC_SITE_URL=https://seu-dominio-confirmado
```

Depois rode `npm run build` de novo.

- Sem URL (ou com o placeholder `{{ITCH_URL}}`), os botões ficam desabilitados com “Página da loja em breve”, e o botão do cabeçalho não aparece.
- Só é aceita a página de um projeto: `https://usuario.itch.io/projeto`. A home do itch.io, o perfil sem projeto e endereços sem HTTPS são recusados, com aviso no build. Se a página usar domínio próprio, ajuste a regra em `src/lib/loja.ts`.
- O mesmo `PUBLIC_ITCH_URL` vale para os dois idiomas.
- `PUBLIC_SITE_URL` ativa também os `hreflang`, o `canonical`, o `og:url` e a `og:image` absoluta. **Preencha antes de divulgar**: a maioria das redes não mostra a imagem de compartilhamento com caminho relativo.

## Onde editar

| O quê | Arquivo |
|---|---|
| Nome, edição, título, descrição, texto do botão final (por idioma), links do rodapé | `src/config/site.ts` |
| Textos e textos alternativos das imagens | `src/content/textos.ts` (português) e `textos.en.ts` (inglês) |
| Estrutura da página e metadados (os dois idiomas) | `src/components/Pagina.astro` |
| Cores, tipografia e layout | `src/styles/global.css` |
| Ícones | `src/components/Icone.astro` |
| Imagens | `public/img/` |
| Imagens de compartilhamento e favicons | `public/og.jpg`, `public/og-en.jpg`, `public/favicon*`, `public/apple-touch-icon.png` |

O texto “Adquirir o RPG” só deve substituir o botão final (`textoCtaFinal`) se o produto estiver à venda. Links de créditos, contato e privacidade só aparecem quando preenchidos.

## Imagens e fontes

As ilustrações, os ícones e o favicon foram criados para este projeto por código, sem fotos, gravações ou acervo de terceiros. Para gerá-los de novo (Python 3 com Pillow, numpy e Playwright, além de `rsvg-convert`):

```bash
python3 art/gerar.py   # ilustrações em WebP e AVIF
python3 art/marca.py   # imagem 1200×630 e ícones
```

Para trocar por arte própria, mantenha os nomes e as larguras em `public/img/`, ou ajuste os componentes `<Foto>` em `Pagina.astro`. Atualize também o texto alternativo.

Fontes locais: Cormorant Garamond e Source Sans 3, sob SIL Open Font License 1.1 (licenças em `public/fonts/`).

## Fonte do conteúdo

Manuscrito *Delta Blues*, edição v.0.0.2, apresentado como versão de playtest. A capa não foi incluída porque nenhuma capa oficial foi fornecida.
