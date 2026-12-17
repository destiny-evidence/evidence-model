#!/usr/bin/env bash
# Preview the Pages site locally, as .github/workflows/pages.yml builds it.
#
#   .github/pages/serve.sh
#
# Needs Ruby 3 and Bundler. The first run installs the gems in
# .github/pages/vendor. Then open http://127.0.0.1:4000/evidence-model/
# Edits to the guide need a restart: the site is built from a copy.
set -euo pipefail
cd "$(dirname "$0")/../.."

export BUNDLE_GEMFILE="$PWD/.github/pages/Gemfile"
export BUNDLE_PATH="$PWD/.github/pages/vendor"
export PAGES_REPO_NWO="destiny-evidence/evidence-model"
export LANG=C.UTF-8 LC_ALL=C.UTF-8

bundle install --quiet
.github/pages/stage.sh .github/pages/site
bundle exec jekyll serve --source .github/pages/site --destination .github/pages/_site "$@"
