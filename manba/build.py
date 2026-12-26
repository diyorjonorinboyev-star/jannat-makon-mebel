"""Jannat Makon Mebel: GitHub saytini yig'ish.

Ishlatish (shu papkadan):
  python build.py                      -> ../index.html va ../s/ ulashish sahifalarini yangilaydi
  python build.py cover 123 rasm.jpg   -> 123-mahsulotga premium rasm qo'yadi va saytni yig'adi
  python build.py nocover 123          -> 123-mahsulotdan premium rasmni olib tashlaydi va saytni yig'adi
  python build.py tpl yo'l/index.tpl.html -> admin server uchun sahifa shablonini yozadi

Kerak: Python 3.9+ va Pillow (pip install pillow).
"""
import html, json, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # repo ildizi: index.html, p/, premium/, s/
SITE = 'https://diyorjonorinboyev-star.github.io/jannat-makon-mebel/'
TEL = '+998 71 504 00 01'
J = lambda *a: os.path.join(*a)


def logo():
    s = open(J(HERE, 'jannat-makon-logo-fonsiz.svg'), encoding='utf-8').read()
    e, n, m = re.findall(r' d="([^"]+)"', s)
    big = (f'<svg viewBox="0 0 2090 796" aria-hidden="true"><path fill="#F9BE80" d="{e}"/><g fill="#fff">'
           f'<path transform="translate(640 190) scale(2.95)" d="{n}"/><path transform="translate(640 430) scale(2.95)" d="{m}"/></g></svg>')
    em = f'<svg viewBox="0 0 469 796" aria-hidden="true"><path fill="currentColor" d="{e}"/></svg>'
    return big, em


def page(data=None):
    big, em = logo()
    h = open(J(HERE, 'src.html'), encoding='utf-8').read().replace('%%LOGO%%', big).replace('%%EM%%', em)
    return h if data is None else h.replace('%%DATA%%', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))


def load():
    return json.load(open(J(HERE, 'data.json'), encoding='utf-8'))


def save(d):
    json.dump(d, open(J(HERE, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


def cut_ids():
    f = J(HERE, 'cut.txt')
    return open(f).read().split() if os.path.exists(f) else []


def build():
    d = load()
    pdir = J(ROOT, 'premium')
    d['pc'] = sorted(f[:3] for f in os.listdir(pdir) if re.fullmatch(r'\d{3}\.jpg', f)) if os.path.isdir(pdir) else []
    cut = cut_ids()
    for p in d['P']:
        if p['id'][:3] in cut:
            p['im'] = p['im'] + [p['im'][0]]
    open(J(ROOT, 'index.html'), 'w', encoding='utf-8').write(page(d))
    share(load(), d['pc'])
    print('index.html va', len(d['P']), 'ta ulashish sahifasi yangilandi')


def share(d, pc):
    os.makedirs(J(ROOT, 's'), exist_ok=True)
    for p in d['P']:
        i = p['id'][:3]
        n = p['im'][0][0]
        f = J(ROOT, 'premium', i + '.jpg') if i in pc else (J(ROOT, n) if '/' in n else J(ROOT, 'p', i, n + '.webp'))
        im = Image.open(f).convert('RGB'); im.thumbnail((1200, 1200)); im.save(J(ROOT, 's', i + '.jpg'), quality=84)
        price = (('taxminan ' if p.get('e') else '') + f"{p['p']:,}".replace(',', ' ') + " so'm") if p.get('p') else "Narxini so'rang"
        desc = ' · '.join(x for x in [price, ('Rangi: ' + p['cl'][0]) if p['cl'][0] else '',
                                      ("O'lchami: " + p['s']) if p.get('s') else '', 'Jannat Makon Mebel', TEL] if x)
        t, ds, go = html.escape(p['n']), html.escape(desc), '../#p-' + p['id']
        open(J(ROOT, 's', i + '.html'), 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} · Jannat Makon Mebel</title>
<meta property="og:type" content="product"><meta property="og:site_name" content="Jannat Makon Mebel"><meta property="og:title" content="{t}"><meta property="og:description" content="{ds}">
<meta property="og:url" content="{SITE}s/{i}.html"><meta property="og:image" content="{SITE}s/{i}.jpg"><meta property="og:image:width" content="{im.width}"><meta property="og:image:height" content="{im.height}"><meta name="twitter:card" content="summary_large_image">
<script>location.replace({json.dumps(go).replace('<', chr(92) + 'u003c')})</script></head><body><p><a href="{html.escape(go)}">{t}</a></p></body></html>
''')


def product(d, i):
    for p in d['P']:
        if p['id'][:3] == i:
            return p
    sys.exit(f'{i} raqamli mahsulot topilmadi')


def cover(i, src):
    d = load(); p = product(d, i)
    im = Image.open(src).convert('RGB'); s = 1200 / max(im.size)
    if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    os.makedirs(J(ROOT, 'premium'), exist_ok=True); im.save(J(ROOT, 'premium', i + '.jpg'), quality=88)
    # galereya: premium rasm, keyin barcha asl rasmlar (birinchi element premium bilan almashadi)
    first = p['im'][0]
    if not (len(p['im']) > 1 and p['im'][1] == first):
        p['im'] = [first, first] + [m for m in p['im'] if m[0] != first[0]]
    save(d)
    c = [x for x in cut_ids() if x != i]; open(J(HERE, 'cut.txt'), 'w').write(' '.join(c) + '\n')
    build()


def nocover(i):
    d = load(); p = product(d, i)
    f = J(ROOT, 'premium', i + '.jpg')
    if os.path.exists(f): os.remove(f)
    seen, im = set(), []
    for m in p['im']:
        if m[0] not in seen: seen.add(m[0]); im.append(m)
    p['im'] = im; save(d)
    c = [x for x in cut_ids() if x != i]; open(J(HERE, 'cut.txt'), 'w').write(' '.join(c) + '\n')
    build()


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: build()
    elif a[0] == 'cover' and len(a) == 3: cover(a[1].zfill(3), a[2])
    elif a[0] == 'nocover' and len(a) == 2: nocover(a[1].zfill(3))
    elif a[0] == 'tpl' and len(a) == 2:
        h = page(); assert h.count('%%DATA%%') == 1; open(a[1], 'w', encoding='utf-8').write(h); print('shablon yozildi:', a[1])
    else: print(__doc__)
