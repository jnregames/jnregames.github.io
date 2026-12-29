"""Dependency-free checks for generated pages and their local navigation."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote, parse_qs
import json

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.ids, self.links, self.meta = path, set(), [], {}
        self.h1, self.canonical, self.lang, self.alts = 0, None, None, []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, (self.path, 'duplicate id', a['id'])
            self.ids.add(a['id'])
        if tag == 'html': self.lang = a.get('lang')
        if tag == 'h1': self.h1 += 1
        if tag == 'meta': self.meta[a.get('name', a.get('property'))] = a.get('content')
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical = a['href']
        if tag == 'img':
            assert 'alt' in a and 'width' in a and 'height' in a, (self.path, a)
        if tag in ('a', 'link', 'img', 'source', 'video'):
            self.links.extend(a[k] for k in ('href', 'src', 'poster') if k in a)

pages = {p: Page(p) for p in ROOT.rglob('*.html') if '.git' not in p.parts}
for path, page in pages.items():
    if path.parent.name == '3-1-0':
        home = '/es/' if page.lang == 'es' else '/'
        assert page.canonical == 'https://jnregames.github.io' + home
        assert f'content="0;url={home}#game"' in path.read_text()
    else:
        assert page.h1 == 1 and page.lang in ('en', 'es'), path
        assert all(page.meta.get(k) for k in ('description','viewport','og:title','og:description','og:image','og:url','twitter:card')), path
        expected = 'https://jnregames.github.io/' + str(path.relative_to(ROOT).parent).replace('.', '').strip('/')
        expected = expected.rstrip('/') + '/'
        assert page.canonical == expected == page.meta['og:url'], (path, expected)
    for link in page.links:
        u = urlsplit(link)
        if u.netloc == 'play.google.com':
            assert u.path == '/store/apps/details' and parse_qs(u.query).get('id') == ['com.jnr.galaxiga'], link
        if u.scheme or u.netloc: continue
        target = ROOT / unquote(u.path).lstrip('/') if u.path.startswith('/') else path.parent / unquote(u.path)
        if not u.path: target = path
        if target.is_dir(): target /= 'index.html'
        assert target.exists(), (path, link)
        if u.fragment and target in pages: assert u.fragment in pages[target].ids, (path, link)
config = json.loads((ROOT/'content/release.json').read_text())
assert config['status'] == 'in_development'
for path in (ROOT/'index.html', ROOT/'es/index.html'):
    page = pages[path]
    assert 'roster' in page.ids and config['version'] in path.read_text()
    public_art = {link for link in page.links if link.startswith('/assets/roster/')}
    assert len(public_art) == 34
    assert public_art == {'/' + str(f.relative_to(ROOT)) for f in (ROOT/'assets/roster').glob('*.webp')}
    assert len({link for link in page.links if link.startswith('/assets/arcade-')}) == 3
    assert 'data-youtube="eZL8MwIR_dI"' in path.read_text()
    assert '3.1.0' not in path.read_text()
feeds = [json.loads((ROOT / path).read_text(encoding='utf-8')) for path in
         ('devlog.json', 'es/devlog.json', 'fr/devlog.json')]
reference = feeds[0]
for feed in feeds:
    assert set(feed) == {'version', 'updated', 'entries'}
    assert feed['version'] == reference['version'] and feed['updated'] == reference['updated']
    assert len(feed['entries']) <= 3 and len(feed['entries']) == len(reference['entries'])
    invitation = feed['entries'][0]['body'].splitlines()[-1]
    assert '#galaxigaretro' in invitation and '@jnrgames7941' in invitation, 'Keep the social invitation on the newest note'
    for entry, original in zip(feed['entries'], reference['entries']):
        assert set(entry) == {'date', 'category', 'title', 'body'}
        assert entry['date'] == original['date']
        assert all(isinstance(entry[key], str) and entry[key].strip() for key in entry)
print(f'PASS: {len(pages)} pages and {len(feeds)} aligned developer notes feeds')
