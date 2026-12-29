// node --test tests/navigation.test.mjs
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { linkedUrls, LIMIT } from '../scripts/check-page.mjs';
import { SITE, LOCALES, htmlPath, idInLocale } from '../src/lib/site.mjs';

test('each language needs its own link to a new page in the extracted index', () => {
	const urls = LOCALES.map((locale) => SITE + htmlPath(idInLocale('systems/new-page', locale)));
	for (const url of urls) {
		const links = linkedUrls(`[Page!](${url}?view=all#section)`);
		for (const other of urls) assert.equal(links.has(other), other === url);
	}
});

test('a child, a lookalike URL or a cut-off link cannot stand in for a page', () => {
	const url = SITE + '/characters/new-page/';
	const link = `[Page](${url})`;
	const head = ' '.repeat(LIMIT - link.length) + link;
	assert.ok(linkedUrls(head).has(url));
	assert.ok(!linkedUrls((' ' + head).slice(0, LIMIT)).has(url));
	assert.ok(!linkedUrls(`![Image](${url}) [Archive](${url}archive/) [Elsewhere](https://example.org/characters/new-page/) ${url}`).has(url));
});
