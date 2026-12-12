// Sätteri plugin: puts the site's sub-path in front of root-relative links and images
// (`/characters/elyms/`, `/art/elyms.webp`), so content is written without it and
// still works on a GitHub Pages project site. The Markdown twins do not pass through
// here: src/lib/page-md.mjs turns the same links into absolute URLs.

import { defineHastPlugin } from 'satteri';
import { BASE } from './site.mjs';

export const hastBase = defineHastPlugin({
	name: 'site-base',
	element: {
		filter: ['a', 'img'],
		visit(node, ctx) {
			const key = node.tagName === 'a' ? 'href' : 'src';
			const value = node.properties?.[key];
			if (BASE && typeof value === 'string' && /^\/(?!\/)/.test(value)) {
				ctx.setProperty(node, key, BASE + value);
			}
		},
	},
});

// Readability-style extractors score a table body from its cells and keep the parent chain
// only while each parent scores at least a third of the best candidate. A table scores
// exactly a third of its body, so on a page with one long table (Arc effects in Japanese
// and Korean) rounding decided whether the extractor kept the whole article or only that
// table. Their class weighting counts "scroll" as a negative signal; this class lowers
// every table body so that the article container stays the best candidate. Not styled.
export const hastTableBody = defineHastPlugin({
	name: 'table-body-weight',
	element: {
		filter: ['tbody'],
		visit(node, ctx) {
			ctx.setProperty(node, 'className', ['rows-scroll']);
		},
	},
});

// A table gives every column a share of the width by its longest cell, so beside a column of long
// text a column of short labels (普通攻擊, a skill name) is squeezed to two characters a line. Cells
// of a column whose every body cell is short get the class `keep-line` (one line, set in the skin),
// in a table of at most four columns whose last column is long text that takes the rest of the
// width, while the short columns together stay well inside the text column (wider tables, and long
// text in a middle column, overflowed).
// Width counts a wide (CJK) character as two.
const SHORT = 16; // widest cell of a short column: eight CJK characters or sixteen Latin ones
const SHORT_TOTAL = 32; // all short columns of one table together
const LONG = 60; // widest cell of the column of text that takes the rest of the width
const textOf = (n) => (n.type === 'text' ? n.value : (n.children ?? []).map(textOf).join(''));
// Hangul Jamo, CJK and Hangul blocks, compatibility ideographs and forms, fullwidth forms.
const WIDE = [[0x1100, 0x11ff], [0x2e80, 0xa4cf], [0xac00, 0xd7af], [0xf900, 0xfaff], [0xfe30, 0xfe4f], [0xff00, 0xff60], [0xffe0, 0xffe6]];
const widthOf = (s) => [...s.trim()].reduce((w, ch) => w + (WIDE.some(([a, b]) => ch.codePointAt(0) >= a && ch.codePointAt(0) <= b) ? 2 : 1), 0);

export const hastShortColumns = defineHastPlugin({
	name: 'table-short-columns',
	element: {
		filter: ['tbody'],
		visit(node, ctx) {
			const rows = (node.children ?? []).filter((c) => c.tagName === 'tr').map((r) => (r.children ?? []).filter((c) => c.tagName === 'td'));
			const columns = Math.max(0, ...rows.map((r) => r.length));
			if (columns < 2 || columns > 4) return; // wider tables have no width to spare (per-level ones keep every cell on one line already)
			const widest = Array.from({ length: columns }, (_, i) => Math.max(0, ...rows.map((r) => (r[i] ? widthOf(textOf(r[i])) : 0))));
			const short = widest.map((w) => w > 0 && w <= SHORT);
			if (!short.some(Boolean) || widest[columns - 1] < LONG) return;
			if (widest.filter((w, i) => short[i]).reduce((a, b) => a + b, 0) > SHORT_TOTAL) return;
			for (const r of rows) r.forEach((c, i) => short[i] && ctx.setProperty(c, 'className', ['keep-line']));
		},
	},
});

// GFM footnotes come out with an English heading ("Footnotes"), English back-link labels and
// a "↩" glyph in the text. The heading is dropped (the twin has none, so the heading check
// would fail) and its name moves to the section's aria-label in the page's language; the
// glyph is drawn by CSS (`.data-footnote-backref::after`), since decoration is not page text.
const NOTES = {
	en: ['Notes', 'Back to reference'],
	'zh-tw': ['註解', '回到內文'],
	'zh-cn': ['注解', '回到正文'],
	ja: ['注', '本文に戻る'],
	ko: ['주석', '본문으로'],
};
const langOf = (url) => /\/src\/content\/docs\/(zh-tw|zh-cn|ja|ko)\//.exec(url?.pathname ?? '')?.[1] ?? 'en';

export const hastFootnotes = defineHastPlugin({
	name: 'footnotes-localised',
	element: {
		filter: ['section', 'h2', 'a'],
		visit(node, ctx) {
			const [label, back] = NOTES[langOf(ctx.fileURL)];
			const p = node.properties ?? {};
			if (node.tagName === 'section' && 'dataFootnotes' in p) {
				ctx.setProperty(node, 'id', 'footnote-label');
				ctx.setProperty(node, 'ariaLabel', label);
			} else if (node.tagName === 'h2' && p.id === 'footnote-label') {
				ctx.removeNode(node);
			} else if (node.tagName === 'a' && 'dataFootnoteBackref' in p) {
				// A note that several marks cite keeps one back-link, to the first mark.
				if (node.children?.some((c) => c.tagName === 'sup')) return ctx.removeNode(node);
				ctx.setProperty(node, 'ariaLabel', `${back} ${String(p.href).replace(/^#user-content-fnref-/, '')}`);
				ctx.setField(node, 'children', []);
			}
		},
	},
});
