import test from 'node:test';
import assert from 'node:assert/strict';
import { listedOfferSizes, sizeAtListedPrice, sizesInStockOffers } from '../src/lib/offer-sizes.ts';

const row = (stock, variants, sizes) => ({ stock, variants, sizes: JSON.stringify(sizes) });

test('unknown cheaper EU 41 and sold-out EU 40 are not put among stock sizes', () => {
  const cheaperUnknown = row(0, 1, ['EU 41']);
  const inStock = row(1, 1, ['EU 42']);
  const soldOut = row(-1, 1, ['EU 40']);
  assert.deepEqual(sizesInStockOffers([cheaperUnknown, inStock, soldOut]), ['EU 42']);
  assert.deepEqual(listedOfferSizes(cheaperUnknown), ['EU 41']);
  assert.equal(sizeAtListedPrice(cheaperUnknown), undefined);
  assert.equal(sizeAtListedPrice(inStock), 'EU 42');
  assert.equal(sizeAtListedPrice(soldOut), undefined);
});

test('a grouped offer never attaches its minimum price to its list of sizes', () => {
  const grouped = row(1, 2, ['EU 44', 'EU 45']);
  assert.deepEqual(sizesInStockOffers([grouped]), ['EU 44', 'EU 45']);
  assert.equal(sizeAtListedPrice(grouped), undefined);
  assert.equal(sizeAtListedPrice(row(1, 2, ['EU 44'])), undefined);
  assert.equal(sizeAtListedPrice(row(1, 1, ['EU 44', 'EU 45'])), undefined);
  assert.equal(sizeAtListedPrice(undefined), undefined);
});

test('malformed, empty and duplicate size values are handled without an exception', () => {
  assert.deepEqual(sizesInStockOffers([row(1, 1, [' EU 42 ', 'EU 42', '', 42, null]), {stock: 1, sizes: '"XL"'}]), ['EU 42']);
  assert.deepEqual(listedOfferSizes({sizes: '{"length":1}'}), []);
  assert.deepEqual(listedOfferSizes({sizes: '['}), []);
});
