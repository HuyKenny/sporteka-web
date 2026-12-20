import { cena } from '../lib/format';

const KEY = 'sporteka.porovnani.v1';
const MAX = 4;
const panel = document.querySelector<HTMLElement>('#srovnani');
const badge = document.querySelector<HTMLAnchorElement>('#vyber');
const status = document.querySelector<HTMLElement>('#stav-vyberu');
const valid = (slug: unknown): slug is string => typeof slug === 'string' && /^[a-z0-9][a-z0-9-]{0,199}$/.test(slug);
const read = () => {
  try {
    const value: unknown = JSON.parse(localStorage.getItem(KEY) ?? '[]');
    return Array.isArray(value) ? [...new Set(value.filter(valid))].slice(0, MAX) : [];
  } catch { return []; }
};
const fragment = location.hash.slice(1).split(',').filter(valid);
let selected = panel && fragment.length ? [...new Set(fragment)].slice(0, MAX) : read();
let revision = 0;

function refresh() {
  for (const btn of document.querySelectorAll<HTMLButtonElement>('button[data-compare]')) {
    if (!valid(btn.dataset.compare)) continue;
    const active = selected.includes(btn.dataset.compare);
    btn.hidden = false;
    btn.setAttribute('aria-pressed', String(active));
    btn.textContent = active ? 'Odebrat z porovnání' : 'Porovnat';
    btn.setAttribute('aria-label', btn.textContent + ' ' + (btn.dataset.title ?? ''));
  }
  if (badge) {
    badge.hidden = !!panel || !selected.length;
    badge.textContent = 'Porovnat (' + selected.length + '/' + MAX + ')';
    badge.href = '/porovnani/#' + selected.join(',');
  }
}
function toggle(slug: string) {
  const remove = selected.includes(slug);
  if (!remove && selected.length >= MAX) {
    if (badge) badge.textContent = 'Výběr je plný. Upravit (4/4)';
    if (status) status.textContent = 'Vybrali jste čtyři produkty. Nejprve jeden odeberte.';
    return;
  }
  selected = remove ? selected.filter((item) => item !== slug) : [...selected, slug];
  try { localStorage.setItem(KEY, JSON.stringify(selected)); } catch { /* selection still works through the fragment */ }
  if (panel) history.replaceState(null, '', location.pathname + (selected.length ? '#' + selected.join(',') : ''));
  if (status) status.textContent = 'Počet vybraných produktů ' + selected.length;
  refresh();
  void render();
}

// Static shards update independently. Older detail pages may show a combined size list
// without stock or price provenance, so do not import those sizes into comparisons.
function earlierDetail(root: DocumentFragment, slug: string): DOMStringMap | null {
  const info = root.querySelector('.pi');
  const amount = info?.querySelector<HTMLElement>('.pb__cta [data-price]')?.dataset.price;
  const title = info?.querySelector('h1')?.textContent?.trim();
  if (!info || !amount || !title) return null;
  const stock = info.querySelector('.pb__i .dot')?.parentElement?.textContent?.trim();
  const shop = info.querySelector('.pb__shop')?.textContent?.trim() ?? '';
  const specs = [...root.querySelectorAll<HTMLTableRowElement>('.pt tr')].map((r) =>
    [r.cells[0]?.textContent?.trim(), r.cells[1]?.textContent?.trim()]).filter(([k, v]) => k && v);
  return {
    compare: slug, title, amount, params: JSON.stringify(Object.fromEntries(specs)),
    availability: stock === 'skladem' ? '1' : stock === 'není skladem' ? '-1' : '0',
    shops: shop.startsWith('Prodává') ? '1' : shop.match(/\d+/)?.[0],
  };
}

// Read only the current, same-origin product detail. No personal data, prices or markup in storage.
async function details(slug: string) {
  try {
    const response = await fetch('/' + slug + '/', { redirect: 'error' });
    if (!response.ok) return null;
    const template = document.createElement('template');
    template.innerHTML = await response.text();
    const data = template.content.querySelector<HTMLElement>('.pi [data-compare]')?.dataset ?? earlierDetail(template.content, slug);
    if (!data || data.compare !== slug || !data.title || !(Number(data.amount) > 0)) return null;
    const delivery = data.shipping ? Number(data.shipping) : null;
    const price = Number(data.amount);
    const specs: Record<string, string> = JSON.parse(data.params ?? '{}');
    const values = new Map<string, string>([
      ['Cena bez dopravy', cena(price)],
      ['Doprava', delivery === null ? 'Neuvedena' : cena(delivery)],
      ['Cena s dopravou', delivery === null ? 'Nelze určit' : cena(price + delivery)],
      ['Počet obchodů', data.shops ?? 'Neuvedeno'],
      ['Dostupnost nejlevnější nabídky', data.availability === '1' ? 'Skladem' : data.availability === '-1' ? 'Vyprodáno' : 'Ověřte v obchodě'],
      ['Velikost u nejlevnější nabídky', data.priceSize || 'Neuvedena'],
      ['Velikosti v nabídkách označených skladem', data.stockSizes || 'Neuvedeny'],
      ...Object.entries(specs),
    ]);
    return { name: data.title, values, price };
  } catch { return null; }
}

async function render() {
  if (!panel) return;
  const token = ++revision;
  const message = panel.querySelector<HTMLElement>('[role=status]')!;
  const table = panel.querySelector('table')!;
  const note = panel.querySelector<HTMLElement>('.pozn')!;
  table.parentElement!.hidden = note.hidden = true;
  message.textContent = selected.length ? 'Načítáme nabídky…' : 'Zatím jste nevybrali žádný produkt.';
  if (!selected.length) return;
  const items = await Promise.all(selected.map(details));
  if (token !== revision) return;
  table.replaceChildren();
  const prices = items.flatMap((item) => item ? [item.price] : []);
  const min = Math.min(...prices);
  const title = table.createTHead().insertRow();
  const heading = (row: HTMLTableRowElement, text: string, scope: string) => {
    const cell = document.createElement('th');
    cell.scope = scope;
    cell.textContent = text;
    row.appendChild(cell);
    return cell;
  };
  heading(title, 'Produkt', 'col');
  selected.forEach((slug, i) => {
    const th = heading(title, '', 'col');
    const link = document.createElement('a');
    link.href = '/' + slug + '/';
    link.textContent = items[i]?.name ?? slug;
    link.className = 'lnk';
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'do-srovnani';
    button.textContent = 'Odebrat';
    button.addEventListener('click', () => toggle(slug));
    th.appendChild(link);
    th.appendChild(button);
  });
  const body = table.createTBody();
  const fields = new Set(items.flatMap((item) => item ? [...item.values.keys()] : []));
  for (const field of fields) {
    const row = body.insertRow();
    heading(row, field, 'row');
    for (const item of items) {
      const cell = row.insertCell();
      cell.textContent = item ? item.values.get(field) ?? 'Neuvedeno' : 'Nedostupné';
      if (field === 'Cena bez dopravy' && item && prices.length > 1) {
        if (item.price === min) cell.className = 'minimum';
        else cell.textContent += ' (+' + cena(item.price - min) + ')';
      }
    }
  }
  table.parentElement!.hidden = note.hidden = false;
  message.textContent = prices.length < selected.length ? 'Některé nabídky nelze načíst. Zkuste to později nebo je odeberte.'
    : prices.length < 2 ? 'Vyberte ještě alespoň jeden produkt.' : 'Rozdíl mezi nejnižší a nejvyšší cenou bez dopravy je ' + cena(Math.max(...prices) - min) + '.';
}

document.addEventListener('click', (event) => {
  const slug = event.target instanceof Element ? event.target.closest<HTMLElement>('button[data-compare]')?.dataset.compare : null;
  if (valid(slug)) toggle(slug);
});
function sync() {
  selected = read();
  refresh();
  void render();
}
window.addEventListener('storage', (event) => { if (event.key === KEY) sync(); });
window.addEventListener('pageshow', (event) => { if (event.persisted) sync(); });
const grid = document.querySelector('.lv, #hl');
if (grid) new MutationObserver((changes) => {
  if (changes.some((change) => [...change.addedNodes].some((el) => el instanceof Element && el.querySelector('button[data-compare]')))) refresh();
}).observe(grid, { childList: true, subtree: true });
refresh();
void render();
