"""Validate public HTML, assets and disclosure boundaries without third-party packages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, re
ROOT = Path(__file__).resolve().parents[1]
errors=[]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs=[]; self.ids=set(); self.h1=0; self.title=False; self.canonical=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag=='h1': self.h1+=1
        if tag=='title': self.title=True
        if tag=='link' and a.get('rel')=='canonical': self.canonical=True
        if tag=='img' and (not a.get('alt') or not a.get('width') or not a.get('height')): errors.append('Image lacks alt or dimensions')
        for k in ['href','src','data']:
            if a.get(k): self.refs.append(a[k])
pages={}
for path in ROOT.glob('*.html'):
    p=Page(); text=path.read_text(encoding='utf-8'); p.feed(text); pages[path.name]=p
    if p.h1!=1 or not p.title or not p.canonical: errors.append(f'{path.name}: invalid page heading or metadata')
    for token in ['AAAI 2027','ICASSP 2027','CVPR 2027','student identification','passport','GITHUB_TOKEN','ghp_']:
        if token in text: errors.append(f'{path.name}: prohibited disclosure token')
for name,p in pages.items():
    for ref in p.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc: continue
        target=unquote(u.path).lstrip('/') or (name if u.fragment else 'index.html')
        if not (ROOT/target).is_file(): errors.append(f'{name}: missing {ref}')
        if u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids: errors.append(f'{name}: missing fragment {ref}')
d=json.loads((ROOT/'data/academic.json').read_text(encoding='utf-8'))
if not d['cv']['approved'] and any(ROOT.glob('cv/*.pdf')): errors.append('Unapproved PDF in public checkout')
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} pages; internal links, fragments, image attributes, metadata and disclosure checks')
