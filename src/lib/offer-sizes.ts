type OfferSizes = { sizes: string; stock: number };

export function listedOfferSizes({ sizes }: Pick<OfferSizes, 'sizes'>): string[] {
  try {
    const parsed: unknown = sizes ? JSON.parse(sizes) : [];
    return Array.isArray(parsed)
      ? [...new Set(parsed.filter((s): s is string => typeof s === 'string').map((s) => s.trim()).filter(Boolean))]
      : [];
  } catch { return []; }
}

export function sizesInStockOffers(offers: readonly OfferSizes[]): string[] {
  return [...new Set(offers.filter((o) => o.stock === 1).flatMap(listedOfferSizes))];
}

/** A grouped shop offer stores the cheapest variant's price and a union of sizes, not a price per size. */
export function sizeAtListedPrice(offer: (OfferSizes & { variants: number }) | undefined): string | undefined {
  if (!offer || offer.stock !== 1 || offer.variants !== 1) return undefined;
  const sizes = listedOfferSizes(offer);
  return sizes.length === 1 ? sizes[0] : undefined;
}
