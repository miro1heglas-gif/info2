# Info2 – zostavenie aplikácie do jedného súboru app/index.html.
# Použitie (z koreňa repozitára):  python3 zdroje/build.py
# Potrebuje len Python 3 (bez ďalších balíkov).
#
# Poskladá:
#   zdroje/vendor/vue.global.prod.js          Vue 3 (MIT), vložené do stránky
#   zdroje/desktop/blk00.js … blk20.js        logika a dáta desktopu Info Designer B (bez zmeny)
#   zdroje/desktop/nahlady.css                štýly náhľadov displeja z desktopu
#   zdroje/aplikacia/m.css, m_*.js, ver.js    mobilné rozhranie Info2 a kontrola novej verzie
# Zapíše app/index.html, app/version.json a číslo verzie do úvodnej stránky index.html.
import os, re, json, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = os.path.join(ROOT, 'zdroje')
rd = lambda *p: open(os.path.join(Z, *p), encoding='utf-8').read()
wr = lambda p, s: open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='').write(s)

VER = rd('verzia.txt').split()[0]
try:
    from zoneinfo import ZoneInfo
    now = datetime.datetime.now(ZoneInfo('Europe/Bratislava'))
except Exception:
    now = datetime.datetime.now()
BUILD = os.environ.get('WZ_BUILD') or now.strftime('%Y%m%d-%H%M')

# bloky desktopu (ich počet sa riadi súbormi v zdroje/desktop)
names = sorted(f for f in os.listdir(os.path.join(Z, 'desktop')) if re.match(r'blk\d+\.js$', f))
blocks = [rd('desktop', f) for f in names]

# polia sekcií pre LED tabuľu (LEDF) desktop drží len vnútri modulu editora snímky – sprístupnia sa ako A.SNFL
for k, b in enumerate(blocks):
    i = b.find('const LEDF = {')
    if i < 0:
        continue
    d = 0; j = b.index('{', i)
    for p in range(j, len(b)):
        if b[p] == '{': d += 1
        elif b[p] == '}':
            d -= 1
            if d == 0:
                end = b.index(';', p) + 1; break
    blocks[k] = b[:end] + ' A.SNFL = LEDF;' + b[end:]
    break

# schematická mapa Slovenska (hranica, rieky, cesty) z modulu Miesta
mapb = next(b for b in blocks if 'const BORDER = ' in b)
lit = lambda n: re.search(r'const ' + n + r' = (\[.*?\]);', mapb, re.S).group(1)
geo = 'window.MGEO = { B: %s, R: %s, RD: %s };' % (lit('BORDER'), lit('RIVERS'), lit('ROADS'))

css = rd('aplikacia', 'm.css') + '\n/* ===== náhľady displeja z desktopu ===== */\n' + rd('desktop', 'nahlady.css')
APP = ['m_core.js', 'm_mode.js', 'm_home.js', 'm_content.js', 'm_msg.js', 'm_ai.js', 'm_more.js']
app = ''.join(rd('aplikacia', f) + '\n' for f in APP)
ver = rd('aplikacia', 'ver.js').replace('__VER__', VER).replace('__BUILD__', BUILD)

def scr(s):
    return '<script>\n' + s.replace('</script', '<\\/script') + '\n</script>\n'

html = ('<!DOCTYPE html>\n<html lang="sk">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<meta name="color-scheme" content="light dark">\n<meta name="theme-color" content="#000000">\n'
        '<meta name="wz-build" content="' + BUILD + '">\n'
        '<meta name="application-name" content="Info2">\n<meta name="apple-mobile-web-app-title" content="Info2">\n'
        '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-status-bar-style" content="black">\n'
        '<link rel="manifest" href="manifest.json">\n'
        '<link rel="icon" href="ikony/ikona.svg" type="image/svg+xml">\n<link rel="icon" href="ikony/ikona-32.png" sizes="32x32" type="image/png">\n'
        '<link rel="apple-touch-icon" href="ikony/apple-touch-icon.png">\n'
        '<title>Info2</title>\n'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700;800&display=swap">\n'
        '<style>\n' + css + '\n</style>\n</head>\n<body>\n<div id="app"></div>\n'
        + scr(ver) + scr(rd('vendor', 'vue.global.prod.js')) + ''.join(scr(b) for b in blocks) + scr(geo) + scr(app + '\nM.boot();')
        + '</body>\n</html>\n')
wr('app/index.html', html)
wr('app/version.json', json.dumps({'v': VER, 'b': BUILD}) + '\n')

# úvodná stránka: verzia a čas zostavenia
ip = os.path.join(ROOT, 'index.html')
ix = open(ip, encoding='utf-8').read()
ix = re.sub(r'<meta name="wz-build" content="[^"]*">', '<meta name="wz-build" content="' + BUILD + '">', ix)
ix = re.sub(r'<span id="ver">[^<]*</span>', '<span id="ver">' + VER + ' · ' + BUILD[6:8].lstrip('0') + '. ' + BUILD[4:6].lstrip('0') + '. ' + BUILD[0:4] + ' ' + BUILD[9:11] + ':' + BUILD[11:13] + '</span>', ix)
wr('index.html', ix)
print('app/index.html', len(html), 'znakov · verzia', VER, '· zostavenie', BUILD, '· blokov desktopu', len(blocks))
