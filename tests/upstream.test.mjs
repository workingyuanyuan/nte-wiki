// node --test tests/upstream.test.mjs — run the report against the site's pages without network access.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { main } from '../scripts/upstream.mjs';

const read = (path) => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const { pins, versionKinds } = JSON.parse(read('upstream/unattended.json'));
const nanoka = 'pipeline/fetch_nanoka.py';
const assets = 'pipeline/nte_assets.py';

test('a patch announcement and a first build at .4 both trigger version review', async (t) => {
	const [, major, minor, patch] = read(nanoka).match(/^VERSION = '(\d+)\.(\d+)\.(\d+)'$/m);
	const next = major + '.' + (Number(minor) + 1);
	const known = JSON.parse(read('upstream/manifest.json')).notices[0].url;
	const notices = (links) => '<div class="listNews">' + links.map(([url, title]) =>
		`<a href="${url}"><span class="title">${title}</span><span class="date">2099-01-01</span></a>`).join('') + '</div>';
	const probes = [];
	t.mock.method(globalThis, 'fetch', async (url, { method }) => {
		if (method === 'HEAD') {
			const version = url.match(/^https:\/\/static\.nanoka\.cc\/nte\/([\d.]+)\/character\.json$/)[1];
			probes.push(version);
			return new Response(null, { status: version === next + '.4' ? 200 : 404 });
		}
		if (url.endsWith('/index.html')) return new Response(notices([
			['/999001.html', 'Version ' + next + ' Patch Notes'],
			['/999002.html', 'NTE V' + next + ' Fan Creation Event'],
		]));
		if (url.endsWith('/index1.html')) return new Response(notices([[known, 'known']]));
		return new Response('<div class="articleCont">fixture</div>');
	});
	const lines = [];
	t.mock.method(console, 'log', (line) => lines.push(line));
	assert.equal(await main(), 1);
	assert.deepEqual(probes, [
		...[1, 2, 3].map((n) => [major, minor, Number(patch) + n].join('.')),
		...[0, 1, 2, 3, 4].map((n) => next + '.' + n),
	]);
	assert.deepEqual(lines.filter((line) => versionKinds.some((kind) => line.startsWith(kind)))
		.map((line) => line.split(': ').slice(0, 2).join(': ')), [
		'new version notice: 999001', 'community section may be old: 999001', 'new game data: ' + next + '.4',
	]);
	assert.ok(lines.some((line) => line.startsWith('note: new notice: 999002:')));
});

test('the titles that announce a version, and those that only name one', async (t) => {
	const known = JSON.parse(read('upstream/manifest.json')).notices[0].url;
	const titles = [
		// Titles the site's notice list has shown.
		['Version 1.5 [Once Upon a Glitched Call] Patch Notes', 'new version notice'],
		['Version 1.6 Crimson Vows and Final Bows Update Notice', 'new version notice'],
		['Server Maintenance Notice: December 2', 'new maintenance notice'],
		['Version 1.6 PC Pre-Download Available', 'note: new notice'],
		['Version 1.4 NTE x Porsche Fan Creation Contest', 'note: new notice'],
		['NTE V1.6 Fan Creation Event: Enter to Win $1,000 + Annulith x6,480!', 'note: new notice'],
		['Account Action Notice: 2026-12-21 (UTC+8)', 'note: new notice'],
		// Made up: the older wording, and an update notice of something other than a version.
		['Version 1.1 Update Notes', 'new version notice'],
		['Privacy Policy Update Notice', 'note: new notice'],
		// Made up: a short qualifier after the wording, and an update notice of one part of a version.
		['Version 1.7 Some Name Update Notice (UTC+8)', 'new version notice'],
		['Version 1.7 Some Name Update Notice (Revised)', 'new version notice'],
		['Version 1.7 Some Name Update Notice - Revised', 'new version notice'],
		['Version 1.7 Patch Notes and Known Issues', 'new version notice'],
		['Version 1.7 Top-Up Center Update Notice', 'note: new notice'],
		['Version 1.7 PC Pre-Download Update Notice', 'note: new notice'],
		['Version 1.7 Known Issues Update Notice', 'note: new notice'],
	];
	const list = (items) => '<div class="listNews">' + items.map(([url, title]) =>
		`<a href="${url}"><span class="title">${title}</span><span class="date">2099-01-01</span></a>`).join('') + '</div>';
	t.mock.method(globalThis, 'fetch', async (url, { method }) => {
		if (method === 'HEAD') return new Response(null, { status: 404 });
		if (url.endsWith('/index.html')) return new Response(list(titles.map(([title], i) => [`/${888001 + i}.html`, title])));
		if (url.endsWith('/index1.html')) return new Response(list([[known, 'known']]));
		return new Response('<div class="articleCont">fixture</div>');
	});
	const lines = [];
	t.mock.method(console, 'log', (line) => lines.push(line));
	assert.equal(await main(), 1);
	assert.deepEqual(titles.map(([title], i) => [title, lines.find((line) => line.includes(`: ${888001 + i}: ${title} `))?.split(`: ${888001 + i}: `)[0]]), titles);
});

test('the watch accepts complete data and localisation pins only', () => {
	for (const file of [nanoka, assets]) {
		const pattern = new RegExp(pins[file]);
		const allowed = read(file).split('\n').filter((line) => pattern.test(line));
		assert.deepEqual(allowed.map((line) => line.split(' ')[0]), file === assets ? ['COMMIT', 'VERSION'] : ['VERSION']);
		assert.ok(pattern.test("VERSION = '1.10.4'"));
		assert.equal(pattern.test("COMMIT = '" + 'a'.repeat(40) + "'"), file === assets);
		for (const bad of ["VERSION = '1.6'", "COMMIT = 'abc'", "VERSION = '1.6.4' # extra", "REPO = '1.6.4'"]) {
			assert.ok(!pattern.test(bad), bad);
		}
	}
});
