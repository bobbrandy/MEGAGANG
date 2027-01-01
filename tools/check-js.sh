#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
find maps tools -type f \( -name '*.js' -o -name '*.cjs' \) -print0 | xargs -0 -n1 node --check

# Classic scripts share global declarations in the browser. Check the combined
# source as well, so collisions between different files fail before packaging.
node <<'JS'
const fs = require('node:fs')
const vm = require('node:vm')
const html = fs.readFileSync('maps/center.html', 'utf8')
const scripts = []
for (const [, attrs, inline] of html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)) {
  const type = attrs.match(/\btype=["']([^"']*)["']/i)?.[1]
  if (type && !/^(application|text)\/(java|ecma)script$/i.test(type)) continue
  const src = attrs.match(/\bsrc=["']([^"']+)["']/i)?.[1]
  if (src && /^(?:\w+:|\/\/)/.test(src)) continue
  scripts.push(src ? fs.readFileSync('maps/' + src.split(/[?#]/)[0], 'utf8') : inline)
}
if (scripts.length < 2) throw Error('Expected shared scripts in maps/center.html')
new vm.Script(scripts.join('\n;\n'), { filename: 'maps/center.html' })
JS
