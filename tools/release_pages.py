"""Keep old campaign URLs working without advertising retired releases."""


def build_release_pages(root, base):
    urls = []
    for lang, home, label in [('en', '/', 'Game updates'), ('es', '/es/', 'Novedades')]:
        urls.append(f'<url><loc>{base}{home}</loc></url>')
        target = root / home.strip('/') / 'galaxiga/updates/3-1-0/index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Galaxiga Retro — {label}</title>
<link rel="canonical" href="{base}{home}">
<meta http-equiv="refresh" content="0;url={home}#game">
</head><body><a href="{home}#game">{label}</a></body></html>
''', encoding='utf-8')
    (root / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(urls) + '\n</urlset>\n', encoding='utf-8')
