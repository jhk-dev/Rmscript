"""Merge the per-page reference tree into a few large files (skill uploads sync these reliably).
Usage: python3 bundle.py <references-dir>"""
import os, re, sys, shutil
S = sys.argv[1]
GROUPS = {  # folder -> list of (output file, first-letter range)
    'functions': [('functions-a-c.md', 'ABC'), ('functions-d-l.md', 'DEFGHIJKL'), ('functions-m-r.md', 'MNOPQR'), ('functions-s-z.md', 'STUVWXYZ')],
    'classes': [('classes.md', None)], 'indexing': [('indexing.md', None)], 'tool-specific': [('tool-specific.md', None)],
}
HEAD = {'functions': 'Rent Manager Script Functions ({})', 'classes': 'Rent Manager Script Classes',
        'indexing': 'Rent Manager Script Class Indexing', 'tool-specific': 'Rent Manager Tool-Specific Script Functions'}
where = {}  # 'functions/X.md' -> (outfile, title)
for folder, outs in GROUPS.items():
    d = os.path.join(S, folder)
    files = sorted(os.listdir(d), key=str.lower)
    for out, letters in outs:
        chosen = [f for f in files if letters is None or f[0].upper() in letters]
        parts = [f'# {HEAD[folder].format(letters and (letters[0] + "–" + letters[-1]) or "")}', '',
                 'Each section below is one page of the Rent Manager Express help. Search for "## <Name>" to jump to a page.', '']
        for f in chosen:
            t = open(os.path.join(d, f)).read()
            src = re.match(r'<!-- Source: (\S+) -->', t).group(1)
            body = t.split('\n', 1)[1]
            title = re.match(r'# (.+)', body).group(1)
            body = re.sub(r'^(#{1,5}) ', r'#\1 ', body, flags=re.M)  # demote headings
            body = body.replace(f'## {title}', f'## {title}\n\nSource: {src}', 1)
            parts += [body.strip(), '', '---', '']
            where[f'{folder}/{f}'] = (out, title)
        open(os.path.join(S, out), 'w').write('\n'.join(parts))
    shutil.rmtree(d)
idx = os.path.join(S, 'function-index.md')
t = open(idx).read()
t = re.sub(r'(functions|classes)/([\w.-]+\.md)', lambda m: '{} § "{}"'.format(*where[m.group(0)]) if m.group(0) in where else m.group(0), t)
open(idx, 'w').write(t)
print(f'bundled {len(where)} pages')
