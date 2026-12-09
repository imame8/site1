from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = set()
        self.issues = []
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if data.get('id'): self.ids.add(data['id'])
        if tag == 'form': self.issues.append('formulaire inattendu')
        if tag == 'img' and not data.get('alt'): self.issues.append('image sans alternative')
        for key in ('href','src'):
            if data.get(key): self.refs.append(data[key])

pages = {}
issues = []
for path in ROOT.glob('*.html'):
    text = path.read_text(encoding='utf-8')
    parser = Page()
    parser.feed(text)
    pages[path.name] = parser
    issues += [f'{path.name}: {issue}' for issue in parser.issues]
    if '\ufffd' in text or '縺' in text or '譁' in text: issues.append(f'{path.name}: encodage suspect')
    if 'charset="utf-8"' not in text.lower(): issues.append(f'{path.name}: charset manquant')

checked = 0
for name, parser in pages.items():
    for ref in parser.refs:
        parsed = urlsplit(ref)
        if parsed.scheme == 'mailto': issues.append(f'{name}: lien mailto inattendu'); continue
        if parsed.scheme or parsed.netloc: continue
        pathname = unquote(parsed.path)
        destname = pathname or name
        dest = ROOT / destname
        checked += 1
        if not dest.is_file() or dest.name not in {p.name for p in dest.parent.iterdir()}:
            issues.append(f'{name}: ressource absente {ref}')
        elif parsed.fragment and destname in pages and parsed.fragment not in pages[destname].ids:
            issues.append(f'{name}: ancre absente {ref}')
for path in ROOT.glob('*.css'):
    for ref in re.findall(r'url\([\x27\x22]?(.*?)[\x27\x22]?\)', path.read_text(encoding='utf-8')):
        if urlsplit(ref).scheme or ref.startswith('data:'): continue
        checked += 1
        if not (ROOT / unquote(ref)).is_file(): issues.append(f'{path.name}: ressource absente {ref}')
if issues:
    raise SystemExit('\n'.join(issues))
print(f'OK : {len(pages)} pages UTF-8, {checked} liens/ressources, zéro formulaire ou mailto.')
