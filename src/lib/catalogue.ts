import { cardsByIds, siteCache } from './db';
import { isStatic } from './server/env';

export interface PriceBand {
  count: number;
  total: number;
  low: number;
  high: number;
  median: number;
}
export interface Overview extends PriceBand { slug: string; name: string; base?: string }
interface Snapshot extends PriceBand { cards: Array<[number, number]>; links: Array<[string, string]> }
export interface Connections {
  variants?: Array<[string, string, number]>;
  models?: Array<[string, string]>;
  alternatives?: Array<[string, string, number]>;
}

export async function cached<T>(db: D1Database, key: string): Promise<T | null> {
  if (!isStatic()) return null;
  const json = await siteCache(db, 'seo:' + key);
  return json ? JSON.parse(json) as T : null;
}

export async function listingSnapshot(db: D1Database, slug: string, page: number) {
  const snapshot = await cached<Snapshot>(db, 'list:' + slug + ':' + page);
  if (!snapshot) return null;
  const variants = new Map(snapshot.cards);
  const items = await cardsByIds(db, [...variants.keys()]);
  for (const card of items) card.variantCount = variants.get(card.id) ?? 1;
  return { items, total: snapshot.total, stats: snapshot };
}
