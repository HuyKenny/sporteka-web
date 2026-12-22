"""Regression tests on the actual SQLite schema. No production state, network or credentials."""
import json
import sqlite3
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import seo_catalog as seo
import staticky

HIT = 'alpine-pro-iretam-panska-lyzarska-bunda-khaki'


def fixture(db):
    db.executescript((ROOT / 'migrations/0001_init.sql').read_text().split('CREATE VIRTUAL TABLE')[0])
    db.executemany('INSERT INTO categories(id,slug,name,count_total,count_direct) VALUES (?,?,?,?,?)',
                   [(1,'lyzarske-bundy','Lyžařské bundy',64,64), (2,'tenisky','Tenisky',9,9)])
    db.execute("INSERT INTO slugs SELECT slug,'category',id FROM categories")
    db.executemany('INSERT INTO brands(id,slug,name,count,noindex) VALUES (?,?,?,?,?)',
                   [(1,'kilpi','Kilpi',50,1),(2,'alpine-pro','Alpine Pro',14,0),(3,'nike','Nike',9,0)])
    for i in range(1,74):
        pid = 1700000 if i == 73 else i
        brand = 1 if i<=50 else 2 if i<=64 else 3
        cat = 1 if i<=64 else 2
        name = f'Kilpi Test{i} černá' if brand == 1 else f'Alpine Pro Bundy{i} zelená' if brand == 2 else f'Nike Air Max {i} Blue'
        if i in (1,2):
            name = 'Pánská lyžařská bunda Kilpi Hyder ' + ('modrá' if i == 1 else 'černá')
        if i == 51:
            name = 'Alpine Pro Iretam pánská lyžařská bunda khaki'
        slug = HIT if i==51 else seo.slugify(name)
        price = 1000 + i*10
        db.execute("""INSERT INTO products(id,slug,name,brand_id,primary_cat,min_price,max_price,offer_count,shop_count,best_offer_id,
            created_at,updated_at,noindex,in_stock,pop,best_domain) VALUES (?,?,?,?,?,?,?,1,1,?,'2026-10-01','2026-10-02',?,1,?,'shop.example')""",
            (pid,slug,name,brand,cat,price,price,pid,int(i==51),500-i))
        db.execute("INSERT INTO offers(id,product_id,feed,unique_id,domain,price,target_url,go_slug,updated_at,delivery_price,sizes) VALUES (?,?,'f',?,'shop.example',?,'https://shop.example/',?,'2026-11-02',?,?)",
                   (pid,pid,str(pid),price,slug,0 if i==51 else None,'["XL"]'))
        db.execute("INSERT INTO slugs VALUES (?,'product',?)",(slug,pid))
        db.execute("INSERT INTO cat_products VALUES (?,'2026-10-01',?,1,?,?,0)",(cat,pid,price,500-i))
        db.execute("INSERT INTO brand_products VALUES (?,'2026-10-01',?)",(brand,pid))
        db.execute("INSERT INTO product_params VALUES (?,'pro','Pánské')",(pid,))
        if brand == 3:
            db.execute("INSERT INTO product_params VALUES (?,'model','Nike Air Max')",(pid,))
    db.executemany("""INSERT INTO facet_pages(id,slug,base_slug,qs,h1,seo_title,seo_desc,total) VALUES (?,?,?,?,?,'','',?)""",
        [(1,'kilpi-lyzarska-bunda','lyzarske-bundy','znacka=kilpi','Kilpi lyžařská bunda',50),
         (2,'damske-tenisky','tenisky','p_pro=damske','Dámské tenisky',9),
         (3,'nike-air-max','tenisky','p_model=nike-air-max','Nike Air Max',9),
         (4,'panske-tenisky','tenisky','p_pro=panske','Pánské tenisky',9)])
    db.execute("DELETE FROM product_params WHERE product_id=1700000 AND key='model'")
    db.commit()


class Catalogue(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        fixture(self.db)
        seo.prepare(self.db,24,100)

    def tearDown(self):
        self.db.close()

    def get(self,key):
        return json.loads(self.db.execute("SELECT value FROM site_cache WHERE key=?",('seo:'+key,)).fetchone()[0])

    def test_sitemap(self):
        self.assertEqual(len(seo.PICKS),268)
        self.assertEqual(self.get('parts'),[0,1])
        self.assertEqual(self.get('map:0'),[[HIT,'2026-11-02']])
        self.assertEqual(len(self.get('map:1')),72)
        self.assertEqual(len({s for n in self.get('parts') for s,_ in self.get('map:'+str(n))}),73)
        self.db.execute('UPDATE offers SET active=0 WHERE product_id=51')
        with patch.object(seo,'BATCH',24):
            seo.sitemap_parts(self.db)
        self.assertEqual(self.get('parts'),[1,2,3])
        self.assertEqual(list(staticky.product_maps(self.db)),[f'/product-sitemap{i}.xml' for i in (1,2,3)])

    def test_distinct_pages(self):
        pages = [self.get('list:lyzarske-bundy:'+str(n)) for n in range(1,4)]
        self.assertEqual(pages[0]['total'],63)
        self.assertEqual(pages[0]['median'],1330)
        cards = [i for page in pages for i,count in page['cards']]
        self.assertEqual(len(set(cards)),63)
        self.assertIn(51,cards[:24])
        self.assertIn((1,2),[tuple(c) for page in pages for c in page['cards']])
        self.assertNotIn(2,cards)
        self.assertEqual(self.get('detail:1')['variants'][0][2],1020)
        self.assertTrue(all(i <= 50 for i,_ in self.get('list:kilpi-lyzarska-bunda:1')['cards']))
        self.assertEqual(self.get('list:damske-tenisky:1')['total'],0)
        self.assertEqual(dict(self.db.execute("SELECT slug,noindex FROM facet_pages WHERE noindex=1")),{'damske-tenisky':1,'panske-tenisky':1})
        self.assertEqual(self.get('detail:65')['models'][0][0],'nike-air-max')

    def test_model_boundaries(self):
        def key(name, sex='damske'):
            return seo.family(name,1,2,(sex,),'nike')
        self.assertIsNone(key('Nike bunda černá'))
        self.assertNotEqual(key('Nike Pegasus 41 black'),key('Nike Pegasus 42 blue'))
        self.assertNotEqual(key('Nike Pegasus 41 black'),key('Nike Pegasus 41 blue','panske'))
        self.assertEqual(key('Nike Pegasus 41 black'),key('Nike Pegasus 41 blue'))

    def test_missing_stock_and_mixed_visibility(self):
        self.db.execute('UPDATE products SET noindex=1 WHERE brand_id=2')
        self.db.execute('UPDATE offers SET stock=-1 WHERE product_id=51')
        seo.prepare(self.db,24,100)
        self.assertEqual(self.get('parts'), [1])
        self.assertNotIn(HIT, {slug for slug,_ in self.get('map:1')})
        self.assertTrue(any(i>50 for i,_ in self.get('list:lyzarske-bundy:1')['cards']))
        self.assertTrue(all(i<=50 for i,_ in self.get('list:lyzarske-bundy:1')['cards'][:8]))

    def test_discovery_limits_and_retention(self):
        self.db.execute("UPDATE products SET noindex=1,image='https://shop.example/photo.jpg'")
        for key in ('material','typ'):
            self.db.execute("INSERT INTO product_params SELECT id,?,'test' FROM products",(key,))
        self.db.execute("UPDATE offers SET stock=0 WHERE id=3")
        self.db.execute("UPDATE offers SET active=0 WHERE id=4")
        self.db.execute("UPDATE offers SET target_url='' WHERE id=5")
        self.db.execute("UPDATE products SET image='' WHERE id=6")
        self.db.execute("DELETE FROM product_params WHERE product_id=7 AND key<>'pro'")
        self.db.execute("DELETE FROM slugs WHERE ref_id=8 AND kind='product'")
        old = 'kilpi-test40-cerna'
        yesterday = (date.today()-timedelta(days=1)).isoformat()
        selected = seo.prepare(self.db,24,100,previous={old:yesterday})
        self.assertEqual(selected[old],yesterday)
        self.assertEqual(len(selected),seo.DISCOVERY_LIMIT + 9)
        self.assertEqual(sum('hyder' in slug for slug in selected),1)
        self.assertFalse(any(f'kilpi-test{i}-cerna' in selected for i in range(3,9)))
        self.assertEqual(set(selected), {slug for slug,_ in self.get('map:1')})
        self.assertEqual(self.get('map:0')[0][0],HIT)
        self.assertIn(old, {slug for slug,_ in self.get('list:lyzarske-bundy:1')['links']})
        self.db.execute("UPDATE products SET noindex=1")
        expired = (date.today()-timedelta(days=91)).isoformat()
        selected = seo.prepare(self.db,24,100,previous={old:expired})
        self.assertNotIn(old,selected)

    def test_search_demand_and_colors(self):
        self.db.execute("UPDATE products SET noindex=1,image='https://shop.example/photo.jpg'")
        self.db.execute("INSERT INTO product_params SELECT id,'material','test' FROM products")
        self.db.execute("UPDATE offers SET stock=-1 WHERE id=3")
        first = self.db.execute("SELECT slug FROM products WHERE id=1").fetchone()[0]
        selected = seo.prepare(self.db,24,100,{'/'+first+'/', '/kilpi-test3-cerna/','/kilpi-test6-cerna/'},previous={})
        self.assertFalse(any('hyder' in slug for slug in selected))
        actual = {s for s,_ in self.get('map:1')}
        self.assertIn(first,actual)
        self.assertIn('kilpi-test6-cerna',actual)
        self.assertNotIn('kilpi-test3-cerna',actual)
        self.assertNotIn('kilpi-test4-cerna',actual)

    def test_render_copy_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp, patch.multiple(
                staticky, STATE=Path(tmp)/'state.db', CATALOG=Path(tmp)/'render.db', LIVE=Path(tmp)/'live.db'):
            live = sqlite3.connect(staticky.LIVE)
            fixture(live)
            live.execute("UPDATE products SET noindex=1 WHERE id=8")
            live.execute("UPDATE products SET image='https://shop.example/item.jpg' WHERE id=4")
            live.execute("INSERT INTO product_params VALUES (4,'velikost','XL'),(4,'velikost','L'),(4,'material','test')")
            live.commit()
            live.close()
            state = staticky.state()
            state.execute("INSERT INTO meta VALUES ('gsc_end',date('now'))")
            state.execute("INSERT INTO gsc VALUES ('/kilpi-test8-cerna/',10,0)")
            state.commit()
            staticky.prepare(state)
            rendered = sqlite3.connect(staticky.CATALOG)
            self.assertEqual(dict(rendered.execute("SELECT id,noindex FROM products WHERE id IN (4,5,8,51)")),
                             {4:0,5:1,8:0,51:0})
            rendered.close()
            first = dict(state.execute('SELECT slug,since FROM discovery'))
            self.assertEqual(set(first),{'kilpi-test4-cerna'})
            state.execute("UPDATE meta SET value=date('now','-30 days') WHERE key='gsc_end'")
            state.commit()
            staticky.prepare(state)
            self.assertEqual(first,dict(state.execute('SELECT slug,since FROM discovery')))
            state.close()
            rendered = sqlite3.connect(staticky.CATALOG)
            self.assertEqual(dict(rendered.execute("SELECT id,noindex FROM products WHERE id IN (4,5,8)")),
                             {4:0,5:0,8:0})
            rendered.close()

    def test_free_fit(self):
        # Workers Free: noindex products leave the static site; a shard over the budget loses its least valuable products,
        # never one with impressions; listing pagination follows the products left
        with tempfile.TemporaryDirectory() as tmp, patch.multiple(
                staticky, STATE=Path(tmp)/'state.db', CATALOG=Path(tmp)/'render.db', LIVE=Path(tmp)/'live.db',
                CLIENT=Path(tmp)/'client', KEEP=Path(tmp)/'keep', FILE_BUDGET=30):
            live = sqlite3.connect(staticky.LIVE)
            fixture(live)
            live.execute("UPDATE products SET noindex=1 WHERE id IN (60,61)")
            live.commit()
            live.close()
            state = staticky.state()
            state.executemany('INSERT INTO shards VALUES (?,?)', [('k','s01'),('_','s02'),('a','s03'),('n','s04')])
            state.execute("INSERT INTO gsc VALUES ('/kilpi-test8-cerna/',10,0)")
            state.commit()
            staticky.prepare(state)
            r = sqlite3.connect(staticky.CATALOG)
            hidden = {i for i, in r.execute('SELECT id FROM products WHERE status=?', (staticky.HIDDEN,))}
            self.assertTrue({60, 61} <= hidden)
            self.assertEqual([s for s, in r.execute("SELECT slug FROM products WHERE status='publish' AND slug GLOB 'kilpi-*'")],
                             ['kilpi-test8-cerna'])
            r.close()
            m = dict(state.execute('SELECT prefix, shard FROM shards'))
            cnt, _ = staticky.shard_counts(m)
            self.assertLessEqual(cnt['s01'], 30)
            paths = {p for p, _ in staticky.all_paths()}
            self.assertNotIn('/kilpi-test9-cerna/', paths)
            self.assertIn('/znacka/kilpi/', paths)          # one product left: page 1 only
            self.assertNotIn('/znacka/kilpi/page/2/', paths)
            self.assertIn('/kilpi-test8-cerna/', paths)
            state.close()

    def test_featured_offers_and_alternatives(self):
        self.assertEqual(len(set(seo.FEATURED)),40)
        self.assertTrue(set(seo.FEATURED).issubset(seo.PICKS))
        self.assertEqual(self.get('home'),[51])
        self.assertEqual([x[2] for x in self.get('detail:51')['alternatives']], [1500,1520])
        self.assertEqual([x[2] for x in self.get('detail:1')['alternatives']], [1030])
        self.db.execute("UPDATE offers SET stock=-1 WHERE id=51")
        self.db.execute("UPDATE product_params SET value='Dámské' WHERE key='pro' AND product_id=3")
        self.db.execute("UPDATE products SET noindex=1 WHERE id=4")
        seo.prepare(self.db,24,100)
        self.assertEqual(self.get('home'),[])
        self.assertNotIn(HIT,{slug for slug,_ in self.get('map:1')})
        self.assertEqual([x[2] for x in self.get('detail:1')['alternatives']], [1050])
        self.assertEqual([x[2] for x in self.get('detail:64')['alternatives']], [1630])

    def test_rollout(self):
        self.assertTrue({1,51,65}.issubset(self.get('refresh')))
        state = sqlite3.connect(':memory:')
        state.execute('CREATE TABLE files (path TEXT PRIMARY KEY, kind TEXT, shard TEXT)')
        state.execute("INSERT INTO files VALUES ('/lyzarske-bundy/page/4/', 'listing', 'main')")
        state.execute("INSERT INTO files VALUES ('/test/', 'product', 'main')")
        staticky.sync_listings(state, self.db, {'l':'s01'})
        pages = dict(state.execute('SELECT path, shard FROM files'))
        self.assertNotIn('/lyzarske-bundy/page/4/',pages)
        self.assertEqual(pages['/lyzarske-bundy/page/3/'],'s01')
        self.assertEqual(pages['/test/'],'main')
        state.close()

    def test_model_guides(self):
        import parametry
        guides = json.loads(seo.MODEL_GUIDES.read_text())
        self.assertEqual(len(guides), 10)
        self.assertTrue(set(guides).isdisjoint(json.loads((ROOT/'src/texts/fasety.json').read_text())))
        for slug, guide in guides.items():
            name, base, *_ = next(m for m in parametry.MODELS if seo.slugify(m[0]) == slug)
            self.assertIn(('model', name), parametry.models(name.lower(), {base}))
            self.assertNotIn(('model', name), parametry.models(name.lower(), {'sportovni-obleceni'}))
            self.assertTrue(json.loads(guide['faq_json'])[0]['a'])
            self.assertIn('https://', guide['guide_html'])
        for title, wrong in [('salomon speedcross 60','Salomon Speedcross 6'),
                             ('asics gel nimbus 28','Asics Gel-Nimbus 27'),
                             ('tenisky shox tl','Nike Shox TL'),
                             ('new balance 530 sleva 1000','New Balance 1000')]:
            self.assertNotIn(('model', wrong), parametry.models(title, {'sportovni-obuv'}))

    def test_new_model_landing(self):
        import fasety
        self.db.execute("DELETE FROM facet_pages")
        self.db.execute("DELETE FROM product_params WHERE key='model'")
        self.db.execute("INSERT INTO product_params SELECT id,'model','Nike Shox' FROM products WHERE id BETWEEN 65 AND 72")
        self.db.execute("INSERT INTO product_params SELECT id,'model','Nike Shox TL' FROM products WHERE id BETWEEN 65 AND 70")
        with patch.object(fasety, 'MIN_RESULT', 2), patch.object(fasety,'load_kw',return_value=({'nike shox tl':350,'nike shox':1000}, {})):
            fasety.generate(self.db)
        seo.prepare(self.db,24,100)
        self.assertEqual({m['slug']:m['total'] for m in self.get('models')}, {'nike-shox':8,'nike-shox-tl':6})
        self.db.execute("UPDATE products SET name='Nike Shox TL Black' WHERE id BETWEEN 65 AND 70")
        seo.prepare(self.db,24,100)
        self.assertNotIn('nike-shox-tl', {m['slug'] for m in self.get('models')})

    def test_category_takes_precedence_over_old_facet(self):
        import fasety
        slug = 'detske-inline-brusle'
        self.db.execute('UPDATE categories SET slug=? WHERE id=1', (slug,))
        self.db.execute("UPDATE slugs SET slug=? WHERE kind='category' AND ref_id=1", (slug,))
        self.db.execute("UPDATE facet_pages SET slug=?, base_slug='tenisky',qs='p_model=nike-air-max' WHERE id=1", (slug,))
        with patch.object(fasety, 'MIN_RESULT', 0), patch.object(fasety,'load_kw',return_value=({'nike air max':400}, {})):
            fasety.generate(self.db)
        self.assertIsNone(self.db.execute("SELECT id FROM facet_pages WHERE slug=?", (slug,)).fetchone())
        # Also exercise a fast web rollout from an older mirror without a catalogue rebuild.
        self.db.execute('''INSERT INTO facet_pages (id,slug,base_slug,qs,h1,seo_title,seo_desc,total)
            VALUES (100,?,'tenisky','p_model=nike-air-max','Dětské brusle','','',8)''',(slug,))
        seo.prepare(self.db,24,100)
        self.assertEqual(self.get('list:'+slug+':1')['total'],63)
        self.assertEqual(list(staticky.listing_paths(self.db)).count(('/'+slug+'/', 'listing')), 1)
        self.assertIsNone(self.db.execute("SELECT id FROM facet_pages WHERE slug=?", (slug,)).fetchone())

    def test_preflight_blocks_duplicate_across_maps(self):
        ns = 'http://www.sitemaps.org/schemas/sitemap/0.9'
        index = f'<sitemapindex xmlns="{ns}">' + ''.join(
            f'<sitemap><loc>https://sporteka.cz/{name}-sitemap.xml</loc></sitemap>' for name in ('category','page')) + '</sitemapindex>'
        def fetch(path):
            body = f'<urlset xmlns="{ns}"><url><loc>https://sporteka.cz/tenisky/</loc></url></urlset>'
            return (200, index if path == '/sitemap_index.xml' else body, '')
        with patch.object(staticky,'fetch',side_effect=fetch), self.assertRaisesRegex(ValueError,'repeated across'):
            staticky.check_sitemaps()

    def test_xml(self):
        url = '<url><loc>https://sporteka.cz/tenisky/</loc></url>'
        def validate(s):
            return seo.validate_xml('/product-sitemap1.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+s+'</urlset>')
        self.assertEqual(validate(url),['https://sporteka.cz/tenisky/'])
        for bad in ('',url+url,url.replace('sporteka.cz','example.com'),'<html/>'):
            with self.assertRaises(ValueError):
                validate(bad)


if __name__ == '__main__':
    unittest.main()
