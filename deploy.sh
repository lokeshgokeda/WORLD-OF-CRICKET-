#!/usr/bin/env bash
# Usage: bash deploy.sh https://github.com/YOUR-USER/YOUR-REPO.git [branch]
# Publishes this folder to GitHub. Then enable Settings > Pages > Deploy from a branch > main / (root).
set -e
REMOTE="${1:?Give the GitHub repo URL, e.g. https://github.com/you/world-of-cricket.git}"
BRANCH="${2:-main}"
cd "$(dirname "$0")"
[ -d .git ] || git init -q
git checkout -q -B "$BRANCH"
git add -A
git commit -q -m "Ascension Cricket V58" || echo "Nothing new to commit"
git remote remove origin 2>/dev/null || true
git remote add origin "$REMOTE"
git push -u origin "$BRANCH" --force-with-lease || git push -u origin "$BRANCH"
echo "Pushed. In GitHub: Settings > Pages > Deploy from a branch > $BRANCH / (root). Live in about a minute."
