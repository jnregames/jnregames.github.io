"""Static in-game art from build 436, grouped by the Unity catalogs."""
GROUPS = [
    ('campaign', 'Campaign bosses', 'Jefes de campaña',
     'Stinger Queen|Nebula Warden|Solar Sentinel|Venom Regent|Frost Matriarch|Brood Weaver|Inferno Mantis|Ember Hornet|Crimson Reaver|Storm Herald|Steelwing|Void Sovereign'),
    ('fighters', 'Enemy fighters', 'Cazas enemigos', 'E1|E2|E3|E4|E6|E7|E8'),
    ('ships', 'Player ships', 'Naves del jugador',
     'Vanguard|Azure Lance|Sunfalcon|Jade Talon|Starlancer|Violet Wraith|Nova Strike|Ember Spear|Aurora|Solar Kestrel|Frost Dart|Astral Wing|Prospector|Solar Crescent|Vanguard 20'),
]


def image(name, lazy=True):
    slug = name.lower().replace(' ', '-')
    loading = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    return f'<img src="/assets/roster/{slug}.webp" width="440" height="280" alt="" {loading}>'


def showcase(es):
    title = 'Crimson Reaver frente a Vanguard' if es else 'Crimson Reaver vs. Vanguard'
    caption = 'ARTE EN DESARROLLO' if es else 'DEVELOPMENT ART'
    lineup = ''.join(image(n, False) for n in ('E4','E2','E1','E3','E8'))
    return f'''<a href="#roster" class="encounter">
    {image('Crimson Reaver', False)}<span>{lineup}</span>{image('Vanguard 20', False)}
    <small>{caption}</small><strong>{title} ↘</strong></a>'''


def roster(es):
    title = 'Naves y enemigos' if es else 'Ships and enemies'
    note = ('Arte de la versión en desarrollo. Descubre las naves y los jefes secretos al jugar.' if es else
            'Artwork from the development build. Play to discover hidden ships and bosses.')
    controls, panels = [], []
    for key, en_label, es_label, names in GROUPS:
        label = es_label if es else en_label
        checked = ' checked' if not controls else ''
        controls.append(f'<input type="radio" name="fleet" id="{key}"{checked}><label for="{key}">{label}</label>')
        cards = []
        for name in names.split('|'):
            text = name
            if name == 'Vanguard 20':
                text = 'Vanguard · Reactor 20'
            cards.append(f'<li>{image(name)}{text}</li>')
        if key in ('campaign', 'ships'):
            label_hidden = ('Jefe secreto' if es else 'Hidden boss') if key == 'campaign' else ('Nave secreta' if es else 'Hidden ship')
            for decoy in (('Steelwing', 'Ember Hornet', 'Nebula Warden') if key == 'campaign' else ('Vanguard',)):
                cards.append(f'<li class="mystery"><span>{image(decoy)}</span>{label_hidden}</li>')
        panels.append(f'<ul class="{key}" aria-label="{label}">{"".join(cards)}</ul>')
    return f'''<section class="shell section" id="roster"><h2>{title}</h2><p class="section-intro">{note}</p>
    <div class="fleet" role="radiogroup" aria-label="{title}">{"".join(controls)}{"".join(panels)}</div></section>'''
