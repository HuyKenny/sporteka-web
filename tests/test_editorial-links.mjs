import { readFileSync } from 'node:fs';
import { strict as assert } from 'node:assert';
import { test } from 'node:test';
import { keepPublishedBrandLinks } from '../src/lib/editorial-links.ts';

test('preserves working brand and non-brand links, and unwraps only missing same-site brand links', () => {
  const valid = '<a href="/znacka/rossignol/">Rossignol</a>';
  const unrelated = '<a href="/lyzarske-bundy/">Bundy</a> <a href="https://another.example/znacka/wedze/">Externí odkaz</a>';
  const obsolete = "<a class='lnk' href='https://sporteka.cz/znacka/wedze/?old=1'><b>Wedze</b></a>";
  assert.equal(keepPublishedBrandLinks(`${valid} ${obsolete} ${unrelated}`, new Set(['rossignol'])),
               `${valid} <b>Wedze</b> ${unrelated}`);
  assert.equal(keepPublishedBrandLinks(obsolete, new Set(['wedze'])), obsolete);
});

test('unwraps the five failing category/facet links using actual published content', () => {
  const fixture = (name) => JSON.parse(readFileSync(new URL('../src/texts/' + name + '.json', import.meta.url), 'utf8'));
  const categories = fixture('kategorie'), facets = fixture('fasety');
  const cases = [
    [categories.jezdectvi, 'fouganza'],
    [categories['jogove-pomucky'], 'xtrexo'],
    [categories['sjezdove-lyze'], 'wedze'],
    [facets['brankarske-rukavice-detske'], 'uhlsport'],
    [categories.fitness, 'domyos'],
  ];
  for (const [payload, target] of cases) {
    const source = Object.values(payload).join('\n');
    const brands = [...source.matchAll(/href="\/znacka\/([a-z0-9-]+)\//g)].map((hit) => hit[1]);
    assert.ok(brands.includes(target), target);
    const out = keepPublishedBrandLinks(source, new Set(brands.filter((slug) => slug !== target)));
    assert.ok(!out.includes(`href="/znacka/${target}/"`), target);
    for (const slug of brands.filter((s) => s !== target)) assert.ok(out.includes(`href="/znacka/${slug}/"`), slug);
  }
});
