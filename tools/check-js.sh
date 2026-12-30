#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
find maps tools -type f \( -name '*.js' -o -name '*.cjs' \) -print0 | xargs -0 -n1 node --check
