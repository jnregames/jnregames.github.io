"""Build both dependency-free language pages. Run from this repository's root."""
from pathlib import Path
from urllib.parse import urlencode
import html,json
from roster import roster, showcase
ROOT=Path(__file__).resolve().parents[1]
BASE='https://jnregames.github.io'
COPY={
'en':dict(title='Galaxiga Retro Arcade Shooter for Android | JNR Games',description='Dodge alien formations, collect power-ups, and face arcade space bosses in Galaxiga for Android. Watch gameplay and get it on Google Play.',tag='ANDROID · RETRO ARCADE SPACE SHOOTER',headline='One more wave.\nOne more try.',intro='Pilot your fighter through alien formations, dodge incoming fire, and take on bosses with their own attack patterns.',download='Get it on Google Play',watch='Watch trailer',disclosure='Contains ads and in-app purchases.',navgame='The game',navpreview='Trailer',navupdate='Next update',switch='Español',switchurl='/es/',skip='Skip to content',gallery='In the arcade',gallerynote='December gameplay from Galaxiga Retro.',captions=['Shielded formation', 'Ember Hornet in a frenzy', 'Incoming dive squadrons'],alts=['A fighter fires into a ring of shielded enemies.', 'Ember Hornet fires green beams as the player dodges a fireball.', 'A dive warning appears as the player fires up the right flank.'],videotitle='Galaxiga Retro trailer',videonote='Watch the trailer here or open it on YouTube.',videofallback='Watch on YouTube',closing='Ready for your next run?',closingtext='Galaxiga Retro Arcade Shooter is available for Android.',footer='Retro space battles from JNR Games.',privacy='Privacy policy',support='Contact support',press='Press kit',previewbadge='GAMEPLAY'),
'es':dict(title='Galaxiga: juego de naves arcade para Android | JNR Games',description='Esquiva formaciones alienígenas, recoge mejoras y combate contra jefes espaciales en Galaxiga para Android. Mira el juego y descárgalo en Google Play.',tag='ANDROID · JUEGO DE NAVES ARCADE',headline='Otra oleada.\nOtro intento.',intro='Pilota tu nave entre formaciones alienígenas, esquiva los disparos y enfréntate a jefes con sus propios patrones de ataque.',download='Descargar en Google Play',watch='Ver tráiler',disclosure='Contiene anuncios y compras integradas.',navgame='El juego',navpreview='Tráiler',navupdate='Próxima actualización',switch='English',switchurl='/',skip='Saltar al contenido',gallery='En el juego',gallerynote='Capturas de Galaxiga Retro de diciembre.',captions=['Formación con escudos', 'El frenesí de Ember Hornet', 'Escuadrones en picado'],alts=['Una nave dispara contra un anillo de enemigos con escudos.', 'Ember Hornet dispara rayos verdes mientras la nave esquiva una bola de fuego.', 'Aparece una alerta de ataque en picado mientras la nave dispara por la derecha.'],videotitle='Tráiler de Galaxiga Retro',videonote='Reproduce el tráiler aquí o ábrelo en YouTube.',videofallback='Ver en YouTube',closing='¿Listo para otra partida?',closingtext='Galaxiga Retro Arcade Shooter está disponible para Android.',footer='Batallas espaciales retro de JNR Games.',privacy='Política de privacidad',support='Contactar con asistencia',press='Material de prensa',previewbadge='JUGABILIDAD')}
release=json.loads((ROOT/'content/release.json').read_text())
for lang,c in COPY.items():
 version=html.escape(release['version'])
 es=lang=='es'
 c['title']=f"Galaxiga Retro {version} | JNR Games"
 c['tag']=f"Galaxiga Retro {version} · " + ('En desarrollo' if es else 'In development')
 c['navgame']='Novedades' if es else 'Updates'
 c['featureshead']=('Novedades de la versión ' if es else 'Inside version ') + version
 c['featuresintro']=('En pruebas para Android' if es else 'In testing for Android')
 c['features']=[(f'{i:02}', *map(html.escape, item[lang])) for i,item in enumerate(release['features'],1)]
 canonical=BASE+('/es/' if lang=='es' else '/')
 ref=urlencode(dict(utm_source='website',utm_medium='organic',utm_campaign='game_page',utm_content=lang))
 store='https://play.google.com/store/apps/details?id=com.jnr.galaxiga&'+urlencode({'referrer':ref})
 link=html.escape(store,quote=True)
 features=''.join(f'<article><span class="feature-number">{n}</span><h3>{t}</h3><p>{b}</p></article>' for n,t,b in c['features'])
 gallery_assets=[('arcade-shields',1920),('arcade-frenzy',1920),('arcade-squadrons',1920)]
 gallery=''.join(f'<figure><a href="/assets/{f}.webp" aria-label="{a}"><img src="/assets/{f}.webp" alt="{a}" width="1080" height="{height}" loading="lazy"></a><figcaption>{t}</figcaption></figure>' for (f,height),a,t in zip(gallery_assets,c['alts'],c['captions']))
 schema={'@context':'https://schema.org','@type':'VideoGame','name':'Galaxiga Retro Arcade Shooter','url':canonical,'image':BASE+'/assets/key-art.webp','operatingSystem':'Android','genre':['Arcade','Space shooter'],'author':{'@type':'Organization','name':'JNR Games'},'sameAs':'https://play.google.com/store/apps/details?id=com.jnr.galaxiga'}
 page=f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title><meta name="description" content="{c['description']}">
<link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="en" href="{BASE}/"><link rel="alternate" hreflang="es" href="{BASE}/es/"><link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta property="og:title" content="{c['title']}"><meta property="og:description" content="{c['description']}"><meta property="og:image" content="{BASE}/assets/key-art.webp"><meta property="og:image:width" content="1024"><meta property="og:image:height" content="500"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#07111d"><link rel="icon" href="/assets/icon.webp" type="image/webp"><link rel="stylesheet" href="/assets/style.css?v={version}-arcade">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head><body><a class="skip" href="#main">{c['skip']}</a>
<header class="shell"><a class="brand" href="{'/es/' if lang=='es' else '/'}"><img src="/assets/icon.webp" width="44" height="44" alt=""><span>JNR GAMES<span class="brand-sub">GALAXIGA</span></span></a><nav aria-label="{'Principal' if lang=='es' else 'Main'}"><a class="update-nav" href="#roster">{'Naves' if lang=='es' else 'Fleet'}</a><a href="#game">{c['navgame']}</a><a href="#preview">{c['navpreview']}</a><a class="language" href="{c['switchurl']}" lang="{'en' if lang=='es' else 'es'}" hreflang="{'en' if lang=='es' else 'es'}">{c['switch']}</a></nav></header>
<main id="main"><section class="hero shell"><div class="hero-copy"><p class="eyebrow">{c['tag']}</p><h1>{c['headline'].replace(chr(10),'<br>')}</h1><p class="lead">{c['intro']}</p><div class="actions"><a class="button primary" href="{link}"><span aria-hidden="true">▶</span> {c['download']}</a><a class="text-link" href="#preview">{c['watch']} <span aria-hidden="true">↗</span></a></div><p class="disclosure">{c['disclosure']}</p></div>{showcase(lang=='es')}</section>
<section class="section shell" id="game"><p class="eyebrow">GALAXIGA / ANDROID</p><h2>{c['featureshead']}</h2><p class="section-intro">{c['featuresintro']}</p><div class="features">{features}</div></section>
<div id="update">{roster(lang=='es')}</div>
<section class="section shell"><div class="section-heading"><h2>{c['gallery']}</h2><p>{c['gallerynote']}</p></div><div class="gallery home-gallery">{gallery}</div></section>
<section class="section shell video-section" id="preview"><div><p class="eyebrow">{c['previewbadge']}</p><h2>{c['videotitle']}</h2><p class="section-intro">{c['videonote']}</p><a class="text-link" href="https://youtu.be/eZL8MwIR_dI?si=RkzbUANEgiAdFIXZ">{c['videofallback']} ↗</a></div><div class="video-container"><a class="video-preview" href="https://youtu.be/eZL8MwIR_dI?si=RkzbUANEgiAdFIXZ" data-youtube="eZL8MwIR_dI" aria-label="{c['watch']}"><img src="/assets/roster/ember-hornet.webp" width="392" height="240" alt="" loading="lazy"><span class="video-play">▶ {c['watch']}</span></a></div></section>

<section class="closing shell"><h2>{c['closing']}</h2><p>{c['closingtext']}</p><a class="button primary" href="{link}">{c['download']} ↗</a><p class="disclosure">{c['disclosure']}</p></section></main>
<footer class="shell"><div><strong>JNR GAMES</strong><p>{c['footer']}</p>
<p>{'Suscríbete a' if lang=='es' else 'Subscribe to'} <a class="text-link" href="https://www.youtube.com/@jnrgames7941">@jnrgames7941</a> {'en YouTube y busca' if lang=='es' else 'on YouTube and explore'} <a class="text-link" href="https://www.instagram.com/explore/tags/galaxigaretro/">#galaxigaretro</a> {'en' if lang=='es' else 'on'} Instagram.</p></div><div class="footer-links"><a href="https://jnregames.github.io/game/privacy-policy.txt">{c['privacy']}</a><a href="mailto:recommsip@gmail.com">{c['support']}</a><a href="/assets/galaxiga-press-kit.zip">{c['press']} ↓</a></div></footer>
<script src="/assets/video.js?v=arcade" defer></script></body></html>'''
 (ROOT/('es/index.html' if lang=='es' else 'index.html')).write_text(page,encoding='utf-8')
print('Built English and Spanish pages')

from release_pages import build_release_pages
build_release_pages(ROOT, BASE)
print('Built legacy redirects')
