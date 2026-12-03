/**
 * Devolve a URL só se ela apontar para a página de um projeto no itch.io
 * (https://usuario.itch.io/projeto). Placeholder, home do marketplace ou
 * qualquer outro endereço devolvem null, e o CTA fica desabilitado.
 */
export function urlDaLoja(valor: string): string | null {
  try {
    const u = new URL(valor.trim());
    const host = u.hostname.toLowerCase();
    const subdominio = host.endsWith('.itch.io') && host !== 'www.itch.io';
    const temProjeto = u.pathname.replace(/\/+$/, '').length > 1;
    return u.protocol === 'https:' && subdominio && temProjeto ? u.href : null;
  } catch {
    return null;
  }
}
