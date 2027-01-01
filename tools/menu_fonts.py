"""Keep the menu typography in single-file and web distributions."""
import base64

def embed_menu_fonts(page, src):
    for art in sorted((src/'assets/ui').glob('*.png')):
        data = base64.b64encode(art.read_bytes()).decode('ascii')
        page = page.replace('assets/ui/' + art.name, 'data:image/png;base64,' + data)
    fonts = src / 'fonts'
    for font in sorted(fonts.glob('*.woff2')):
        data = base64.b64encode(font.read_bytes()).decode('ascii')
        page = page.replace('fonts/' + font.name, 'data:font/woff2;base64,' + data)
    for license_file in sorted(fonts.glob('*-LICENSE.txt')):
        page += '<style>/*' + license_file.read_text() + '*/</style>'
    return page

def web_menu_fonts(src):
    """The game host serves JS and WebP only and disallows data: font URLs."""
    scripts = []
    for font in sorted((src / 'fonts').glob('*.woff2')):
        family, subset, weight, _ = font.stem.split('-')
        data = base64.b64encode(font.read_bytes()).decode('ascii')
        coverage = 'U+400-45F,U+490-491,U+2116' if subset == 'cyrillic' else 'U+0-024F'
        scripts.append(f"""document.fonts.add(new FontFace('Street{family.title()}',
 Uint8Array.from(atob('{data}'), c=>c.charCodeAt(0)),
 {{weight:'{weight}',unicodeRange:'{coverage}'}}))""")
    return ';\n'.join(scripts) + ';\n'
