import sys, os, re
from bs4 import BeautifulSoup
from markdownify import markdownify as md
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for fn in sorted(os.listdir(src)):
    html = open(os.path.join(src, fn), encoding='utf-8', errors='replace').read()
    s = BeautifulSoup(html, 'html.parser')
    main = s.find(id='mc-main-content') or s.body
    for t in main.select('script, style, img, .nocontent, .MCDropDownHotSpot_Icon, video, iframe, button'):
        t.decompose()
    title = (s.title.string or '').strip() if s.title else fn
    text = md(str(main), heading_style='ATX', bullets='-', strip=['a'], escape_underscores=False, escape_asterisks=False, escape_misc=False)
    text = re.sub(r'^# .*\n+', '', text, count=1)
    text = text.replace('arrow_forward', '>').replace('\xa0', ' ').replace('\u200b', '')
    text = re.sub(r'\n[ \t]+\n', '\n\n', text)
    text = re.sub(r'\n{3,}', '\n\n', text).strip()
    rel = fn.replace('Topics__Express__Scripts__', '').replace('MicroContent__Resources__MicroContent__', 'MicroContent__').replace('.htm', '.md')
    url = 'https://rmxhelp.rentmanager.com/' + fn.replace('__', '/')
    out = os.path.join(dst, rel.replace('__', '/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(f'<!-- Source: {url} -->\n# {title}\n\n' + text + '\n')
