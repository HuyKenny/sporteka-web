"""Static render only. Derive listings, detail links and sitemap partitions from the same catalogue snapshot."""
import json
import re
import statistics
import unicodedata
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

APP = Path(__file__).resolve().parents[1]
PICKS = frozenset((APP / 'src/texts/vyber-produktu.txt').read_text().splitlines())
FEATURED = tuple((APP / 'src/texts/tipy-na-vybaveni.txt').read_text().splitlines())
DISCOVERY_LIMIT = 12  # Up to half of page one per primary category.
DISCOVERY_DAYS = 90
TOOLS = ('sportovni-kalkulacky', 'porovnani', 'cenovy-prehled')
MODEL_GUIDES = APP / 'src/texts/modelove-rady.json'
BATCH = 5000
COLORS = set('cerna bila seda modra cervena zelena zluta oranzova ruzova fialova hneda bezova zlata stribrna tyrkysova vinova khaki \
black white gray grey blue red green yellow orange pink purple brown beige gold silver navy'.split())
GENERIC = set('panska panske pansky damska damske damsky detska detske detsky unisex lyzarska lyzarske zimni bunda bundy \
kalhoty boty obuv tenisky tricko mikina ponozky sportovni bezecka bezecke outdoorova outdoorove'.split())


def slugify(value):
    plain = unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode().lower()
    return re.sub('[^a-z0-9]+', '-', plain).strip('-')


def family(name, brand, cat, gender, brand_slug):
    """Only explicit colour suffixes. Keep generation, gender, material, volume, sizes and model codes intact."""
    if not brand or brand_slug in ('', 'ostatni'):
        return None
    parts = slugify(name).split('-')
    if parts[-1] not in COLORS:
        return None
    while parts and parts[-1] in COLORS:
        parts.pop()
    if parts and parts[-1] in ('tmave', 'svetle', 'dark', 'light'):
        parts.pop()
    specific = set(parts) - GENERIC - set(brand_slug.split('-'))
    if len(parts) < 2 or not any(len(w) >= 3 for w in specific):
        return None
    return (cat, brand, gender, '-'.join(parts))


def put(db, key, value):
    db.execute("INSERT OR REPLACE INTO site_cache VALUES (?, ?, datetime('now'))",
               (key, json.dumps(value, ensure_ascii=False, separators=(',', ':'))))


def sitemap_parts(db):
    # Dense chunks avoid tiny files and empty id ranges after retirements or a change to the index policy.
    db.execute("DELETE FROM site_cache WHERE key GLOB 'seo:map:*'")
    parts, regular, priority = [], [], []
    today = date.today().isoformat()
    def flush():
        if regular:
            parts.append(len(parts) + 1)
            put(db, f'seo:map:{parts[-1]}', regular)
            regular.clear()

    for slug, updated, price_day, offer_day, picked in db.execute("""
        SELECT p.slug, p.updated_at, p.last_offer_at,
           (SELECT max(o.updated_at) FROM offers o WHERE o.product_id=p.id AND o.active=1 AND o.price>0 AND o.stock<>-1),
           pick.path IS NOT NULL
        FROM products p JOIN slugs s ON s.slug=p.slug AND s.kind='product' AND s.ref_id=p.id
        LEFT JOIN picks pick ON pick.path='/'||p.slug||'/'
        WHERE p.status='publish' AND p.noindex=0 AND p.offer_count>0 AND p.min_price>0 ORDER BY p.id"""):
        if offer_day is None:
            continue
        days = []
        for raw in (updated, price_day, offer_day):
            try:
                day = date.fromisoformat((raw or '')[:10]).isoformat()
                if day <= today:
                    days.append(day)
            except ValueError:
                pass
        (priority if picked else regular).append((slug, max(days, default='')))
        if len(regular) == BATCH:
            flush()
    flush()
    if priority:
        put(db, 'seo:map:0', priority)
        parts.insert(0, 0)
    put(db, 'seo:parts', parts)
    print(f'Sitemaps: {len(parts)} product files, {len(priority)} priority products')


def diversify(ids, rows):
    """Take turns by brand and rotate price thirds within each brand. Stable ties and one order across pages."""
    by_brand = defaultdict(list)
    for i in ids:
        by_brand[rows[i][0]].append(i)
    order = []
    for group in by_brand.values():
        prices = sorted(rows[i][1] for i in group)
        step = len(prices) // 3
        low, high = prices[step], prices[-step-1]
        turns = [0, 0, 0]
        ranked = []
        for pos, i in enumerate(group):
            price = rows[i][1]
            band = 0 if price < low else 2 if price > high else 1
            ranked.append((rows[i][2][:3], turns[band], pos, i))
            turns[band] += 1
        for turn, (_, _, _, i) in enumerate(sorted(ranked)):
            # Give visible products the first turns without burying entire single-shop brands.
            order.append((turn + (8 if rows[i][2][1] else 0), rows[i][2], i))
    return [i for _, _, i in sorted(order)]


def discover(db, rows, groups, previous):
    """Reserve time for distinct useful single-shop pages, even with zero impressions.
    Never displace a visible colour of the same model. Keep a slot for 90 days while
    the product qualifies and afterwards let it compete on its merits again."""
    visible = {groups.get(i, i) for i in rows if not rows[i][2][1]}
    candidates = defaultdict(dict)
    today = date.today()
    cutoff = (today - timedelta(days=DISCOVERY_DAYS)).isoformat()
    for pid, slug, cat, specs, sizes, history in db.execute("""
        SELECT p.id,p.slug,p.primary_cat,
          (SELECT count(DISTINCT key) FROM product_params WHERE product_id=p.id
           AND key NOT IN ('barva','velikost','pro') AND trim(value)<>''),
          (SELECT count(*) FROM product_params WHERE product_id=p.id AND key='velikost' AND trim(value)<>''),
          EXISTS (SELECT 1 FROM price_history WHERE product_id=p.id AND min_price>0
                  AND day>=date('now','-90 days') AND abs(min_price-p.min_price)>0.5)
        FROM products p JOIN categories c ON c.id=p.primary_cat
        JOIN slugs s ON s.slug=p.slug AND s.kind='product' AND s.ref_id=p.id
        JOIN offers o ON o.id=p.best_offer_id AND o.product_id=p.id
        WHERE p.status='publish' AND p.noindex=1 AND p.shop_count=1 AND p.offer_count>0
          AND p.in_stock=1 AND p.min_price>0 AND p.image LIKE 'http%://_%'
          AND c.noindex=0 AND c.seo_robots NOT LIKE '%noindex%' AND c.slug NOT IN ('ostatni','nezarazene','uncategorized')
          AND o.active=1 AND o.price=p.min_price AND o.stock=1 AND o.target_url LIKE 'https://_%'
          AND trim(o.domain)<>'' AND trim(p.name)<>''
          AND EXISTS (SELECT 1 FROM cat_products cp WHERE cp.cat_id=p.primary_cat
                      AND cp.created_at=p.created_at AND cp.product_id=p.id)"""):
        model = groups.get(pid, pid)
        if model in visible:
            continue
        evidence = min(3, specs) + (sizes >= 2) + history + (pid in groups)
        if evidence < 2:
            continue
        since = previous.get(slug, '')
        keep = cutoff < since <= today.isoformat()
        rank = (not keep, -evidence, -min(sizes, 5), pid)
        if model not in candidates[cat] or rank < candidates[cat][model][0]:
            candidates[cat][model] = (rank, pid, slug, since or today.isoformat())
    selected = {}
    for group in candidates.values():
        for _, pid, slug, since in sorted(group.values())[:DISCOVERY_LIMIT]:
            selected[slug] = since
            brand, price, rank, disc = rows[pid]
            rows[pid] = brand, price, (rank[0], 0, *rank[2:]), disc
    db.executemany("UPDATE products SET noindex=0 WHERE slug=?", [(s,) for s in selected])
    return selected


def product_links(db, groups, detail):
    """Use the actual public, in-stock offer for both homepage cards and nearby prices."""
    pools, by_slug = defaultdict(dict), {}
    for pid, slug, name, cat, sex, price in db.execute("""
        SELECT p.id,p.slug,p.name,p.primary_cat,
          (SELECT value FROM product_params WHERE product_id=p.id AND key='pro' ORDER BY value LIMIT 1),
          p.min_price
        FROM products p JOIN slugs s ON s.slug=p.slug AND s.ref_id=p.id AND s.kind='product'
        JOIN offers o ON o.id=p.best_offer_id AND o.product_id=p.id
        WHERE p.status='publish' AND p.noindex=0 AND p.offer_count>0 AND p.min_price>0
          AND p.primary_cat>0 AND o.stock=1 AND o.active=1 AND o.price=p.min_price
          AND o.target_url LIKE 'https://_%' ORDER BY p.min_price,p.id"""):
        by_slug['/' + slug + '/'] = (pid, cat)
        pools[cat, sex].setdefault(groups.get(pid, pid), (price, pid, slug, name))
    home, cats = [], set()
    for path in FEATURED:
        if path in by_slug:
            pid, cat = by_slug[path]
            if cat not in cats:
                home.append(pid)
                cats.add(cat)
            if len(home) == 6:
                break
    put(db, 'seo:home', home)
    # One row per model, one link in each direction. Keep it linear even with thousands of identical prices.
    for members in pools.values():
        ordered = list(members.values())
        for pos, (price, pid, _, _) in enumerate(ordered):
            neighbors = ordered[max(0, pos-1):pos] + ordered[pos+1:pos+2]
            links = [(slug, name, other) for other, _, slug, name in neighbors if abs(price-other) <= price * .30]
            if links:
                detail[pid]['alternatives'] = links


def prepare(db, per_page, max_pages, search_paths=(), previous=None, fixed=None):
    """fixed: a discovery selection made by an earlier pass (staticky.py fit_free re-runs this after hiding products);
    it keeps its direct links from page one without a new discovery round."""
    db.execute("DELETE FROM site_cache WHERE key GLOB 'seo:*'")
    db.execute('DROP TABLE IF EXISTS temp.picks')
    db.execute('CREATE TEMP TABLE picks(path TEXT PRIMARY KEY)')
    db.executemany('INSERT INTO picks VALUES (?)', [(p,) for p in sorted(PICKS)])
    db.execute('DROP TABLE IF EXISTS temp.protected')
    db.execute('CREATE TEMP TABLE protected(slug TEXT PRIMARY KEY)')
    db.executemany('INSERT OR IGNORE INTO protected VALUES (?)',
                   [(p[1:-1],) for p in PICKS.union(search_paths) if re.fullmatch(r'/[^/]+/', p)])
    db.execute("""UPDATE products SET noindex=0 WHERE slug IN (SELECT slug FROM protected)
        AND status='publish' AND offer_count>0 AND min_price>0
        AND EXISTS (SELECT 1 FROM offers o WHERE o.product_id=products.id AND active=1 AND price>0 AND stock<>-1)
        AND EXISTS (SELECT 1 FROM slugs s WHERE s.slug=products.slug AND s.kind='product' AND s.ref_id=products.id)""")
    db.execute("""UPDATE brands SET noindex=0 WHERE count>=3 AND '/znacka/'||slug||'/' IN (SELECT path FROM picks)""")
    # Match dispatch.ts: registered root routes take precedence over a legacy facet.
    # This is the temporary render copy. Do not overwrite the real category's list, pagination or filters.
    shadowed = [s for s, in db.execute("""SELECT f.slug FROM facet_pages f
        WHERE EXISTS (SELECT 1 FROM slugs s WHERE s.slug=f.slug)
           OR EXISTS (SELECT 1 FROM categories c WHERE c.slug=f.slug)""")]
    if shadowed:
        db.executemany("DELETE FROM facet_pages WHERE slug=?", [(s,) for s in shadowed])
        print(f'Skipped {len(shadowed)} shadowed facets: {sorted(shadowed)[:10]}')
    # A missing filter must never silently become an unfiltered copy of the parent.
    hand = {s for s, t in json.loads((APP / 'src/texts/fasety.json').read_text()).items() if t.get('guide_html')}
    extra = {s for s, t in json.loads(MODEL_GUIDES.read_text()).items() if t.get('guide_html')}
    hand.update(extra)
    brands = dict(db.execute('SELECT id, slug FROM brands'))
    params = defaultdict(dict)
    for pid, key, value in db.execute("SELECT product_id,key,value FROM product_params WHERE key IN ('barva','pro','model')"):
        params[pid].setdefault(key, []).append(slugify(value))
    rows, families, picked, labels = {}, defaultdict(list), {}, {}
    for pid, slug, name, cat, brand, price, pop, hidden, disc, stock in db.execute("""
        SELECT id,slug,name,primary_cat,brand_id,min_price,pop,noindex,disc_pct,in_stock
        FROM products WHERE status='publish' AND offer_count>0 AND min_price>0"""):
        priority = not hidden and f'/{slug}/' in PICKS
        if priority:
            picked[pid] = cat
        rows[pid] = (brand, price, (not stock, hidden, not priority, -pop, pid), disc)
        key = family(name, brand, cat, tuple(params.get(pid, {}).get('pro', ())), brands.get(brand, ''))
        if priority or key:
            labels[pid] = (slug, name)
        if key:
            families[key].append(pid)
    groups, detail = {}, defaultdict(dict)
    for ids in families.values():
        if len(ids) < 2 or len(ids) > 40:
            continue
        ids.sort(key=lambda i: (rows[i][1], i))
        for i in ids:
            groups[i] = ids[0]
            detail[i]['variants'] = [(*labels[j], rows[j][1]) for j in ids if j != i]
    del families
    selected = dict(fixed) if fixed is not None else discover(db, rows, groups, previous) if previous is not None else {}
    # A model deep in a large listing must still have a direct link from page one.
    # The category template suppresses any links already present in the visible grid.
    if selected:
        for pid, cat, slug, name in db.execute(
            "SELECT id,primary_cat,slug,name FROM products WHERE slug IN (SELECT value FROM json_each(?))",
            (json.dumps(list(selected)),)
        ):
            picked[pid] = cat
            labels[pid] = (slug, name)
    sitemap_parts(db)
    product_links(db, groups, detail)
    sizes, overview, models, linked_variants = {}, [], [], set()
    def save(path, ids, direct=None):
        # The representative's price is its own. Variant links stay on its detail, without a shared canonical.
        members = defaultdict(list)
        for i in ids:
            members[groups.get(i, i)].append(i)
        reps = [min(v, key=lambda i: rows[i][2]) for v in members.values()]
        reps.sort(key=lambda i: rows[i][2])
        order = diversify(reps, rows)
        linked_variants.update(i for i in order[:max_pages * per_page] if i in groups)
        prices = sorted(min(rows[i][1] for i in v) for v in members.values())
        stats = dict(count=len(ids), total=len(order), median=statistics.median(prices) if prices else 0,
                     low=prices[0] if prices else 0, high=prices[-1] if prices else 0)
        sizes[path] = len(order)
        links = [labels[i] for i in sorted(picked.keys() & ids) if picked[i] == direct] if direct else []
        for offset in range(0, max(1, min(len(order), max_pages * per_page)), per_page):
            cards = [(i, len(members[groups.get(i, i)])) for i in order[offset:offset+per_page]]
            put(db, f'seo:list:{path}:{offset // per_page + 1}', {**stats, 'cards': cards, 'links': links if not offset else []})
        return stats

    facets = defaultdict(list)
    for slug, base, qs, h1, minimum, noindex in db.execute('SELECT slug,base_slug,qs,h1,min_products,noindex FROM facet_pages ORDER BY volume DESC, slug'):
        facets[base].append((slug, qs, h1, minimum, noindex))
    active_categories = set()
    for cid, slug, name, hide, robots in db.execute('SELECT id,slug,name,noindex,seo_robots FROM categories ORDER BY id').fetchall():
        ids = {i for i, in db.execute('SELECT product_id FROM cat_products WHERE cat_id=?', (cid,)) if i in rows}
        if not ids:
            db.execute('UPDATE categories SET noindex=1 WHERE id=?', (cid,))
            continue
        active_categories.add(slug)
        stats = save(slug, ids, cid)
        if not hide and 'noindex' not in robots and stats['total'] >= 20:
            overview.append(dict(slug=slug, name=name, **stats))
        if not facets[slug]:
            continue
        filters = defaultdict(set)
        for i in ids:
            brand, _, _, disc = rows[i]
            if brand:
                filters['znacka=' + brands.get(brand, '')].add(i)
            if disc >= 10:
                filters['sleva=1'].add(i)
            for key, values in params.get(i, {}).items():
                for value in values:
                    filters[f'p_{key}={value}'].add(i)
        seen = {frozenset(ids)}
        for sub, qs, title, minimum, disabled in sorted(facets[slug], key=lambda f: (f[0] not in hand, f'/{f[0]}/' not in PICKS)):
            match = filters.get(qs, set())
            signature = frozenset(match)
            substats = save(sub, match)
            hide_sub = disabled or len(match) < minimum or signature in seen or (sub in extra and substats['total'] < 3)
            if not hide_sub and sub in hand:
                seen.add(signature)
            db.execute('UPDATE facet_pages SET total=?,noindex=? WHERE slug=?', (len(match), int(hide_sub), sub))
            if qs.startswith('p_model=') and not hide_sub and sub in hand:
                models.append(dict(slug=sub, name=title, base=slug, **substats))
                for i in sorted(match):
                    detail[i].setdefault('models', []).append((sub, title))
    for base in set(facets) - active_categories:
        db.execute('UPDATE facet_pages SET total=0,noindex=1 WHERE base_slug=?', (base,))
    for bid, slug in brands.items():
        ids = [i for i, in db.execute('SELECT product_id FROM brand_products WHERE brand_id=?', (bid,)) if i in rows]
        if ids:
            save('znacka/' + slug, ids)
        else:
            # no carried product → no /znacka/ page on the static site (Free plan, 22. 12.): count 0 also keeps editorial
            # texts (keepPublishedBrandLinks, published = count > 0) from linking it (23. 12.: audit found 404 brand links)
            db.execute('UPDATE brands SET noindex=1, count=0 WHERE id=?', (bid,))
    refresh = linked_variants | {pid for pid, info in detail.items() if 'models' in info} | picked.keys()
    put(db, 'seo:refresh', sorted(refresh))
    for pid, info in detail.items():
        put(db, f'seo:detail:{pid}', info)
    put(db, 'seo:sizes', sizes)
    put(db, 'seo:overview', sorted(overview, key=lambda x: -x['total']))
    put(db, 'seo:models', sorted(models, key=lambda x: -x['count']))
    print(f'SEO: {len(sizes)} listings, {len(groups)} grouped variants, {len(models)} model pages')
    return selected


def validate_xml(path, body):
    """Reject an HTML response, empty chunks, repeated URLs and external or invalid locations before publishing."""
    from xml.etree import ElementTree as ET
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    index = path == '/sitemap_index.xml'
    root = ET.fromstring(body)
    if root.tag != ns + ('sitemapindex' if index else 'urlset') or not 1 <= len(root) <= 50000:
        raise ValueError(f'Bad or empty sitemap: {path}')
    urls = []
    for item in root:
        loc = item.findtext(ns + 'loc', '')
        if item.tag != ns + ('sitemap' if index else 'url') or not re.fullmatch(r'https://sporteka\.cz/[^?#\s]*', loc):
            raise ValueError(f'Invalid location in {path}')
        if index and not re.fullmatch(r'https://sporteka\.cz/[\w-]+\.xml', loc):
            raise ValueError(f'Invalid child sitemap in {path}')
        if item.find(ns + 'lastmod') is not None:
            date.fromisoformat(item.findtext(ns + 'lastmod'))
        urls.append(loc)
    if len(set(urls)) != len(urls):
        raise ValueError(f'Duplicate URL in {path}')
    return urls


def inspect_selection(requests, headers, site, previous):
    """Read Google's indexed version, separate from live HTTP checks. Retain the last six snapshots in encrypted state."""
    import time
    results = {}
    deadline = time.monotonic() + 240
    errors = 0
    today = date.today()
    if any((today - date.fromisoformat(day)).days in range(7) and len(rows) == len(PICKS) for day, rows in previous.items()):
        return previous
    with requests.Session() as session:
        for path in sorted(PICKS):
            if time.monotonic() >= deadline or errors >= 5:
                break
            try:
                response = session.post('https://searchconsole.googleapis.com/v1/urlInspection/index:inspect',
                                        headers=headers, timeout=12, allow_redirects=False,
                                        json={'siteUrl': site, 'inspectionUrl': 'https://sporteka.cz' + path, 'languageCode': 'cs-CZ'})
                if response.status_code in (401, 403, 429):
                    print(f'::warning::Index inspection HTTP {response.status_code}, stopping for this run')
                    break
                response.raise_for_status()
                row = response.json()['inspectionResult']['indexStatusResult']
                results[path] = {k: row.get(k) for k in ('verdict', 'coverageState', 'indexingState', 'pageFetchState',
                                                         'lastCrawlTime', 'googleCanonical', 'userCanonical')}
            except (requests.RequestException, ValueError, KeyError, TypeError):
                errors += 1
            time.sleep(.15)
    print(f'URL Inspection: {len(results)}/{len(PICKS)} responses. Details saved only in encrypted state.')
    if results:
        indexed = sum(row.get('verdict') == 'PASS' for row in results.values())
        canonical = sum(bool(row.get('googleCanonical')) and row['googleCanonical'] != 'https://sporteka.cz' + path
                        for path, row in results.items())
        print(f'URL Inspection: {indexed} PASS, {canonical} different Google canonicals, {len(PICKS) - len(results)} unknown.')
    if len(results) < len(PICKS):
        print('::warning::Partial index inspection. Missing results are unknown.')
    if results:
        previous[today.isoformat()] = results
    return {day: previous[day] for day in sorted(previous)[-6:]}
