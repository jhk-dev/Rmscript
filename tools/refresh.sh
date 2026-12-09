#!/usr/bin/env bash
# Re-scrape the Rent Manager scripting docs and rebuild skills/rent-manager-scripting/references.
# Needs: curl, python3 with beautifulsoup4 + markdownify (pip install beautifulsoup4 markdownify)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; WORK="$(mktemp -d)"
S="$ROOT/skills/rent-manager-scripting/references"
curl -sSL https://rmxhelp.rentmanager.com/Sitemap.xml | grep -oE '<loc>[^<]+/Topics/Express/Scripts/[^<]+\.htm' | sed 's/<loc>//' > "$WORK/urls.txt"
mkdir -p "$WORK/pages"
xargs -P 8 -I{} sh -c 'u="{}"; f=$(echo "$u" | sed "s#https://rmxhelp.rentmanager.com/##; s#/#__#g"); curl -sSL --retry 3 -o "'"$WORK"'/pages/$f" "$u"' < "$WORK/urls.txt"
python3 -I "$ROOT/tools/conv.py" "$WORK/pages" "$WORK/md"
rm -rf "$S"; mkdir -p "$S"/{guide,classes,functions,indexing,tool-specific}
M="$WORK/md"
cp "$M"/{Scripting,Classes,Functions,Functions-Tool-Specific,System-Variables,Orion-Script-Assistant}.md "$S/guide/"
cp "$M"/Class/*.md "$S/classes/"; cp "$M"/Functions/*.md "$S/functions/"; cp "$M"/Index/*.md "$S/indexing/"
for f in "$M"/*.md; do case "$(basename "$f")" in Scripting.md|Classes.md|Functions.md|Functions-Tool-Specific.md|System-Variables.md|Orion-Script-Assistant.md) ;; *) cp "$f" "$S/tool-specific/";; esac; done
python3 -I "$ROOT/tools/index.py" "$S"
python3 -I "$ROOT/tools/bundle.py" "$S"
for f in "$S"/guide/*.md; do mv "$f" "$S/guide-$(basename "$f")"; done; rmdir "$S/guide"
sed -i 's#guide/#guide-#g' "$S/function-index.md"
python3 -I "$ROOT/tools/embed.py" "$ROOT/skills/rent-manager-scripting"
echo "Refreshed $(find "$S" -name '*.md' | wc -l) reference files"
