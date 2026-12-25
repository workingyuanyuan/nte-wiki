// Acceptance checks on the built site in dist/. Run with `pnpm check` after `pnpm build`.
// Fails (exit 1) when an agent would get a worse page than a human does.
//
//  1. Pairing: every HTML page has a Markdown twin, an alternate link, a visible
//     link to the twin, and entries in llms.txt and index.json.
//  2. Clean Markdown: no JSX, no MDX imports, no `:::` directives.
//  3. First 5,000 characters: the answer, scope and caveat appear within the first
//     5,000 characters of the Markdown twin and of the text extracted from the HTML.
//  4. Equivalence: headings and code blocks extracted from the HTML match the twin, and so do
//     the headings a readability-style extractor keeps.
//  5. No decoration leak: marks the skin draws with CSS must not appear in the
//     text extracted from the HTML.
//  6. Language parity: every language has the same pages, dates, sources and code.
//  7. Bundles: each language's llms-full.txt and llms-small.txt carry every page's
//     answer and caveat; a hidden pointer to the Markdown twin survives extraction.
//  8. llms.txt: notes, bundles and other languages within the first 5,000 characters.
//  9. The 404 page links each language's home page and page list.
// 10. robots.txt names the sitemap and carries a Content-Signal line.
// Header and page text: the header links the first page of each sidebar group (versions,
//     characters, systems and names) in order; the page notes link the Markdown twin,
//     llms.txt and index.json; no text in <main> is about the site or the page; the body
//     does not open with a paragraph after the answer line; every footnote links a listed source
//     (scripts/check-page-text.mjs).
// Prose ledger: every unit of the site's own prose has been read against
//     scripts/prose-rubric.md and is recorded in reviews/prose-ledger.json (scripts/prose-review.mjs).
// Being found: title, description, canonical, hreflang and sitemap (scripts/check-found.mjs).
// Heading levels: h2, h3 and h4 get smaller in that order at every width (scripts/check-headings.mjs).
//
// Speed (scripts/check-pool.mjs): the checks that parse a page's HTML run in worker threads, and
// their result is kept under a hash of the page's files, its frontmatter and these scripts, so an
// unchanged page is not parsed again. The checks that compare a page with the rest of the site
// (llms.txt, index.json, bundles, other languages, the home page's links) run on every page every time.

import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { SITE, LOCALES, LLMS_NOTES, localeOf, idInLocale, htmlPath, mdPath, llmsPath, withBase } from '../src/lib/site.mjs';
import { bundlePath } from '../src/lib/llms.mjs';
import { readPages } from '../src/lib/content-index.mjs';
import { checkFound, headFacts } from './check-found.mjs';
import { checkHeadings } from './check-headings.mjs';
import { checkHeaderAndOutputs, checkSelfReference, checkOpening, checkCommunity, checkFootnotes } from './check-page-text.mjs';
import { checkProse } from './prose-review.mjs';
import { runPool, servePool, poolTask, PageCache, hash, fileHash, codeHash } from './check-pool.mjs';

const ROOT = fileURLToPath(new URL('../', import.meta.url));
const DIST = fileURLToPath(new URL('../dist/', import.meta.url));
const LIMIT = 5000;

const read = (path) => readFileSync(join(DIST, path), 'utf8');
const normalize = (text) => text.replace(/\s+/g, ' ').trim();
const fileOf = (id) => (htmlPath(id) + 'index.html').slice(1);

/** Fenced code blocks of a Markdown string, as trimmed strings. */
function codeBlocks(markdown) {
	return [...markdown.matchAll(/^```[^\n]*\n([\s\S]*?)^```/gm)].map((m) => m[1].trim());
}
/** ATX headings of a Markdown string outside code blocks, as `level text`. */
function headings(markdown) {
	const withoutCode = markdown.replace(/^```[^\n]*\n[\s\S]*?^```/gm, '');
	return [...withoutCode.matchAll(/^(#{1,6}) (.+)$/gm)].map((m) => `${m[1].length} ${m[2].trim()}`);
}

// jsdom, Readability and Turndown load only where a page is parsed: a run whose pages are all
// cached does without them.
const require = createRequire(import.meta.url);
let parser;
const loadParser = () => {
	if (!parser) {
		const TurndownService = require('turndown');
		parser = {
			JSDOM: require('jsdom').JSDOM,
			Readability: require('@mozilla/readability').Readability,
			turndown: new TurndownService({ headingStyle: 'atx', codeBlockStyle: 'fenced' }),
		};
	}
	return parser;
};

/**
 * The checks of one page that parse its HTML. They read the page's HTML and Markdown twin, its
 * frontmatter and the section links the header must hold: the cache key covers exactly these.
 * Returns the problems, the first 5,000 characters an extractor returns (for the home page
 * check) and the <head> facts for check-found.
 */
function checkPageHtml({ id, data, sections }) {
	const out = [];
	const fail = (page, message) => out.push(`${page}: ${message}`);
	const { JSDOM, Readability, turndown } = loadParser();
	const md = read(mdPath(id).slice(1));
	const html = read(fileOf(id));
	const dom = new JSDOM(html, { url: SITE + htmlPath(id) });
	const doc = dom.window.document;
	const head = headFacts(doc.head);

	// 1. Pairing
	const alternate = doc.querySelector('link[rel="alternate"][type="text/markdown"]');
	if (alternate?.getAttribute('href') !== SITE + mdPath(id)) fail(id, 'missing or wrong <link rel="alternate" type="text/markdown">');
	if (!doc.querySelector(`main a[href="${withBase(mdPath(id))}"]`)) fail(id, 'no visible link to the Markdown twin inside <main>');
	if (!doc.querySelector('script[type="application/ld+json"]')) fail(id, 'missing JSON-LD');

	// 7. The pointer for agents
	const note = doc.querySelector('main .agent-note');
	if (!note?.textContent.includes(SITE + mdPath(id)) || !note.textContent.includes(SITE + llmsPath(localeOf(id)))) fail(id, 'missing hidden pointer to the Markdown twin and the page list');
	if (note && (note.hasAttribute('hidden') || note.getAttribute('aria-hidden') === 'true' || note.getAttribute('style'))) {
		fail(id, 'the pointer for agents must be hidden by CSS class only, or extractors drop it');
	}

	// A page marked hideAnswer (an archive or voice line page) shows no answer line, and the
	// sidebar marks where the page is: its row under its character.
	if (data.hideAnswer && doc.querySelector('main .answer')) fail(id, 'hideAnswer page shows the answer line');
	if (/\/(archive|voice)$/.test(id) && !doc.querySelector('.sidebar-content a[data-child][aria-current="page"]')) fail(id, 'archive or voice line page has no current row in the sidebar');

	// 3. First 5,000 characters of the HTML.
	const required = [
		['answer', data.description],
		['scope', data.appliesTo],
		['caveat', data.caveat],
	];
	// Readability changes the document it reads: it reads a copy made before anything is removed.
	const pristine = doc.cloneNode(true);
	// Worst case for HTML: a fetch tool that keeps the whole body, navigation included.
	for (const el of doc.querySelectorAll('script, style, template, svg')) el.remove();
	const bodyHead = normalize(doc.body.textContent).slice(0, LIMIT);
	for (const [name, text] of required) {
		if (!bodyHead.includes(normalize(String(text)))) fail(id, `${name} not within the first ${LIMIT} characters of the full HTML text`);
	}

	// 4. Equivalence, on the article that a readability-style extractor keeps.
	const article = new Readability(pristine).parse();
	const mainEl = doc.querySelector('main');
	const extracted = turndown.turndown(mainEl.innerHTML);
	const mdBody = md.slice(md.indexOf('\n---\n') + 5);
	// The Markdown processor prints straight quotes as curly ones; compare them as the same.
	const quotes = (h) => h.replace(/[‘’]/g, "'").replace(/[“”]/g, '"');
	// A backslash escape in Markdown stands for the character itself (`\#`, `\<`).
	const wantHeadings = headings(mdBody).map((h) => normalize(quotes(h.replace(/\\(.)/g, '$1').replace(/`/g, ''))));
	const gotHeadings = headings(extracted)
		.filter((h) => !h.startsWith('1 '))
		.map((h) => normalize(quotes(h.replace(/\\/g, '').replace(/`/g, ''))));
	if (JSON.stringify(wantHeadings) !== JSON.stringify(gotHeadings)) {
		fail(id, `headings differ between HTML and Markdown twin\n    md:   ${wantHeadings.join(' | ')}\n    html: ${gotHeadings.join(' | ')}`);
	}
	// The same headings on the article a readability-style extractor keeps: a heading it
	// drops leaves the rows below it under the previous heading (Starlight's anchor label as
	// link text did this to short headings; src/lib/anchor-label.mjs moves it to aria-label).
	const keptHeadings = article ? headings(turndown.turndown(article.content))
		.filter((h) => !h.startsWith('1 '))
		.map((h) => normalize(quotes(h.replace(/\\/g, '').replace(/`/g, '')))) : [];
	if (JSON.stringify(wantHeadings) !== JSON.stringify(keptHeadings)) {
		fail(id, `a readability-style extractor drops headings\n    md:   ${wantHeadings.join(' | ')}\n    kept: ${keptHeadings.join(' | ')}`);
	}
	const wantCode = codeBlocks(mdBody).map(normalize);
	const gotCode = [...mainEl.querySelectorAll('pre')].map((pre) => {
		const lines = [...pre.querySelectorAll('.ec-line')];
		const text = lines.length ? lines.map((l) => l.textContent).join('\n') : pre.textContent;
		return normalize(text);
	});
	if (JSON.stringify(wantCode) !== JSON.stringify(gotCode)) {
		fail(id, `code blocks differ between HTML (${gotCode.length}) and Markdown twin (${wantCode.length})`);
		for (let i = 0; i < Math.max(wantCode.length, gotCode.length); i++) {
			if (wantCode[i] !== gotCode[i]) {
				out.push(`    block ${i + 1}\n      md:   ${wantCode[i]}\n      html: ${gotCode[i]}`);
				break;
			}
		}
	}
	if (!article || !normalize(article.textContent).includes(normalize(String(data.description)))) {
		fail(id, 'a readability-style extractor does not keep the answer');
	}
	if (article && !article.textContent.includes(SITE + mdPath(id))) {
		fail(id, 'a readability-style extractor does not keep the pointer to the Markdown twin');
	}

	// Kept for the home page check: the first 5,000 characters an extractor returns.
	const extract = turndown.turndown(article?.content ?? '').slice(0, LIMIT);

	// Header, page notes and page text (scripts/check-page-text.mjs): the header links the
	// sections in the sidebar's order, the page notes link the twin, llms.txt and index.json,
	// and no text in <main> is about the site or the page.
	checkHeaderAndOutputs(doc, id, fail, {
		sections,
		outputs: [withBase(mdPath(id)), withBase(llmsPath(localeOf(id))), withBase('/index.json')],
	});
	checkSelfReference(doc, id, fail);
	checkOpening(doc, id, fail);
	checkFootnotes(doc, id, fail, (data.sources || []).map((s) => s.url.replace(/\/$/, '')));
	// The community section (../COMMUNITY.md): every judgment links its source or names one its h2 section linked.
	const bare = localeOf(id).dir ? id.slice(localeOf(id).dir.length + 1) : id;
	if (bare === 'community' || bare.startsWith('community/')) {
		checkCommunity(doc, id, fail, (data.sources || []).map((s) => s.url.replace(/\/$/, '')));
	}

	// 5. No decoration leak into extracted text. Text that the Markdown source holds (a game
	// text that says "ITEMS") is content, not decoration: the skin's marks are never in it.
	const visible = normalize(doc.body.textContent);
	const source = normalize(quotes(mdBody.replace(/\\(.)/g, '$1')));
	for (const [name, pattern] of [
		// Add a pattern here for every piece of text the skin draws with CSS `content`.
		['section name drawn behind the title', /\b(VERSIONS|CHARACTERS|ANOMALIES|ITEMS|SYSTEMS|COMMUNITY)\b/g],
		['footnote brackets or back mark drawn by the skin', /\[\d+\]|↩/g],
	]) {
		// Game text that ends a table cell ("numbered [123].") is matched with the text before it.
		const inSource = (m) => [visible.slice(m.index, m.index + 12), visible.slice(Math.max(0, m.index - 12), m.index + m[0].length)].some((s) => source.includes(quotes(s).trim()));
		const leaked = [...visible.matchAll(pattern)].some((m) => !inSource(m));
		if (leaked) fail(id, `decoration leaked into page text: ${name}`);
	}
	// The skin draws a two-digit counter before each section heading; it may not be typed
	// into a heading.
	for (const h of doc.querySelectorAll('main h1, main h2, main h3')) {
		if (/^\d\d\s/.test(h.textContent.trim())) fail(id, `decoration typed into a heading: ${h.textContent.trim().slice(0, 40)}`);
	}
	// No page strikes text through. Game text shown as written uses `~` freely ("好啊~"), and
	// GitHub-flavoured Markdown strikes through what lies between two of them unless they are escaped.
	const struck = doc.querySelector('main del, main s');
	if (struck) fail(id, `struck-through text (an unescaped ~ in game text?): ${struck.textContent.trim().slice(0, 40)}`);

	// A JSDOM window holds its whole document until it is closed (scripts/check-pool.mjs yields
	// between pages so that it is freed).
	dom.window.close();
	return { failures: out, extract, head };
}

// 9. A wrong URL is not a dead end: the 404 page links each language's home and page list.
function checkNotFound() {
	const out = [];
	const dom = new (loadParser().JSDOM)(read('404.html'));
	const notFound = dom.window.document;
	for (const locale of LOCALES) {
		for (const href of [locale.dir ? `/${locale.dir}/` : '/', llmsPath(locale)].map(withBase)) {
			if (!notFound.querySelector(`main a[href="${href}"]`)) out.push(`404.html: no link to ${href}`);
		}
	}
	dom.window.close();
	return { failures: out };
}

const TASKS = { page: checkPageHtml, notFound: checkNotFound };

if (poolTask('check-dist')) {
	await servePool((item) => TASKS[item.task](item));
} else {
	await main();
}

async function main() {
	const failures = [];
	const fail = (page, message) => failures.push(`${page}: ${message}`);

	if (!existsSync(DIST)) {
		console.error('dist/ not found. Run `pnpm build` first.');
		process.exit(1);
	}

	const cache = new PageCache(ROOT, 'check-dist');
	const code = codeHash(ROOT);
	const pages = readPages({ cache, key: (text) => hash(code, text) });
	const byId = new Map(pages.map((p) => [p.id, p]));

	// The prose ledger reads every page in threads of its own; it runs alongside the checks below.
	const prose = [];
	const proseDone = checkProse((page, message) => prose.push(`${page}: ${message}`), DIST).catch((error) => error);

	// The top-level sidebar groups, in order, by the id of their first page (astro.config.mjs).
	// Versions, characters and anomalies are autogenerated directories, sorted as Starlight sorts them, so
	// their first page is looked up (a directory's index page comes first); the systems group
	// starts with a fixed slug.
	const collator = new Intl.Collator('en', { numeric: true });
	const firstIn = (dir) => {
		const inDir = pages.map((p) => p.id).filter((id) => localeOf(id).dir === '' && (id === dir || id.startsWith(`${dir}/`)));
		return inDir.includes(dir) ? dir : inDir.sort(collator.compare)[0];
	};
	const SECTIONS = [firstIn('versions'), firstIn('characters'), firstIn('anomalies'), 'items', 'systems', 'community'];
	const ids = new Set(byId.keys());
	/** Each language's llms.txt, by locale. */
	const llmsTxt = new Map(LOCALES.map((l) => [l, read(llmsPath(l).slice(1))]));
	const indexJson = JSON.parse(read('index.json'));
	const listedTwins = new Set(indexJson.pages.map((p) => p.markdown));
	/**
	 * Whether a bundle, whitespace collapsed, holds a text (whitespace collapsed). The bundle is read
	 * once. A text found in the bundle as written is found in it collapsed too, since the text has
	 * no runs of whitespace and neither starts nor ends with any; the bundle is collapsed only for a
	 * text it does not hold as written. Each search starts where the last one matched, as the
	 * bundle lists the pages in about the order they are checked; then it searches from the start.
	 */
	const bundles = new Map();
	const inBundle = (locale, set, text) => {
		const path = bundlePath(locale, set);
		if (!bundles.has(path)) bundles.set(path, { raw: read(path.slice(1)), collapsed: null, at: 0 });
		const b = bundles.get(path);
		let i = b.raw.indexOf(text, b.at);
		if (i < 0) i = b.raw.indexOf(text);
		if (i >= 0) {
			b.at = i;
			return true;
		}
		b.collapsed ??= normalize(b.raw);
		return b.collapsed.includes(text);
	};
	/** Markdown twins, each read once. */
	const twins = new Map();
	const readTwin = (id) => {
		if (!twins.has(id)) twins.set(id, read(mdPath(id).slice(1)));
		return twins.get(id);
	};

	// Every HTML file in dist must belong to a known page (or be the 404 page).
	function htmlFiles(dir) {
		return readdirSync(dir, { withFileTypes: true }).flatMap((e) =>
			e.isDirectory()
				? e.name.startsWith('_') || e.name === 'pagefind'
					? []
					: htmlFiles(join(dir, e.name))
				: e.name.endsWith('.html')
					? [relative(DIST, join(dir, e.name)).replace(/\\/g, '/')]
					: []
		);
	}
	const expectedHtml = new Set(pages.map((p) => fileOf(p.id)));
	for (const file of htmlFiles(DIST)) {
		if (file !== '404.html' && !expectedHtml.has(file)) fail(file, 'HTML page without a content entry');
	}

	// Per page: the checks against the rest of the site here, every time; the checks that parse
	// the page's HTML in the threads, unless the cache holds their result.
	/** Page id -> problems found here; the threads' problems follow each page's. */
	const own = new Map();
	/** Work for the threads: each item with the key of its cached result. */
	const work = [];
	for (const { id, data } of pages) {
		const mdFile = mdPath(id).slice(1);
		const htmlFile = fileOf(id);
		if (!existsSync(join(DIST, htmlFile))) {
			fail(id, `missing HTML page ${htmlFile}`);
			continue;
		}
		if (!existsSync(join(DIST, mdFile))) {
			fail(id, `missing Markdown twin ${mdFile}`);
			continue;
		}
		const out = [];
		own.set(id, out);
		const failHere = (page, message) => out.push(`${page}: ${message}`);
		const md = readTwin(id);

		// 1. Pairing
		if (!llmsTxt.get(localeOf(id)).includes(SITE + mdPath(id))) failHere(id, `Markdown twin not listed in ${llmsPath(localeOf(id))}`);
		if (!listedTwins.has(SITE + mdPath(id))) failHere(id, 'page not listed in index.json');

		// 7. Bundles
		for (const set of ['full', 'small']) {
			for (const text of [data.description, data.caveat]) {
				if (!inBundle(localeOf(id), set, normalize(String(text)))) failHere(id, `answer or caveat missing from ${bundlePath(localeOf(id), set)}`);
			}
		}

		// An archive or voice line page is marked hideAnswer (its HTML is checked in the threads).
		if (/\/(archive|voice)$/.test(id) && !data.hideAnswer) failHere(id, 'archive or voice line page without hideAnswer');

		// 2. Clean Markdown
		const mdProse = md.replace(/^```[^\n]*\n[\s\S]*?^```/gm, '').replace(/`[^`\n]*`/g, '');
		if (/<[A-Z][A-Za-z]*[\s/>]/.test(mdProse)) failHere(id, 'JSX component tag in Markdown twin');
		if (/^import\s.+from\s/m.test(mdProse)) failHere(id, 'MDX import in Markdown twin');
		if (/^:::/m.test(mdProse)) failHere(id, '`:::` directive in Markdown twin');

		// The answer under the title is one short sentence.
		const maxAnswer = localeOf(id).lang === 'en' ? 110 : 70;
		// On a page about one thing (a character, a chapter), the answer line does not repeat the game's
		// name: the reader is on that game's wiki (root AGENTS.md, Content contract).
		{
			const loc = localeOf(id);
			const bare = loc.dir && id.startsWith(loc.dir + '/') ? id.slice(loc.dir.length + 1) : id;
			const home = byId.get(loc.dir || 'index')?.data;
			if (home && /^(characters|anomalies)\/(?!(archives|voices|enemies)$)./.test(bare)) {
				const names = [home.title, ...(home.aliases ?? [])].map((n) => String(n).replace(/\s*(wiki|위키)$/i, '')).filter((n) => n.length >= 3);
				const hit = names.find((n) => String(data.description).includes(n));
				if (hit) failHere(id, `the answer line repeats the game's name (${hit}); the page is about one thing of the game`);
			}
		}
		if (String(data.description).length > maxAnswer) failHere(id, `description is ${String(data.description).length} characters; the limit is ${maxAnswer}`);

		// 3. First 5,000 characters of the Markdown twin.
		const mdHead = normalize(md.slice(0, LIMIT));
		for (const [name, text] of [
			['answer', data.description],
			['scope', data.appliesTo],
			['caveat', data.caveat],
		]) {
			if (!mdHead.includes(normalize(String(text)))) failHere(id, `${name} not within the first ${LIMIT} characters of the Markdown twin`);
		}

		// 6. Language parity
		for (const other of LOCALES) {
			if (other === localeOf(id)) continue;
			const otherId = idInLocale(id, other);
			if (!ids.has(otherId)) {
				failHere(id, `no ${other.label} version (${otherId})`);
				continue;
			}
			const twin = byId.get(otherId).data;
			const same = (a, b) => JSON.stringify(a ?? null) === JSON.stringify(b ?? null);
			if (!same(data.lastVerified, twin.lastVerified)) failHere(id, `lastVerified differs from ${otherId}`);
			if (!same(data.effectiveDate, twin.effectiveDate)) failHere(id, `effectiveDate differs from ${otherId}`);
			// The page title in one language is an alias in the other, so compare the whole set of names.
			const names = (d) => (d.aliases ? [d.title, ...d.aliases].map(String).sort() : null);
			if (Boolean(data.aliases) !== Boolean(twin.aliases)) failHere(id, `aliases present in only one of ${id} and ${otherId}`);
			else if (data.aliases && !same(names(data), names(twin))) failHere(id, `title and aliases do not name the same set as ${otherId}`);
			if (!same(data.sources?.map((s) => s.url), twin.sources?.map((s) => s.url))) failHere(id, `source URLs differ from ${otherId}`);
			const otherMd = readTwin(otherId);
			if (!same(codeBlocks(md), codeBlocks(otherMd))) failHere(id, `code blocks differ from ${otherId}`);
			if (headings(md).length !== headings(otherMd).length) failHere(id, `number of headings differs from ${otherId}`);
		}

		const sections = SECTIONS.map((s) => withBase(htmlPath(idInLocale(s, localeOf(id)))));
		work.push({
			item: { task: 'page', id, data, sections },
			key: hash(code, 'page', id, data, sections, fileHash(join(DIST, htmlFile)), md),
		});
	}
	work.push({ item: { task: 'notFound' }, key: hash(code, 'notFound', readFileSync(join(DIST, '404.html'))) });

	const todo = work.filter((w) => !cache.has(w.key));
	const results = await runPool(new URL(import.meta.url), 'check-dist', todo.map((w) => w.item));
	todo.forEach((w, n) => cache.set(w.key, results[n]));
	const fresh = new Map(todo.map((w, n) => [w, results[n]]));
	const resultOf = (w) => (fresh.has(w) ? fresh.get(w) : cache.get(w.key));
	// First 5,000 extracted characters of each page, for the home page check; <head> facts for check-found.
	const extracts = new Map();
	const headsFound = new Map();
	for (const w of work) {
		const result = resultOf(w);
		if (w.item.task === 'page') {
			failures.push(...own.get(w.item.id), ...result.failures);
			extracts.set(w.item.id, result.extract);
			headsFound.set(w.item.id, result.head);
		} else failures.push(...result.failures);
	}

	// 8. llms.txt: what an agent must know before it answers, the bundles and the other
	// languages all come within the first 5,000 characters, ahead of the page list.
	for (const locale of LOCALES) {
		const name = llmsPath(locale);
		const head = llmsTxt.get(locale).slice(0, LIMIT);
		for (const note of LLMS_NOTES[locale.lang].notes) {
			if (!head.includes(note)) fail(name, `a note is not within the first ${LIMIT} characters`);
		}
		const links = [
			...['full', 'small'].map((set) => bundlePath(locale, set)),
			'/index.json',
			...LOCALES.filter((other) => other !== locale).map(llmsPath),
		];
		for (const link of links) {
			if (!head.includes(`${SITE}${link}`)) fail(name, `link to ${link} is not within the first ${LIMIT} characters`);
		}
		const listed = pages.filter((p) => localeOf(p.id) === locale);
		const beyond = listed.filter((p) => !head.includes(SITE + mdPath(p.id))).length;
		if (beyond) console.warn(`note: ${name} lists ${beyond} of ${listed.length} pages beyond its first ${LIMIT} characters`);
	}

	// The home page links every page of its language within the first 5,000 characters an
	// extractor returns, either itself or through an index page it links there (INDEX_PAGES),
	// whose own first 5,000 characters link the page. An agent on a small fetch budget then
	// reaches any page in at most two fetches from the home page.
	const INDEX_PAGES = ['characters', 'characters/archives', 'characters/voices', 'anomalies', 'items', 'systems', 'community'];
	for (const home of pages.filter((p) => p.id === 'index' || LOCALES.some((l) => l.dir === p.id))) {
		const lang = localeOf(home.id);
		const prefix = home.id === 'index' ? '' : home.id + '/';
		const head = extracts.get(home.id) ?? '';
		const reach = [head];
		// A game wiki's home page shows an official key visual of the game (root AGENTS.md, Visible page).
		const homeHtml = read(fileOf(home.id));
		if (!/<img[^>]+src="[^"]*\/art\/key-visual\.webp"/.test(homeHtml)) fail(home.id, 'the home page shows no key visual (/art/key-visual.webp)');
		// A game wiki's home page says in its answer line what the game is: its name and when it came out,
		// not a list of what the site holds (root AGENTS.md, Content contract).
		{
			const game = String(home.data.title).replace(/\s*(wiki|위키)$/i, '');
			if (!String(home.data.description).includes(game) || !/\d{4}-\d{2}-\d{2}/.test(String(home.data.description)))
				fail(home.id, `the home page's description does not say what ${game} is (its name and its release date)`);
		}
		for (const ix of INDEX_PAGES) {
			const ixId = prefix + ix;
			if (!extracts.has(ixId)) continue;
			if (!head.includes(htmlPath(ixId))) fail(home.id, `link to the index page ${htmlPath(ixId)} is not within the first ${LIMIT} extracted characters of the home page`);
			else reach.push(extracts.get(ixId));
		}
		for (const other of pages) {
			if (other.id === home.id || localeOf(other.id) !== lang) continue;
			if (!reach.some((h) => h.includes(htmlPath(other.id)))) fail(other.id, `no link within the first ${LIMIT} extracted characters of the home page or of an index page it links`);
		}
	}

	// 10. robots.txt names the sitemap and states how the content may be used.
	const robots = existsSync(join(DIST, 'robots.txt')) ? read('robots.txt') : '';
	if (!robots.includes(`Sitemap: ${SITE}/sitemap-index.xml`)) fail('robots.txt', 'missing or without the sitemap');
	if (!/^Content-Signal: /m.test(robots)) fail('robots.txt', 'no Content-Signal line');

	// Prose ledger: text the site writes itself, read once by a reader of another model.
	const proseError = await proseDone;
	if (proseError) throw proseError;
	failures.push(...prose);

	checkFound(DIST, pages, fail, { heads: headsFound });
	checkHeadings(fail);
	cache.save();
	console.log(`note: ${work.length - todo.length} of ${work.length} page checks came from the cache (node_modules/.cache/check-dist/; CHECK_CACHE=0 runs them all)`);

	if (failures.length) {
		console.error(`FAIL: ${failures.filter((f) => !f.startsWith('    ')).length} problem(s) in ${pages.length} pages\n`);
		for (const f of failures) console.error('- ' + f);
		process.exit(1);
	}
	console.log(`PASS: ${pages.length} pages, each with a Markdown twin; all checks passed.`);
}
