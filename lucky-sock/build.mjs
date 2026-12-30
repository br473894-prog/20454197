/* Packs the whole game into one HTML file that runs from a double-click.
   Usage: node build.mjs            writes lucky-sock.html next to this file
          node build.mjs out.html   writes somewhere else */
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(fileURLToPath(import.meta.url)), out = resolve(process.argv[2] || join(root, 'lucky-sock.html')), read = (f, enc = 'utf8') => readFileSync(join(root, f), enc);

let html = read('index.html');

/* fonts go into the stylesheet, the stylesheet goes into the page */
html = html.replace(/<link rel="stylesheet" href="([^"]+)">/g, (_, href) => {
  const css = read(href).replace(/url\(["']?([^"')]+\.ttf)["']?\)/g, (_, u) => `url(data:font/ttf;base64,${read(join(dirname(href), u), null).toString('base64')})`);
  return `<style>\n${css}\n</style>`;
});

/* the scripts share one global scope and run in order, so they can sit in the page exactly as they are */
html = html.replace(/<script src="([^"]+)"><\/script>/g, (_, src) => `<script>/* ${src} */\n${read(src).replace(/<\/(script)/gi, '<\\/$1')}\n</script>`);

if (/(?:src|href)="(?!data:|#)[^"]+\.(?:js|css)"/.test(html)) throw new Error('something is still linked from outside the file');
writeFileSync(out, html);
console.log(`${out}  ${(html.length / 1024).toFixed(0)} KB`);
