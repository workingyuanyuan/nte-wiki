// Cuts the display fonts down to the characters set in display type: page titles, headings,
// the sidebar's group names and the header. Runs before every build (see package.json); the
// output in public/fonts/ is generated and not committed.
//
// Sources in assets/fonts/ (SIL OFL 1.1, licences beside them):
// - BarlowCondensed-ExtraBoldItalic.ttf: Latin and numerals, for every language.
// - noto-sans-{tc,sc,jp,kr}-black.woff2: Han, kana and Hangul, made by
//   pipeline/display_fonts.py. English and Traditional Chinese pages take TC, and the other
//   languages each their own, so every page gets the glyph forms of its language.
// A heading character that a source lacks falls back to the system's bold face; this script
// names it, and pipeline/display_fonts.py adds it to the sources.

import { readFile, writeFile, mkdir, readdir } from 'node:fs/promises';
import { join, extname } from 'node:path';
import { fileURLToPath } from 'node:url';
import subsetFont from 'subset-font';

const root = fileURLToPath(new URL('..', import.meta.url));
const DOCS = join(root, 'src/content/docs');
// Each output takes the shared text plus the titles and headings of the content folders in
// `docs` (null: every folder except those of the other outputs).
const FONTS = [
	{ source: 'tc', docs: null },
	{ source: 'sc', docs: ['zh-cn'] },
	{ source: 'jp', docs: ['ja'] },
	{ source: 'kr', docs: ['ko'] },
];
const OWN = FONTS.flatMap((f) => f.docs ?? []).map((d) => join(DOCS, d));
// Labels of the sidebar and the header, and the text of the components.
const SHARED_INPUTS = ['astro.config.mjs', 'src/lib', 'src/components'];
const TEXT = new Set(['.md', '.mjs', '.ts', '.astro']);
const DISPLAYED = /^(#{1,6} |title:)/;

async function* walk(path) {
	const entries = await readdir(path, { withFileTypes: true }).catch(() => null);
	if (!entries) {
		yield path;
		return;
	}
	for (const entry of entries) {
		const full = join(path, entry.name);
		if (entry.isDirectory()) yield* walk(full);
		else if (TEXT.has(extname(entry.name))) yield full;
	}
}

const shared = new Set();
for (const input of SHARED_INPUTS) {
	for await (const file of walk(join(root, input))) for (const ch of await readFile(file, 'utf8')) if (ch > ' ') shared.add(ch);
}
const perFolder = new Map(OWN.map((d) => [d, new Set()]));
const rest = new Set();
for await (const file of walk(DOCS)) {
	const own = OWN.find((d) => file.startsWith(d + '/'));
	const target = own ? perFolder.get(own) : rest;
	for (const line of (await readFile(file, 'utf8')).split('\n')) if (DISPLAYED.test(line)) for (const ch of line) if (ch > ' ') target.add(ch);
}

// Code points mapped by a TrueType/OpenType font's cmap (formats 4 and 12).
function cmapOf(sfnt) {
	const view = new DataView(sfnt.buffer, sfnt.byteOffset, sfnt.byteLength);
	const tables = view.getUint16(4);
	let cmap = -1;
	for (let i = 0; i < tables; i++) if (view.getUint32(12 + i * 16) === 0x636d6170) cmap = view.getUint32(12 + i * 16 + 8);
	const mapped = new Set();
	for (let i = 0, n = view.getUint16(cmap + 2); i < n; i++) {
		const sub = cmap + view.getUint32(cmap + 4 + i * 8 + 4);
		const format = view.getUint16(sub);
		if (format === 4) {
			const segs = view.getUint16(sub + 6) / 2;
			for (let s = 0; s < segs; s++) {
				const end = view.getUint16(sub + 14 + s * 2);
				const start = view.getUint16(sub + 16 + segs * 2 + s * 2);
				for (let c = start; c <= end && c !== 0xffff; c++) mapped.add(c);
			}
		} else if (format === 12) {
			for (let g = 0, groups = view.getUint32(sub + 12); g < groups; g++) {
				const start = view.getUint32(sub + 16 + g * 12);
				const end = view.getUint32(sub + 20 + g * 12);
				for (let c = start; c <= end; c++) mapped.add(c);
			}
		}
	}
	return mapped;
}

await mkdir(join(root, 'public/fonts'), { recursive: true });
// Barlow takes Latin, Latin-1 and Latin Extended letters, and general punctuation (dashes,
// quotes) on English pages; anything it lacks falls to the Noto face of the page.
const latin = new Set();
for (let c = 0x20; c < 0x7f; c++) latin.add(String.fromCharCode(c));
for (const ch of [...shared, ...rest, ...[...perFolder.values()].flatMap((s) => [...s])]) {
	const c = ch.codePointAt(0);
	if ((c >= 0xa0 && c <= 0x24f) || (c >= 0x2010 && c <= 0x205e)) latin.add(ch);
}
const barlow = await subsetFont(await readFile(join(root, 'assets/fonts/BarlowCondensed-ExtraBoldItalic.ttf')), [...latin].join(''), { targetFormat: 'woff2' });
await writeFile(join(root, 'public/fonts/display-latin.woff2'), barlow);
console.log(`display font display-latin.woff2: ${latin.size} characters, ${(barlow.length / 1024).toFixed(0)} KB`);

for (const font of FONTS) {
	// The shared text holds the labels of every language; only the pages' own titles and
	// headings must all be in the source.
	const own = new Set(font.docs ? font.docs.flatMap((d) => [...perFolder.get(join(DOCS, d))]) : rest);
	// Every character beyond ASCII, so that what Barlow lacks (a middle dot in Korean) is here.
	const han = [...new Set([...shared, ...own])].filter((ch) => ch.codePointAt(0) > 0x7f);
	const source = await readFile(join(root, `assets/fonts/noto-sans-${font.source}-black.woff2`));
	const out = `display-${font.source}.woff2`;
	const subset = await subsetFont(source, han.join(''), { targetFormat: 'woff2' });
	await writeFile(join(root, 'public/fonts', out), subset);
	const mapped = cmapOf(await subsetFont(source, han.join(''), { targetFormat: 'sfnt' }));
	const missing = [...own].filter((ch) => ch.codePointAt(0) > 0x2e80 && !mapped.has(ch.codePointAt(0)));
	console.log(`display font ${out}: ${han.length} characters, ${(subset.length / 1024).toFixed(0)} KB`);
	if (missing.length) console.warn(`  not in noto-sans-${font.source}-black.woff2, set in the system's bold face: ${missing.join('')}`);
}
