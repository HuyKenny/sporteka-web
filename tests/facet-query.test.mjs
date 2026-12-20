import assert from 'node:assert/strict';
import { test } from 'node:test';
import { facetFilters } from '../src/lib/facet-query.ts';
import { run } from '../src/scripts/filtry.ts';

const params = (s) => new URLSearchParams(s);

test('locked landing keys are preserved while independent filters remain editable', () => {
  const preset = params('znacka=kilpi&p_pro=damske');
  const request = params('znacka=rossignol&znacka=4f&p_pro=panske&p_barva=cerna&max_price=5000');
  const { merged, user } = facetFilters(preset, request);
  assert.deepEqual([...merged], [...preset, ['p_barva', 'cerna'], ['max_price', '5000']]);
  assert.equal(user.toString(), 'p_barva=cerna&max_price=5000');
});

test('ordinary category filters stay editable', () => {
  const { merged } = facetFilters(params(''), params('znacka=kilpi&znacka=rossignol&orderby=price'));
  assert.deepEqual(merged.getAll('znacka'), ['kilpi', 'rossignol']);
  assert.equal(merged.get('orderby'), 'price');
});

test('static listing entry keeps only Kilpi, even after a rival brand query and a price sort', async (t) => {
  t.mock.method(globalThis, 'fetch', async (url) => ({ ok: true, json: async () => ({
    '/_f/l/kilpi-lyzarska-bunda.json': { k: 'c/lyzarske-bundy', q: 'znacka=kilpi' },
    '/_f/c/lyzarske-bundy/a.json': { n: 3, c: 100, b: ['kilpi', 'rossignol'], s: [], p: [], r: [[1200, 0, 0, 1, 0, 0, []], [700, 1, 0, 1, 0, 0, []], [800, 0, 0, 1, 0, 0, []]] },
    '/_f/c/lyzarske-bundy/0.json': [[1, 'kilpi-drazsi', 'Kilpi dražší', '1 200 Kč', '', 1, 0, 1], [2, 'rossignol', 'Rossignol', '700 Kč', '', 1, 0, 1], [3, 'kilpi-levnejsi', 'Kilpi levnější', '800 Kč', '', 1, 0, 1]],
  })[url] }));
  const grid = { outerHTML: 'Původní seskupený výpis' };
  const count = { textContent: '' };
  globalThis.document = {
    querySelector: (selector) => ({ '.lv ul.g, .lv .prazdno': grid, '.lh__n': count })[selector] ?? null,
    querySelectorAll: () => [],
  };
  globalThis.location = { pathname: '/kilpi-lyzarska-bunda/', search: '?znacka=rossignol' };
  const form = { querySelectorAll: () => [], querySelector: () => null, insertAdjacentHTML() {} };
  t.after(() => { delete globalThis.document; delete globalThis.location; });
  await run(form);
  assert.equal(grid.outerHTML, 'Původní seskupený výpis');
  globalThis.location.search += '&orderby=price';
  await run(form);
  assert.match(grid.outerHTML, /kilpi-levnejsi.*kilpi-drazsi/);
  assert.doesNotMatch(grid.outerHTML, /rossignol/i);
  assert.equal(count.textContent, '2 produkty');
});
