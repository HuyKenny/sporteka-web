#!/usr/bin/env python3
"""sporteka.cz — eHub / AffiliatePort XML product feeds (Google Merchant RSS and Heureka SHOPITEM)
-> data/cj/<shop id>.jsonl.gz in the same slim shape as scripts/cj-stahni.py (katalog.py reads them via obchody.json, source "xml").

    scripts/xml-feedy-stahni.py                 # all shops in data/feedy.json, sequentially
    scripts/xml-feedy-stahni.py eh-6bb9cb0e     # just one shop (id from data/feedy.json)

data/feedy.json (gitignored; feed URLs of Mergado/shopycrm carry tokens):
  feeds[]:        {id, name, domain, url, a_aid, a_bid}  eHub shop: link = click.php?a_aid&a_bid&desturl=<urlencoded product url>
                  (a feed link that already is a click.php / tracking link is kept as is)
  affiliateport[]: {id, name, domain, offer, asset}      tracked links come from the feed itself; the key is read from
                  credentials/.affiliateport-credentials.env (never written to disk elsewhere or logged)
                  dognet[]: {id, name, domain, url, chid}  Dognet partner feeds (Heureka / Google XML, bare product URLs);
                  link = https://go.dognet.com/?chid=<chid>&url=<urlencoded product url> (a feed link that already is a go.dognet.com link is kept)
                  tradedoubler[]: {id, name, domain, url}  TradeDoubler product API (products.json;page=1;pageSize=..;fid=..?token=..): paged JSON, the
                  offer's productUrl already is the tracking link (pdt.tradedoubler.com/click?...url(<product url>)), kept as is
data/feedy-extra.json (gitignored, secret SPT_FEEDY_EXTRA_JSON in Actions): same layout, its lists are appended to data/feedy.json (an id already there is replaced);
used for feeds added after the main secret was created (the secret cannot be read back to edit it).
"format": "csv" in a feeds[] entry: pipe-delimited export (Channelpilot / AboutYou: one row per size variant, columns Product ID | Product variant ID |
category_path | Title | Brand | Deeplink1 | ImgUrl.. | search_price | price_old | Size | stock_status ...), streamed line by line.
"sport_only": true keeps only sport-ish items of brands in the catalogue (sub-brands like "ADIDAS PERFORMANCE" / "Nike Sportswear" count as their brand).
"enabled": false in a feeds[] entry skips that shop (not sport).
alza[]: {id, name, domain, url, idp, banner_id, include_pt, exclude_pt, assume_czk}  Alza Google feed; every link is rewritten to our idp/banner_id; include_pt / exclude_pt = regexes on product_type.
A failed download keeps the previous file (same for a feed that shrank below half of the last run).
"""
import csv
import gzip
import io
import os
import json
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import parse_qsl, quote, unquote, urlencode, urlparse, urlsplit, urlunsplit
from xml.etree import ElementTree as ET

APP = Path(__file__).resolve().parent.parent
ROOT = Path(os.environ.get("SPT_ROOT") or "/home/kenny/ai")
OUTDIR = APP / "data/cj"
UA = "SportekaFeed/1.0 (+https://sporteka.cz)"
FAILED = OUTDIR / "_failed.json"   # ids whose download failed in this run; read by feedy-kontrola.py
failed = []
# The Actions step stops at 30 min and kills the run mid-file, before _failed.json is written (22. 12. 2026): stop starting
# new shops after this many minutes instead; the shops left keep their previous file.
DEADLINE = time.monotonic() + float(os.environ.get("XML_FEEDS_MAX_MINUTES", "25")) * 60


def out_of_time(shop):
    if time.monotonic() < DEADLINE:
        return False
    print(f"{shop['id']} {shop.get('name', '')}: time budget used up, keeping the previous file", file=sys.stderr)
    failed.append(shop["id"])
    return True
AP_PARTNER = "5453"   # AffiliatePort partner id (public: part of every tracking link)
EHUB_CLICK ="https://ehub.cz/system/scripts/click.php?a_aid={aid}&a_bid={bid}&desturl="


def env_file(name):
    env = {}
    for line in open(ROOT / "credentials" / name):
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            env[k] = v.strip().strip("\"'")
    return env


def price_of(s):
    """('1 200,00 CZK') -> (1200.0, 'CZK'); currency '' when the feed gives none (Heureka feeds are CZK)."""
    s = (s or "").strip()
    cur = (re.findall(r"[A-Za-z]{3}", s) or [""])[0].upper()
    n = re.sub(r"[^\d,.]", "", s)
    if "," in n and "." in n:
        n = n.replace(",", "")
    n = n.replace(",", ".")
    try:
        return float(n), cur
    except ValueError:
        return 0.0, cur


def sex_of(v, age=""):
    t = f"{v} {age}".lower()
    if re.search(r"kids|child|d[ěe]t|junior|chlap|d[ií]vk|boy|girl", t):
        return "kids"
    men, women = bool(re.search(r"\bmale\b|p[áa]nsk|mu[žz]|\bmen\b", t)), bool(re.search(r"female|d[áa]msk|[žz]en|women", t))
    if "unisex" in t or (men and women):
        return "unisex"
    return "male" if men else "female" if women else ""


def local(tag):
    return tag.rsplit("}", 1)[-1]


_CTRL = bytes(c for c in range(32) if c not in (9, 10, 13))


class CleanStream:
    """File-like wrapper that drops C0 control bytes: one Exisport description holds a stray \\x06 and the whole 90 MB feed fails to parse."""
    def __init__(self, resp):
        self.resp = resp

    def read(self, n=-1):
        return self.resp.read(n).translate(None, _CTRL)


def items(resp):
    """Stream (kind, dict) per product: tags without namespace, repeated tags collected into lists."""
    for _, el in ET.iterparse(CleanStream(resp), events=("end",)):
        t = local(el.tag)
        if t not in ("item", "SHOPITEM", "entry"):
            continue
        d = {}
        for ch in el:
            k = local(ch.tag)
            if k == "PARAM":
                d.setdefault("PARAM", []).append(((ch.findtext("PARAM_NAME") or "").strip().lower(), (ch.findtext("VAL") or "").strip()))
            else:
                d.setdefault(k, []).append((ch.text or "").strip())
        el.clear()
        yield ("heureka" if t == "SHOPITEM" else "google"), d


csv.field_size_limit(10 ** 8)


def items_csv(resp, brand_ok=None):
    """Stream ("google", dict) per row of a pipe-delimited export; the dict uses the Google Merchant tag names the rest of convert() reads.
    brand_ok(brand) skips rows of other brands before anything is built (the AboutYou export has ~2 million rows)."""
    lines = (raw.decode("utf-8", "replace").translate({c: None for c in range(32) if c not in (9, 10, 13)}) for raw in resp)
    rd = csv.reader(lines, delimiter="|")
    head = next(rd)
    ix = {h: i for i, h in enumerate(head)}

    def col(row, name):
        i = ix.get(name)
        return row[i].strip() if i is not None and i < len(row) else ""
    for row in rd:
        if len(row) < len(head) // 2:
            continue
        brand = col(row, "Brand")
        if brand_ok and not brand_ok(brand):
            continue
        price, old = col(row, "search_price"), col(row, "price_old")
        try:
            sale = old and float(old) > float(price)
        except ValueError:
            sale = False
        path = " > ".join(x for x in (col(row, f"{n}_category") for n in ("1st", "2nd", "3rd", "4th", "5th")) if x) or col(row, "category_path")
        d = {"id": [col(row, "Product variant ID")], "item_group_id": [col(row, "Product ID")], "title": [col(row, "Title")], "link": [col(row, "Deeplink1")],
             "image_link": [col(row, "ImgUrl")], "additional_image_link": [col(row, f"ImgUrlP{k}") for k in range(2, 7) if col(row, f"ImgUrlP{k}")],
             "availability": ["in stock" if col(row, "stock_status").lower() == "in stock" else "out of stock"],
             "price": [f"{old} {col(row, 'Currency')}" if sale else f"{price} {col(row, 'Currency')}"],
             "sale_price": [f"{price} {col(row, 'Currency')}"] if sale else [], "product_type": [path], "description": [col(row, "Description")],
             "brand": [brand], "gtin": [col(row, "EAN")], "mpn": [col(row, "SKU")], "color": [col(row, "Color")], "size": [col(row, "Size")],
             "gender": [col(row, "Gender")], "age_group": [col(row, "age_group")], "material": [col(row, "Material")]}
        yield "google", d


def one(d, k, default=""):
    v = d.get(k)
    return v[0] if v else default


def sport_filter():
    """Fashion shops (Spartoo): only sport-ish items of brands already in the catalogue (katalog.py's SPORTY regex).
    Returns (item test, brand test); a brand with a sport suffix ("ADIDAS PERFORMANCE") counts as its brand."""
    import sqlite3
    sys.path.insert(0, str(APP / "scripts"))
    import kategorie as K
    live = next((APP / 'data' / f for f in ('live-production.db', 'live-staging.db') if (APP / 'data' / f).exists()), None)
    if live is None:                       # first run without any state: nothing to match brands against, take no fashion items
        return (lambda rec: False), (lambda b: False)
    db = sqlite3.connect(f"file:{live}?mode=ro", uri=True)
    brands = {re.sub(r"[^a-z0-9]", "", K.fold(n)) for (n,) in db.execute("SELECT name FROM brands")}
    sub = re.compile(r"\s+(performance|originals|sportswear|sport|running|golf|training|football|basketball|tennis|skateboarding|kids|junior|jordan)\s*$", re.I)

    def brand_ok(b):
        k = re.sub(r"[^a-z0-9]", "", K.fold(b))
        return k in brands or re.sub(r"[^a-z0-9]", "", K.fold(sub.sub("", b))) in brands
    def resolve(b):
        """The catalogue's spelling of a sub-brand ("ADIDAS PERFORMANCE" -> "ADIDAS"), the brand unchanged otherwise."""
        s = sub.sub("", b)
        return s if s != b and re.sub(r"[^a-z0-9]", "", K.fold(s)) in brands and re.sub(r"[^a-z0-9]", "", K.fold(b)) not in brands else b
    brand_ok.resolve = resolve
    return (lambda rec: brand_ok(rec["b"]) and bool(K.SPORTY.search(K.fold(rec["t"] + " " + " ".join(rec["pt"]))))), brand_ok


def convert(shop, resp, link_of):
    keep, brand_ok = sport_filter() if shop.get("sport_only") else (None, None)
    seen, n, kept = set(), 0, 0
    tmp = OUTDIR / f"{shop['id']}.tmp"
    with gzip.open(tmp, "wt", encoding="utf-8") as out:
        for kind, d in (items_csv(resp, brand_ok) if shop.get("format") == "csv" else items(resp)):
            n += 1
            if kind == "google":
                pid, title, url, img = one(d, "id"), one(d, "title"), one(d, "link"), one(d, "image_link")
                if one(d, "availability", "in stock").lower().replace("_", " ") not in ("in stock", "instock", "preorder", "backorder"):
                    continue
                price, cur = price_of(one(d, "price"))
                sale, scur = price_of(one(d, "sale_price"))
                if shop.get("assume_czk") and not cur:           # Alza prints "209.00" without a currency code
                    cur = "CZK"
                if not cur or cur != "CZK" or (sale and scur not in ("", "CZK")):
                    continue
                path = one(d, "product_type") or one(d, "google_product_category")
                rec = {"g": one(d, "item_group_id") or pid, "d": one(d, "description"), "b": one(d, "brand"), "ean": one(d, "gtin"), "mpn": one(d, "mpn"),
                       "gpc": one(d, "google_product_category"), "imgs": d.get("additional_image_link", [])[:6], "col": one(d, "color"), "size": one(d, "size"),
                       "sex": sex_of(one(d, "gender"), one(d, "age_group")), "mat": one(d, "material")}
            else:
                pid, title, url, img = one(d, "ITEM_ID"), one(d, "PRODUCTNAME") or one(d, "PRODUCT"), one(d, "URL"), one(d, "IMGURL")
                price, cur = price_of(one(d, "PRICE_VAT") or one(d, "PRICE"))
                sale = 0.0
                params = {k: v for k, v in d.get("PARAM", [])}
                path = one(d, "CATEGORYTEXT").replace("|", " > ")
                size = next((v for k, v in params.items() if "velikost" in k or k == "size"), "")
                rec = {"g": one(d, "ITEMGROUP_ID") or pid, "d": one(d, "DESCRIPTION"), "b": one(d, "MANUFACTURER"), "ean": one(d, "EAN"), "mpn": one(d, "PRODUCTNO"),
                       "gpc": "", "imgs": d.get("IMGURL_ALTERNATIVE", [])[:6], "col": next((v for k, v in params.items() if "barva" in k or "color" in k), ""),
                       "size": size, "sex": sex_of(next((v for k, v in params.items() if "pohlav" in k or "gender" in k), "")),
                       "mat": next((v for k, v in params.items() if "materi" in k), "")}
            if shop.get("include_pt") and not re.search(shop["include_pt"], path):      # feed category allowlist / blocklist (Alza: sport only)
                continue
            if shop.get("exclude_pt") and re.search(shop["exclude_pt"], path):
                continue
            if not (pid and title and url and img and price > 0) or pid in seen:
                continue
            seen.add(pid)
            if "productserve.com" in img:                    # Awin image proxy (200 px): the original file sits in its url= parameter
                m_img = re.search(r"[?&]url=(?:ssl%3A|ssl:)?([^&]+)", img.replace("&amp;", "&"))
                if m_img:
                    img = "https://" + unquote(m_img.group(1))
            if shop.get("format") == "csv":
                nb = brand_ok.resolve(rec["b"]) if brand_ok else rec["b"]
                if nb != rec["b"] and title.upper().startswith(rec["b"].upper()):
                    title = nb + title[len(rec["b"]):]      # "ADIDAS PERFORMANCE Sportovní boty 'X'" -> "ADIDAS Sportovní boty 'X'"
                rec["b"] = nb
                rec["size"] = re.sub(r"x[^\d]*střih.*$", "", rec["size"]).strip()      # "140xregular střih" -> "140"
            plain, go = link_of(url)
            if not go:
                continue
            rec.update({"id": pid, "t": title, "d": re.sub(r"<[^>]+>", " ", rec["d"])[:900], "pt": [re.sub(r"\s*[>|/]\s*", " > ", path).strip()],
                        "p": str(max(price, sale)), "cur": "CZK", "sp": str(sale) if sale and sale < price else "", "img": img, "age": "", "url": plain, "go": go, "upd": "",
                        "seller": "", "ship": ""})
            if rec["sp"]:
                rec["p"] = str(price)
            if keep and not keep(rec):
                continue
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            kept += 1
    return tmp, n, kept


def run(shop, url, link_of):
    if out_of_time(shop):
        return 0
    dest = OUTDIR / f"{shop['id']}.jsonl.gz"
    prev = 0
    if dest.exists():
        prev = sum(1 for _ in gzip.open(dest, "rt", encoding="utf-8"))
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=180) as resp:
                tmp, n, kept = convert(shop, resp, link_of)
            break
        except Exception as e:  # network / XML errors: keep the old file
            last = f"{type(e).__name__}: {str(e)[:80]}".replace(url, "<url>")
            time.sleep(5 * (attempt + 1))
    else:
        print(f"{shop['id']} {shop['name']}: FAILED ({last}), keeping the previous file", file=sys.stderr)
        failed.append(shop["id"])
        return 0
    if kept == 0 or (prev and kept < prev * 0.5):
        tmp.unlink(missing_ok=True)
        print(f"{shop['id']} {shop['name']}: {kept} of {n} (previous {prev}) — kept the previous file", file=sys.stderr)
        return prev
    tmp.replace(dest)
    print(f"{shop['id']} {shop['name']}: {n} items, {kept} kept", file=sys.stderr)
    return kept


TD_WINDOW = 1000   # the API answers offset + pageSize <= 1000 per query, so the feed is cut into price bands of <= 1000 products


def td_fetch(page_url, page, size, lo=None, hi=None, q=None):
    url = re.sub(r"page=\d+", f"page={page}", page_url, count=1)
    url = re.sub(r"pageSize=\d+", f"pageSize={size}", url, count=1)
    if lo is not None:
        band = f";minPrice={lo};maxPrice={hi}"
        if q:
            band += ";q=" + quote(q)
        url = url.replace(";fid=", band + ";fid=", 1) if ";fid=" in url else url.replace(";pageSize=", band + ";pageSize=", 1)
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {str(e)[:80]}"
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(last)


def td_bands(page_url, lo=0, hi=1_000_000):
    """Price bands [lo, hi] (CZK, inclusive) that each hold <= TD_WINDOW products; a 1 CZK band with more keeps only its first window."""
    total = (td_fetch(page_url, 1, 1, lo, hi).get("productHeader") or {}).get("totalHits", 0)
    if total == 0:
        return
    if total <= TD_WINDOW or hi - lo <= 1:
        yield lo, hi, total
        return
    mid = (lo + hi) // 2
    yield from td_bands(page_url, lo, mid)
    yield from td_bands(page_url, mid + 1, hi)


# text filters (q= is an OR search over name / category) used to cut a price point that holds more than TD_WINDOW products (249, 299, 499 CZK ...)
TD_TERMS = ["Pánské", "Pánská", "Pánský", "Dámské", "Dámská", "Dámský", "Chlapecké", "Chlapecká", "Dívčí", "Dětské", "Dětská",
            "tričko", "polo", "kalhoty", "kraťasy", "šortky", "legíny", "mikina", "bunda", "vesta", "kabát", "boty", "ponožky", "čepice", "rukavice", "šála", "nákrčník",
            "plavky", "podprsenka", "batoh", "taška", "ledvinka", "brýle", "XS", "S", "M", "L", "XL", "XXL", "3XL",
            "bílé", "černé", "červené", "modré", "zelené", "šedé", "žluté", "růžové", "béžové", "hnědé", "fialové", "oranžové", "tmavě", "světle"]


def td_pid(p):
    o = (p.get("offers") or [{}])[0]
    return o.get("sourceProductId") or o.get("id")


def td_window(page_url, lo, hi, q=None):
    """All products of one query up to the API window (pages of 500)."""
    size, page = 500, 1
    while (page - 1) * size < TD_WINDOW:
        try:
            prods = td_fetch(page_url, page, size, lo, hi, q).get("products") or []
        except RuntimeError:
            return
        if not prods:
            return
        yield from prods
        if len(prods) < size:
            return
        page += 1


def td_records(shop, page_url):
    """Every product of the TradeDoubler feed: price bands of <= TD_WINDOW products, a saturated price point is swept with text filters."""
    for lo, hi, total in td_bands(page_url):
        if total <= TD_WINDOW:
            yield from td_window(page_url, lo, hi)
            continue
        seen = set()
        for q in [None] + TD_TERMS:
            for p in td_window(page_url, lo, hi, q):
                pid = td_pid(p)
                if pid not in seen:
                    seen.add(pid)
                    yield p
            if len(seen) >= total:
                break
        print(f"  {shop['id']}: band {lo}-{hi} CZK holds {total}, got {len(seen)} ({100 * len(seen) // total} %)", file=sys.stderr)


def run_td(shop):
    if out_of_time(shop):
        return 0
    dest = OUTDIR / f"{shop['id']}.jsonl.gz"
    prev = sum(1 for _ in gzip.open(dest, "rt", encoding="utf-8")) if dest.exists() else 0
    tmp = OUTDIR / f"{shop['id']}.tmp"
    n = kept = 0
    seen = set()
    try:
        with gzip.open(tmp, "wt", encoding="utf-8") as out:
            for p in td_records(shop, shop["url"]):
                n += 1
                offers = p.get("offers") or []
                if not offers:
                    continue
                o = offers[0]
                if (o.get("availability") or "in stock").lower().replace("_", " ") not in ("in stock", "instock", "preorder", "backorder"):
                    continue
                f = {x.get("name"): x.get("value") for x in p.get("fields", [])}
                hist = sorted(o.get("priceHistory") or [], key=lambda h: h.get("date", 0))
                if not hist or (hist[-1].get("price") or {}).get("currency") != "CZK":
                    continue
                price = price_of(str(hist[-1]["price"].get("value")))[0]
                prev_price = price_of(f.get("Prevoius_price") or f.get("Previous_price") or "")[0]
                tracking = o.get("productUrl") or ""
                m = re.search(r"url\((.+)\)\s*$", tracking)
                plain = unquote(m.group(1)).split("#")[0] if m else tracking
                pid = o.get("sourceProductId") or o.get("id")
                title, img = (p.get("name") or "").strip(), ((p.get("productImage") or {}).get("url") or "")
                if not (pid and title and tracking and plain and img and price > 0) or pid in seen:
                    continue
                seen.add(pid)
                cats = [c.get("name", "") for c in p.get("categories", [])]
                path = re.sub(r"\s*[>|/]\s*", " > ", cats[0]).strip() if cats else ""
                regular, sale = (prev_price, price) if prev_price > price else (price, 0.0)
                rec = {"g": f.get("mpn") or pid, "d": re.sub(r"<[^>]+>", " ", p.get("description") or "")[:900], "b": p.get("brand") or "", "ean": f.get("gtin", ""),
                       "mpn": f.get("mpn", ""), "gpc": "", "imgs": [f["additional_image_link"]] if f.get("additional_image_link") else [], "col": f.get("color", ""),
                       "size": f.get("size", ""), "sex": sex_of(path.split(" > ")[0]), "mat": "", "id": pid, "t": title, "pt": [path], "p": str(regular), "cur": "CZK",
                       "sp": str(sale) if sale else "", "img": img, "age": "", "url": plain, "go": tracking, "upd": "", "seller": "", "ship": ""}
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                kept += 1
    except Exception as e:  # noqa: BLE001 — network / JSON errors: keep the old file
        tmp.unlink(missing_ok=True)
        print(f"{shop['id']} {shop['name']}: FAILED ({str(e)[:100]}), keeping the previous file", file=sys.stderr)
        return prev
    if kept == 0 or (prev and kept < prev * 0.5):
        tmp.unlink(missing_ok=True)
        print(f"{shop['id']} {shop['name']}: {kept} of {n} (previous {prev}) — kept the previous file", file=sys.stderr)
        return prev
    tmp.replace(dest)
    print(f"{shop['id']} {shop['name']}: {n} items, {kept} kept", file=sys.stderr)
    return kept


def load_cfg():
    cfg = json.load(open(APP / "data/feedy.json"))
    extra = APP / "data/feedy-extra.json"
    if extra.exists():
        for k, lst in json.load(open(extra)).items():
            if not isinstance(lst, list):
                continue
            ids = {s["id"] for s in lst}
            cfg[k] = [s for s in cfg.get(k, []) if s["id"] not in ids] + lst
    return cfg


def main():
    cfg = load_cfg()
    only = set(a for a in sys.argv[1:] if not a.startswith("-"))
    OUTDIR.mkdir(parents=True, exist_ok=True)
    total = 0
    for s in cfg["feeds"]:
        if (only and s["id"] not in only) or (not only and s.get("enabled") is False):
            continue
        pre = EHUB_CLICK.format(aid=s["a_aid"], bid=s["a_bid"])

        def link_of(u, pre=pre):
            u = u.replace("&amp;", "&")
            return (u, u) if "click.php" in u or "tracking." in u else (u, pre + quote(u, safe=""))
        total += run(s, s["url"], link_of)
    ap = [s for s in cfg.get("affiliateport", []) if not only or s["id"] in only]
    # an entry with "feed_url" (the public feed of the offer's creative) is read directly: the AP API answers 403 to
    # GitHub's datacenter IPs. Its product links are bare shop URLs, so the tracking link is built here.
    for s in [s for s in ap if s.get("feed_url")]:
        def link_of(u, offer=s["offer"]):
            u = u.replace("&amp;", "&")
            if "tracking.affiliateport.eu" in u:
                m = re.search(r"deep_link=([^&]+)", u)
                return (unquote(m.group(1)) if m else u, u)
            return (u, f"https://tracking.affiliateport.eu/click?o={offer}&a={AP_PARTNER}&deep_link=" + quote(u, safe=""))
        total += run(s, s["feed_url"], link_of)
    ap = [s for s in ap if not s.get("feed_url")]
    if ap:
        key = env_file(".affiliateport-credentials.env")
        key = key.get("AFFILIATEPORT_API_KEY_FULL") or key.get("AFFILIATEPORT_API_KEY")
        if not key:
            print("AffiliatePort: no API key in the credentials file — skipping its feeds (previous files are kept)")
            ap = []
        for s in ap:
            url = f"https://affiliateport.scaletrk.com/api/v2/affiliate/offers/{s['offer']}/assets/{s['asset']}/download?api-key={key}"

            def link_of(u):
                u = u.replace("&amp;", "&")
                m = re.search(r"deep_link=([^&]+)", u)
                return (m.group(1) if m else u, u)
            total += run(s, url, link_of)
    for s in cfg.get("dognet", []):
        if (only and s["id"] not in only) or (not only and s.get("enabled") is False):
            continue

        def link_of(u, chid=s["chid"]):
            u = u.replace("&amp;", "&")
            return (u, u) if "go.dognet.com" in u else (u, f"https://go.dognet.com/?chid={chid}&url=" + quote(u, safe=""))
        total += run(s, s["url"], link_of)
    # Alza: the feed carries the generator's partner ids (idp/banner_id); they are always replaced by ours (public link parameters)
    for s in cfg.get("alza", []):
        if (only and s["id"] not in only) or (not only and s.get("enabled") is False):
            continue

        def link_of(u, idp=str(s["idp"]), bid=str(s["banner_id"])):
            u = u.replace("&amp;", "&")
            x = urlsplit(u)
            if x.scheme != "https" or x.hostname != "www.alza.cz" or not (idp.isdigit() and bid.isdigit()):
                return (u, "")                                  # empty go link: the row is dropped (no foreign affiliate id leaves the site)
            q = [(k, v) for k, v in parse_qsl(x.query, keep_blank_values=True) if k not in ("idp", "banner_id")]
            plain = urlunsplit((x.scheme, x.netloc, x.path, urlencode(q), ""))
            return (plain, urlunsplit((x.scheme, x.netloc, x.path, urlencode(q + [("idp", idp), ("banner_id", bid)]), "")))
        total += run(s, s["url"], link_of)
    for s in cfg.get("tradedoubler", []):
        if (only and s["id"] not in only) or (not only and s.get("enabled") is False):
            continue
        total += run_td(s)
    print(f"total kept: {total}", file=sys.stderr)
    FAILED.write_text(json.dumps(sorted(set(failed))))


if __name__ == "__main__":
    main()
