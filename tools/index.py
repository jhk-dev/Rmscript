import re, os, sys
S = sys.argv[1]
fdir = os.path.join(S, 'functions'); detail = {f[:-3].lower(): f for f in os.listdir(fdir)}
cdir = os.path.join(S, 'classes')
out = ['# Rent Manager Script Function Index', '',
 'One line per function: name — syntax(es) by class — short description — detail page (if one exists).',
 'Generated from guide/Functions.md (the full catalog, which also lists per-class descriptions, warnings and related preferences).',
 'Grep this file first, e.g. `grep -i "balance" function-index.md`.', '']
def rows(path):
    for line in open(path):
        if line.startswith('| ') and not line.startswith('| Function |') and not line.startswith('| ---'):
            cells = [c.strip() for c in line.strip().strip('|').split(' | ')]
            if len(cells) >= 2: yield cells[0], ' | '.join(cells[1:])
def first_sentence(t):
    t = re.sub(r'\[[^\]]*\]', '', t).strip()
    m = re.match(r'(.+?\.)(\s|$)', t)
    s = (m.group(1) if m else t)[:220]
    return s.strip()
n = 0
for title, src in [('Core functions', 'guide/Functions.md'), ('Tool-specific functions', 'guide/Functions-Tool-Specific.md')]:
    out += [f'## {title}', '']
    for name, body in rows(os.path.join(S, src)):
        syn = sorted(set(re.findall(r'\[[^\[\]]{1,160}\]', body)), key=body.find)
        key = name.replace(' ', '-').lower()
        d = f' → functions/{detail[key]}' if key in detail else ''
        out.append(f'- **{name}** — {"; ".join("`"+s+"`" for s in syn[:6])}{" (+more)" if len(syn)>6 else ""} — {first_sentence(body)}{d}')
        n += 1
    out.append('')
linked = {l.split('→ functions/')[1] for l in out if '→ functions/' in l}
extra = []
for f in sorted(os.listdir(fdir)):
    if f in linked: continue
    t = open(os.path.join(fdir, f)).read()
    title = re.search(r'^# (.+?)(?: Function)?(?: \(Script\))?$', t, re.M).group(1)
    syn = list(dict.fromkeys(re.findall(r'^\| [^|]+ \| (\[[^\]]+\])', t, re.M)))
    body = re.sub(r'<!--[^\n]*-->\n# [^\n]*\n', '', t, flags=0).strip().split('\n')[0]
    extra.append(f'- **{title}** — {"; ".join("`"+s+"`" for s in syn[:6])} — {first_sentence(body)} → functions/{f}')
if extra:
    out += ['## Functions with detail pages not listed in the main catalog', ''] + extra + ['']
out += ['## Classes', '']
for f in sorted(os.listdir(cdir)):
    out.append(f'- {f[:-3]} → classes/{f}')
open(os.path.join(S, 'function-index.md'), 'w').write('\n'.join(out) + '\n')
print(n, 'functions;', sum(1 for l in out if '→ functions/' in l), 'with detail pages')
