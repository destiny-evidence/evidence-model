#!/usr/bin/env bash
# Copy what the Pages site publishes into the folder named by $1.
set -euo pipefail
out="$1"
rm -rf "$out"
mkdir -p "$out"
cp -R README.md CHANGELOG.md guide docs examples ontology shapes "$out"/
cp .github/pages/_config.yml "$out"/_config.yml
