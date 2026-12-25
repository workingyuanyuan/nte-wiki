// Reads page frontmatter straight from disk, for scripts that run outside Astro
// (scripts/check-dist.mjs).

import { readdirSync, readFileSync } from 'node:fs';
import { join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { isDeepStrictEqual } from 'node:util';
import { parse } from 'yaml';

const DOCS_DIR = fileURLToPath(new URL('../content/docs/', import.meta.url));

function walk(dir) {
	return readdirSync(dir, { withFileTypes: true }).flatMap((e) =>
		e.isDirectory() ? walk(join(dir, e.name)) : e.name.endsWith('.md') ? [join(dir, e.name)] : []
	);
}

/** The Markdown file of every page. */
export const pageFiles = () => walk(DOCS_DIR);

/**
 * Every page as `{ id, data }`, with ids matching the content collection ids. `cache`
 * (has, get, set by key; scripts/check-pool.mjs) keeps parsed frontmatter between runs, keyed by
 * `key(file)`, which must change with the file's text; then a kept page's file is not read. A value
 * JSON cannot carry is parsed every time.
 */
export function readPages({ cache, key } = {}) {
	const frontmatter = (file) => {
		const k = cache && 'frontmatter ' + key(file);
		if (cache?.has(k)) return cache.get(k);
		const match = /^---\n([\s\S]*?)\n---/.exec(readFileSync(file, 'utf8'));
		const data = match ? parse(match[1]) : {};
		if (cache && isDeepStrictEqual(JSON.parse(JSON.stringify(data)), data)) cache.set(k, data);
		return data;
	};
	return pageFiles()
		.map((file) => {
			const rel = relative(DOCS_DIR, file).replace(/\\/g, '/').replace(/\.md$/, '');
			const id = rel === 'index' ? 'index' : rel.replace(/\/index$/, '');
			return { id, data: frontmatter(file) };
		})
		.filter((page) => !page.data.draft)
		.sort((a, b) => a.id.localeCompare(b.id));
}
