# Rent Manager Scripting: Claude Code plugin and skill

This plugin teaches Claude Rent Manager's bracketed scripting language
(`[Tenant.Balance]`, `[System.If(...)]`, `[While(...)]`, `$_asof`, …). You use that language in letter and email
templates, Report Writer, automated notifications, Script Builder, UDFs, Apply Now emails,
Metered Utilities Plus, surveys and web-service notifications.

The skill bundles the **entire scripting section** of the Rent Manager Express help site
(https://rmxhelp.rentmanager.com/Topics/Express/Scripts/), scraped on 2026-12-09 and converted to
Markdown. Every file keeps its source URL on line 1.

| Content | Count |
|---|---|
| Guide pages (overview, class and function catalogs, system variables, Orion assistant) | 6 |
| Class pages | 36 |
| Detailed function pages | 270 |
| Indexing pages | 11 |
| Tool-specific function pages | 7 |
| Function index (one line per function, with syntax and where its page is) | ~680 entries |

The pages are merged into 14 Markdown files so that skill uploads sync reliably.
SKILL.md also lists the official help-site URLs in case the reference files are missing.

## Layout

```
.claude-plugin/plugin.json          plugin manifest
.claude-plugin/marketplace.json     lets this repo act as a plugin marketplace
skills/rent-manager-scripting/
  SKILL.md                          workflow, language cheat sheet, reference map
  references/function-index.md      greppable index of every function (start here)
  references/functions-*.md         function pages, A–C / D–L / M–R / S–Z
  references/classes.md             class pages
  references/indexing.md            index-order rules per class
  references/tool-specific.md       Apply Now, Late Fee Posting, MU-Plus, Surveys, Web Service, …
  references/guide-*.md             overview, catalogs, system variables
tools/refresh.sh                    re-scrape and rebuild the references when the docs change
```

## Install

**Claude Code, as a plugin:**

```
/plugin marketplace add jhk-dev/rmscript
/plugin install rent-manager-scripting@rent-manager-tools
```

For a local folder, use `/plugin marketplace add ./rent-manager-scripting`.

**Claude Code, as a standalone skill.** Copy `skills/rent-manager-scripting` to
`~/.claude/skills/` (for a personal skill) or `<project>/.claude/skills/` (for a project skill).

**Claude.ai or the Claude desktop app.** Upload `rent-manager-scripting-skill.zip` (the whole zip, not SKILL.md on its own) under
Settings → Capabilities → Skills.

## Usage

Just ask, for example: *"Write a tenant letter script that lists every open charge with date and amount,
and suppress the letter if the balance is 0."* The skill triggers on Rent Manager scripting topics.
You can also invoke it directly as `/rent-manager-scripting`.

## Refreshing the docs

```
pip install beautifulsoup4 markdownify
./tools/refresh.sh
```

The documentation content is © Rent Manager (London Computer Systems). It's bundled for personal
reference use, so check their terms before you redistribute it publicly.
