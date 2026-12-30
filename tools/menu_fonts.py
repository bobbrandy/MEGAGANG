"""Keep the menu typography in single-file and web distributions."""
import base64

def embed_menu_fonts(page, src):
    fonts = src / 'fonts'
    for font in sorted(fonts.glob('*.woff2')):
        data = base64.b64encode(font.read_bytes()).decode('ascii')
        page = page.replace('fonts/' + font.name, 'data:font/woff2;base64,' + data)
    for license_file in sorted(fonts.glob('*-LICENSE.txt')):
        page += '<style>/*' + license_file.read_text() + '*/</style>'
    return page
