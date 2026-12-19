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
