# usage: python -I build.py <site_root>   — writes <root>/{ko,zh,ru}/*.html and the language switcher on every page
import re, sys, json, os
root = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
PAGES = ['index.html', 'about.html', 'technology.html', 'products.html', 'certifications.html', 'inquiry.html'] + [f'products-{l}.html' for l in ('plant-extract-care', 'tailor-made-care', 'biome-vegan-care', 'mystic-light-care', 'vysl-beauty-device')]
LANGS = [('en', 'EN'), ('ko', 'KO'), ('zh', '中文'), ('ru', 'RU')]
LABEL = {'en': 'Language', 'ko': '언어', 'zh': '语言', 'ru': 'Язык'}
en = json.load(open(f'{here}/en.json', encoding='utf-8'))
SWITCH = re.compile(r'<span class="lang"[^>]*>.*?</span>\s*(?=</header>|\n)', re.S)

def switcher(cur, page):
    up = '' if cur == 'en' else '../'
    out = []
    for code, label in LANGS:
        if code == cur:
            out.append(f'<b aria-current="true">{label}</b>')
        else:
            href = up + ('' if code == 'en' else code + '/') + page
            out.append(f'<a href="{href}" lang="{code}" hreflang="{code}">{label}</a>')
    return f'<span class="lang" role="group" aria-label="{LABEL[cur]}">' + ' · '.join(out) + '</span>'

def load(lang):
    tr = {}
    for line in open(f'{here}/{lang}.txt', encoding='utf-8'):
        if '\t' not in line: continue
        i, t = line.rstrip('\n').split('\t', 1)
        t = t.replace("'", '’').replace('"', '”')
        tr[en[int(i)]] = t
    return tr

def translate(src, tr):
    # one pass, longest first, so a matched phrase is never re-translated; untranslated strings (brand names) map to themselves and stay protected
    m = {s: tr.get(s, s) for s in en}
    m.update({s.replace('&', '&amp;'): t.replace('&', '&amp;') for s, t in m.items() if '&' in s})
    rx = re.compile(r'(?<![A-Za-z0-9-])(' + '|'.join(re.escape(k) for k in sorted(m, key=len, reverse=True)) + r')(?![A-Za-z0-9-])')
    return rx.sub(lambda x: m[x.group(1)], src)

for page in PAGES:
    p = f'{root}/{page}'
    s = open(p, encoding='utf-8').read()
    s = SWITCH.sub(switcher('en', page), s, count=1)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

for code, _ in LANGS[1:]:
    if not os.path.exists(f'{here}/{code}.txt'): continue
    tr = load(code)
    os.makedirs(f'{root}/{code}', exist_ok=True)
    for page in PAGES:
        s = open(f'{root}/{page}', encoding='utf-8').read()
        s = SWITCH.sub('', s, count=1)
        s = translate(s, tr)
        s = re.sub(r'(<header>.*?</nav>\s*)', lambda m: m.group(1) + switcher(code, page) + '\n', s, count=1, flags=re.S)
        s = re.sub(r'(["\'`(])(img|css)/', r'\1../\2/', s)
        s = s.replace('<html lang="en">', f'<html lang="{code}">')
        open(f'{root}/{code}/{page}', 'w', encoding='utf-8', newline='\n').write(s)
    print(code, 'ok')
