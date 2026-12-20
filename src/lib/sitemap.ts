// Static builds read dense partitions from seo_catalog.py. The development database uses nonempty id ranges.
import { BASE } from './site';
import { hasFacetText } from './facet-texts';
import { GUIDES } from './guides';

export const PER_FILE = 5000;
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const HEAD = '<?xml version="1.0" encoding="UTF-8"?>\n';
const day = (s: string | null | undefined) => String(s ?? '').slice(0, 10);
function urlset(urls: Array<[string, string]>): string {
  return HEAD + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + urls.map(([u, m]) => `\t<url><loc>${esc(u)}</loc>${m ? `<lastmod>${m}</lastmod>` : ''}</url>`).join('\n') + '\n</urlset>';
}

export async function sitemapIndex(db: D1Database): Promise<string> {
  const files = ['category-sitemap', 'brand-sitemap', 'page-sitemap'];
  const manifest = await db.prepare("SELECT value FROM site_cache WHERE key='seo:parts'").first<{ value: string }>();
  const parts: number[] = manifest ? JSON.parse(manifest.value) :
    (await db.prepare("SELECT DISTINCT (id-1)/?+1 AS n FROM products WHERE status='publish' AND noindex=0 AND offer_count>0 AND min_price>0 ORDER BY 1")
      .bind(PER_FILE).all<{ n: number }>()).results.map((r) => r.n);
  for (const n of parts) files.push(n === 0 ? 'prioritni-sitemap' : `product-sitemap${n}`);
  return HEAD + '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + files.map((f) => `\t<sitemap><loc>${BASE}/${f}.xml</loc></sitemap>`).join('\n') + '\n</sitemapindex>';
}

export async function sitemapFile(db: D1Database, name: string): Promise<string | null> {
  const all = async <T>(sql: string, ...b: unknown[]) => (await db.prepare(sql).bind(...b).all<T>()).results;
  const m = /^product-sitemap(\d+)$/.exec(name);
  if (m || name === 'prioritni-sitemap') {
    const n = m ? Number(m[1]) : 0;
    const part = await db.prepare("SELECT value FROM site_cache WHERE key=?").bind('seo:map:' + n).first<{ value: string }>();
    if (part) {
      const pairs = JSON.parse(part.value) as Array<[string, string]>;
      return pairs.length ? urlset(pairs.map(([slug, date]) => [`${BASE}/${slug}/`, date])) : null;
    }
    if (!n || await db.prepare("SELECT 1 FROM site_cache WHERE key='seo:parts'").first()) return null;
    const rows = await all<{ slug: string; u: string }>("SELECT slug, updated_at AS u FROM products WHERE id > ? AND id <= ? AND status = 'publish' AND noindex = 0 AND offer_count > 0 AND min_price > 0 ORDER BY id",
      (n - 1) * PER_FILE, n * PER_FILE);
    return rows.length ? urlset(rows.map((r) => [`${BASE}/${r.slug}/`, day(r.u)])) : null;
  }
  if (name === 'category-sitemap') {
    const cats = await all<{ slug: string }>('SELECT slug FROM categories WHERE noindex = 0 AND count_total > 0 AND instr(lower(seo_robots), \'noindex\')=0 ORDER BY menu_order');
    const fps = await all<{ slug: string }>(`SELECT f.slug FROM facet_pages f WHERE f.noindex = 0 AND f.total >= f.min_products
      AND NOT EXISTS (SELECT 1 FROM slugs s WHERE s.slug = f.slug)
      AND NOT EXISTS (SELECT 1 FROM categories c WHERE c.slug = f.slug)`);
    return urlset([[`${BASE}/`, ''], ...cats.map((c): [string, string] => [`${BASE}/${c.slug}/`, '']), ...fps.filter((f) => hasFacetText(f.slug)).map((f): [string, string] => [`${BASE}/${f.slug}/`, ''])]);
  }
  if (name === 'brand-sitemap') {
    const rows = await all<{ slug: string }>('SELECT slug FROM brands WHERE noindex = 0 AND count > 0 ORDER BY count DESC');
    return urlset(rows.map((r) => [`${BASE}/znacka/${r.slug}/`, '']));
  }
  if (name === 'page-sitemap') {
    const rows = await all<{ slug: string; u: string }>("SELECT slug, modified_at AS u FROM posts WHERE status = 'publish' AND noindex = 0 AND instr(lower(seo_robots), 'noindex')=0 AND slug NOT IN ('blog','kategorie','obchody','slevy','cenovy-prehled','sportovni-kalkulacky')");
    return urlset([[`${BASE}/kategorie/`, ''], [`${BASE}/sportovni-kalkulacky/`, ''], [`${BASE}/cenovy-prehled/`, ''], [`${BASE}/obchody/`, ''], [`${BASE}/slevy/`, ''], [`${BASE}/blog/`, ''], ...Object.entries(GUIDES).map(([slug, g]): [string, string] => [`${BASE}/${slug}/`, g.updated]),
      ...rows.map((r): [string, string] => [`${BASE}/${r.slug}/`, day(r.u)])]);
  }
  return null;
}
