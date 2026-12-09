"""Write technology.html, products.html, about.html and sync header/footer on every page.
Run from the site folder: python -I gen.py
"""
import re
from html import escape as e

NAV = [('about.html', 'About'), ('index.html#brand', 'Brand'), ('technology.html', 'Technology'),
       ('products.html', 'Products'), ('certifications.html', 'Certifications'), ('inquiry.html', 'Contact')]
INQ = 'inquiry.html'


def header(cur):
    cur_attr = ' aria-current="page"'
    links = ''.join('<a href="%s"%s>%s</a>' % (h, cur_attr if h == cur else '', n) for h, n in NAV)
    return ('<header>\n <a class="logo" href="index.html" aria-label="LALUCELL home"><img src="img/logo.png" alt="LALUCELL" width="140" height="22"></a>\n'
            f' <nav aria-label="Main navigation">\n  {links}\n </nav>\n'
            ' <span class="lang">KO · <b>EN</b> · 中文</span>\n</header>')


FOOTER = f'''<footer>
 <div class="wrap">
  <div class="fcols">
   <div><span class="logo"><img src="img/logo.png" alt="LALUCELL" width="140" height="22"></span><p class="small">Balanced-aging skincare by Biocos Inc.<br>C-756, 135, Misagangbyeonhangang-ro, Hanam-si, Gyeonggi-do, Republic of Korea</p></div>
   <div class="fl"><h4>Explore</h4><a href="about.html">About</a><a href="technology.html">Technology</a><a href="products.html">Products</a><a href="certifications.html">Certifications</a></div>
   <div class="fl"><h4>Contact</h4><a href="{INQ}">Buyer inquiry</a><a href="mailto:lalucell@biocosinc.com">lalucell@biocosinc.com</a><a href="tel:+823180280480">+82-31-8028-0480</a></div>
  </div>
  <div class="copy">© 2026 Biocos Inc. All rights reserved.</div>
 </div>
</footer>'''


def finale(second=('index.html#ritual', 'View products')):
    return f''' <section class="finale" id="partner">
  <div class="wrap">
   <div class="lbl">Become our partner</div>
   <h2>Balance at every stage. Beauty without pause.</h2>
   <p>We welcome import, distribution and OEM/ODM inquiries. Pricing and MOQ are available on request for all 14 formulations across 5 lines.</p>
   <a class="btn" href="{INQ}">Send a buyer inquiry</a>
   <a class="btn ghost" href="{second[0]}">{second[1]}</a>
  </div>
 </section>'''


def page(fname, title, search, cur, style, body, script=''):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{e(search)}">
<link rel="stylesheet" href="css/site.css">
<style>
{style.strip()}
</style>
</head>
<body>

{header(cur)}

<main>
{body.rstrip()}
</main>

{FOOTER}
{script}
</body>
</html>
'''
    open(fname, 'w', encoding='utf-8', newline='\n').write(html)


def stats(pairs):
    return '<div class="stats">' + ''.join(f'<div class="stat"><b>{e(v)}</b><span>{e(l)}</span></div>' for v, l in pairs) + '</div>'


# ---------------- technology ----------------
TECH = [
    dict(id='trx-advance', img='trx-advance', name='TRX Advance™', no='10-2737614',
         lead='The core balanced-aging complex, used at 68% in the flagship Intensive Facial Cream. In an 11-item clinical panel it reduced apparent skin age and improved firmness.',
         stats=[('−7 yrs', 'Skin age'), ('−40.3%', 'Wrinkles'), ('+17.0%', 'Elasticity'), ('+77.9%', 'Hydration density')],
         sub='A patented ingredient that cares for skin balance disrupted by hormonal change',
         body=['Hormonal shifts from stress, aging, pregnancy or menopause can upset the skin’s natural balance, leading to pigmentation, lost elasticity and a weaker barrier. TRX Advance™ combines white dandelion flower, barley seed and grape-leaf extracts to brighten skin tone, improve the look of wrinkles and strengthen the barrier.',
               'The formulation is exclusive to LALUCELL and protected under Korean patent law.'],
         alt='TRX Advance diagram: collagen synthesis, melanin suppression and barrier balance',
         used=[('cream', 'Intensive Facial Cream')]),
    dict(id='elasome', img='elasome', name='ELASOME®', no='10-1796822',
         lead='Elastic-vesicle delivery that carries active ingredients deeper into the skin barrier, improving the absorption and efficacy of high-molecular actives.',
         stats=[('4×', 'Absorption and retention vs. standard liposomes')],
         sub='A liposome delivery technology that reaches four times deeper than conventional liposomes',
         body=['Conventional liposomes often struggle to pass a compromised or weakened barrier, which limits how deeply actives are absorbed. ELASOME® encapsulates actives in a highly elastic liposome and converts them into a nano-anion state, raising absorption and retention to at least four times that of standard liposome technology.',
               'This patented delivery system is exclusive to LALUCELL and supports both absorption and barrier protection.'],
         alt='ELASOME diagram: liposome encapsulation, elasticity and negative charge design',
         used=[]),
    dict(id='e-beam', img='e-beam', name='E.Beam', no='10-2466953',
         lead='Electron-beam hydrogel used in adhesive-free stretch-mark patches, cooling chest patches and the 1-hour gel mask, made with no chemical cross-linkers.',
         stats=[('−53%', 'Itching'), ('+33%', 'Hydration'), ('+9.4%', 'Elasticity'), ('+14%', 'Density')],
         sub='A hydrogel manufacturing method that controls cross-linking with electron-beam irradiation',
         body=['E.Beam uses electron-beam irradiation, the same precise process used to sterilize medical devices. It creates a pure, woven-like hydrogel that holds actives in a mesh-pocket essence and delivers deep hydration, with no adhesive, cross-linkers or preservatives.'],
         alt='E.Beam Mesh Pocket hydrogel structure before and after, under magnification',
         used=[('gel-mask', 'Cica 1-Hour Gel Mask'), ('body-patch', 'Mark Control Body Patch'), ('chest-patch', 'Mark Control Chest Patch')]),
    dict(id='tarax', img='tarax', name='TARAX III®', no='10-2534261',
         lead='A dandelion-derived active paired with shea butter that relieves stretch-mark discomfort and improves tone and density in body care.',
         stats=[('−63%', 'Itching'), ('+2.4%', 'Tone'), ('+32%', 'Hydration'), ('+13%', 'Density')],
         sub='A patented invention developed through a national R&D program',
         body=['TARAX III® is a proprietary composition for preventing and improving stretch marks (striae distensae). It combines molokhia extract with a dandelion and barley extract complex. Developed with government R&D support, it reflects LALUCELL’s scientific approach to skin changes during pregnancy and rapid body change.'],
         alt='TARAX III clinical images: reduction in stretch-mark area by ultrasound over three months',
         used=[('body-cream', 'Mark Control Body Cream')]),
]

tech_style = '''
.jump{display:flex;gap:10px;flex-wrap:wrap;margin-top:28px}
.jump a{color:#eef3ef;text-decoration:none;border:1px solid rgba(238,243,239,.4);border-radius:999px;padding:10px 18px;font-size:14px;min-height:44px;display:inline-flex;align-items:center}
.jump a:hover{background:#eef3ef;color:#0b4536}
.tk{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(28px,5vw,72px);align-items:start}
.sec.alt .tk .tv{order:2}
.tv{background:#fff;border-radius:24px;border:1px solid var(--line);overflow:hidden;position:sticky;top:100px}
.tv img{width:100%;height:auto}
.tno{font-size:13px;color:var(--green);letter-spacing:.02em}
.tk h2{margin-bottom:14px}
.tk .lead{font-size:18px;margin:0 0 22px;max-width:52ch}
.tk h3{font-size:20px;letter-spacing:-.02em;margin:30px 0 10px}
.tk p{color:var(--mute);max-width:60ch}
.used{margin-top:24px}
.used .tags a{text-decoration:none;font-size:14px;border:1px solid var(--green);color:var(--green);border-radius:999px;padding:8px 14px;min-height:40px;display:inline-flex;align-items:center}
.used .tags a:hover{background:var(--green);color:var(--bg)}
@media(max-width:900px){.tk{grid-template-columns:minmax(0,1fr)}.sec.alt .tk .tv{order:0}.tv{position:static;max-width:520px}}
'''
tech_body = f''' <section class="phead">
  <div class="wrap">
   <div class="lbl">Technology &amp; patents</div>
   <h1>Four core technologies.</h1>
   <p>The proprietary formulation science behind LALUCELL’s balanced-aging results: the four core technologies among LALUCELL’s 7 registered patents, each backed by Korean patent registration and clinical data.</p>
   <div class="jump">{''.join(f'<a href="#{t["id"]}">{t["name"]}</a>' for t in TECH)}</div>
  </div>
 </section>
'''
for i, t in enumerate(TECH):
    used = ''
    if t['used']:
        used = '<div class="used"><div class="lbl" style="margin-bottom:10px">Used in</div><div class="tags">' + ''.join(
            f'<a href="products.html#{pid}">{e(n)} ↗</a>' for pid, n in t['used']) + '</div></div>'
    tech_body += f''' <section class="sec{' alt' if i % 2 else ''}" id="{t['id']}">
  <div class="wrap tk">
   <div class="tv"><img src="img/tech/{t['img']}.webp" alt="{e(t['alt'])}" width="600" height="566" loading="lazy"></div>
   <div>
    <div class="tno">Patent no. {t['no']}</div>
    <h2>{t['name']}</h2>
    <p class="lead">{e(t['lead'])}</p>
    {stats(t['stats'])}
    <div class="small">Clinical figures as reported by LALUCELL.</div>
    <h3>{e(t['sub'])}</h3>
    {''.join(f'<p>{e(x)}</p>' for x in t['body'])}
    {used}
   </div>
  </div>
 </section>
'''
tech_body += finale(('products.html', 'View products'))
page('technology.html', 'Technology · LALUCELL',
     'The technology page of the LALUCELL English brand site. It explains four patented skincare technologies, TRX Advance, ELASOME, E.Beam and TARAX III, each with its patent number, diagram, clinical figures, a detailed explanation and links to the products that use it. Sage and forest-green tones matching the homepage.',
     'technology.html', tech_style, tech_body)

# ---------------- products ----------------
LINES = [
    ('plant-extract-care', 'Plant Extract Care', 'Foundational barrier-care formulas built on plant-derived actives and fermentation ingredients.'),
    ('tailor-made-care', 'Tailor-made Care', 'Targeted serums for pigmentation, redness, volume, firmness and pores.'),
    ('biome-vegan-care', 'Biome Vegan Care', 'Clean-beauty essentials: vegan formulas with no animal-derived ingredients and no animal testing.'),
    ('mystic-light-care', 'Mystic Light Care', 'Advanced hydrogel formats: mask, body and chest patches for stretch-mark and firmness care.'),
    ('vysl-beauty-device', 'VYSL Beauty Device', 'Tool-based skincare, engineered with cosmetology expertise.'),
]
P = [
    # line, id, img, name, size, quote, desc, tags, ingredients, data-title, stats, how, who
    (0, 'toner', 'first-essence-toner', 'First Essence Toner', '150 mL', 'The first-step barrier-coating essence toner for damaged skin',
     'Used as the very first step after cleansing, this toner coats and protects a damaged skin barrier and helps the next steps absorb. It contains a high concentration of Galactomyces ferment filtrate and 5% niacinamide, the regulatory maximum.',
     ['Coats and protects the barrier', 'Soothes redness', 'Reduces water loss', 'Improves tone'],
     [('Galactomyces 350,000 ppm', 'texture refinement, hydration'), ('Niacinamide 5%', 'brightening, tone (regulatory maximum)'), ('Witch hazel', 'soothing'), ('Hyaluronic acid', 'hydration')],
     'Clinical data, 2 weeks', [('−37.0%', 'Redness'), ('−51.2%', 'Water loss (TEWL)'), ('+15.7%', 'Thickness'), ('+39.9%', 'Density')],
     'Step 1, after cleansing', 'Damaged barrier, sensitive or dry skin'),
    (0, 'cream', 'intensive-facial-cream', 'Intensive Facial Cream', '60 mL', 'A balanced-aging cream formulated with 68% TRX Advance™',
     'A finishing cream with 68% TRX Advance™, LALUCELL’s patented complex. It is built around three effects, collagen synthesis, melanin suppression and barrier reinforcement, to address aging signs from hormonal change such as pregnancy and menopause.',
     ['Wrinkle improvement', 'Elasticity', 'Moisture density', 'Pigmentation'],
     [('TRX Advance™', 'dandelion, barley and grape-leaf complex'), ('Panthenol', 'soothing'), ('Adenosine', 'anti-wrinkle functional ingredient'), ('Tocopherol', 'antioxidant')],
     'Clinical data, 4 weeks (11 items)', [('−7 yrs', 'Skin age'), ('−40.3%', 'Wrinkles'), ('+17.0%', 'Elasticity'), ('+77.9%', 'Hydration'), ('−12.6%', 'Pigmentation')],
     'Final step, morning and night', '30s to 50s, hormonal transitions'),
    (1, 'vitamin12', 'vitamin12-serum', 'Vitamin12 Brightening Serum', '50 mL', 'A vitamin serum that brightens skin like a photo filter',
     '12 vitamins at a high 100,000 ppm, boosted with 98%-purity glutathione, to work intensively on dullness and pigmentation.',
     ['Melasma and pigmentation', 'Tone improvement', 'Immediate hydration'],
     [('12 vitamins 100,000 ppm', 'antioxidant, tone'), ('Niacinamide 50,000 ppm', 'brightening'), ('Glutathione, 98% purity', 'antioxidant, tone')],
     'Clinical data, 2 weeks', [('−23.3%', 'Melasma'), ('+2.1%', 'Tone'), ('+405%', 'Hydration')],
     'After toner, morning and night', 'Dullness, pigmentation, uneven tone'),
    (1, 'cica', 'cica-serum', 'Cica Rebuilding Serum', '50 mL', 'An SOS serum for redness, troubled skin and blemish marks',
     'A soothing serum with six kinds of cica (Centella asiatica) at a high 187,000 ppm, for redness and marks on troubled, sensitive skin.',
     ['Soothes redness', 'Troubled-skin care', 'Fades blemish marks'],
     [('Cica ×6, 187,000 ppm', 'soothing'), ('Plant mucin', 'moisture-barrier film'), ('Niacinamide', 'tone improvement')],
     'Clinical data, 2 weeks', [('−13.2%', 'Redness, average'), ('−32.6%', 'Redness, best result')],
     'After toner, on spots or the whole face', 'Troubled, red, sensitive skin'),
    (1, 'hyaluronic', 'hyaluronic-serum', 'Hyaluronic Acid Boosting Serum', '50 mL', 'A plumping serum that fills skin with dewy radiance from within',
     'Layers eight types of hyaluronic acid, from ultra-low to ultra-high molecular weight, for immediate volume and radiance.',
     ['Immediate volume', 'Radiance', 'Moisture density'],
     [('Hyaluronic acid ×8', 'ultra-low to ultra-high molecular weight, multi-layer hydration'), ('Beta-glucan', 'moisture-barrier film')],
     'Clinical data, 2 weeks', [('+108%', 'Moisture density'), ('+48.2%', 'Instant volume'), ('+39.5%', 'Radiance')],
     'After toner; layer once dry', 'Dryness, low elasticity, volume loss'),
    (1, 'egf', 'egf-serum', 'EGF Revitalizing Serum', '50 mL', 'An anti-aging serum that also delivers lifting',
     'Combines EGF, peptides and grape-derived exosomes to work on anti-aging and lifting at once.',
     ['Wrinkle improvement', 'Lifting', 'Elasticity'],
     [('EGF and peptides', 'regeneration, elasticity'), ('Grape-derived exosomes', 'anti-aging')],
     'Clinical data, 4 weeks (11 items)', [('−8 yrs', 'Skin age'), ('−36.3%', 'Wrinkles'), ('+15.2%', 'Elasticity'), ('+3.1%', 'Lifting'), ('+66.7%', 'Hydration')],
     'After toner, morning and night', 'Late 30s and up, anti-aging and lifting'),
    (1, 'collagen', 'collagen-serum', 'Collagen Firming Serum', '50 mL', 'A collagen serum that also refines pores',
     'Combines a 500-dalton low-molecular collagen complex with PDRN sodium DNA to care for pores, elasticity and radiance together.',
     ['Pore reduction', 'Elasticity', 'Radiance'],
     [('Collagen complex, 500 Da, 50,000 ppm', 'elasticity'), ('PDRN sodium DNA', 'regeneration')],
     'Clinical data, 4 weeks', [('−30.7%', 'Pore count'), ('−43.4%', 'Pore area'), ('−44.8%', 'Pore volume'), ('+42.1%', 'Radiance')],
     'After toner; dab onto pores', 'Enlarged pores, low elasticity'),
    (2, 'sunscreen', 'active-sunscreen', 'Active Sunscreen', '50 mL', 'Gentle sun care for sensitive, delicate skin',
     'A low-irritation mineral sunscreen for the whole family, from children to pregnant women. Non-nano zinc oxide protects from UV without a white cast.',
     ['SPF50+ PA++++', 'No white cast', 'Mineral, non-nano'],
     [('Galactomyces filtrate', 'hydration'), ('Tarax II® (patented)', 'skin protection'), ('Zinc oxide', 'mineral UV filter')],
     'Test results', [('0.00', 'Irritation score'), ('Tested', 'Non-nano'), ('None', 'Hazardous substances')],
     'Last step, 30 minutes before sun; reapply every 2–3 hours', 'The whole family, including pregnancy and sensitive skin'),
    (2, 'cleansing-bar', 'cleansing-bar', 'Pure Cleansing Bar', '100 g', 'The optimal cleanser for tired, irritated skin',
     'A rich-lather cleansing bar based on Galactomyces ferment filtrate, made without animal-derived ingredients or animal testing.',
     ['Low irritation', 'Rich lather', 'No tightness after washing'],
     [('Galactomyces filtrate', 'hydration'), ('Centella, green tea, Houttuynia cordata', 'soothing')],
     'Certification', [('Vegan', 'No animal-derived ingredients'), ('Cruelty-free', 'No animal testing')],
     'Lather, massage, rinse with lukewarm water', 'Clean-beauty shoppers, sensitive skin'),
    (3, 'gel-mask', 'gel-mask', 'Cica Refreshing 1-Hour Quick Gel Mask', '5 × 30 g', 'Active ingredients fully absorbed in just one hour',
     'A Mesh Pocket® cica hydrogel mask that holds on by the hydrogel alone, with no harmful cross-linking agents. Made with E.Beam technology for strong hydration and soothing in a short time.',
     ['One-hour absorption', 'Zero harmful ingredients', 'Monde Selection winner'],
     [('Cica hydrogel', 'soothing, hydration'), ('E.Beam process', 'adhesive-free, cross-linker-free, preservative-free')],
     'Clinical data and award', [('+24.2%', 'Moisture'), ('+11.2%', 'Elasticity'), ('+15.4%', 'Density')],
     'After cleansing, leave on for 1 hour, then pat in the essence', 'Fast, strong hydration and soothing'),
    (3, 'body-cream', 'body-cream', 'Mark Control Body Cream', '200 mL', 'A smooth, glossy silhouette: firming cream for pregnancy and postpartum',
     'A body cream based on the patented stretch-mark ingredient TARAX III® and shea butter, made to be non-sticky while easing the look of stretch marks.',
     ['Itch relief', 'Zero stickiness', 'Patented TARAX III®'],
     [('TARAX III® (patent 10-2534261)', 'stretch-mark prevention and improvement'), ('Shea butter', 'hydration, softness')],
     'Clinical data', [('−63%', 'Itching'), ('+2.4%', 'Tone'), ('+32%', 'Moisture'), ('+13%', 'Density')],
     'After a shower, massage in twice a day', 'Pregnancy, postpartum, weight change'),
    (3, 'body-patch', 'body-patch', 'Mark Control Body Patch', '5 per box', 'Just apply: an adhesive-free stretch-mark patch',
     'An adhesive-free hydrogel patch made with E.Beam technology, for targeted care on areas prone to stretch marks.',
     ['Adhesive-free', 'Targeted spot care'],
     [('E.Beam hydrogel', 'adhesive-free, cross-linker-free, preservative-free')],
     'Clinical data', [('−53%', 'Itching'), ('+2.6%', 'Tone'), ('+33%', 'Moisture'), ('+9.4%', 'Elasticity'), ('+14%', 'Density')],
     'Apply, then remove after the recommended time', 'Targeted spot care'),
    (3, 'chest-patch', 'chest-patch', 'Mark Control Chest Patch', '10 per box', 'A cooling patch for breast-firmness care while breastfeeding',
     'A cooling E.Beam hydrogel patch made for breast-firmness care during breastfeeding.',
     ['Cooling feel', 'Breastfeeding-safe'],
     [('E.Beam cooling hydrogel', '')],
     'Clinical data', [('−53%', 'Itching'), ('+33%', 'Moisture'), ('+9.4%', 'Elasticity'), ('+14%', 'Density')],
     'Apply to the breast area, then remove after the recommended time', 'Breastfeeding women'),
    (4, 'gua-sha', 'gua-sha', 'VYSL All-in-One Gua Sha', '1 piece, 100 g', 'Designed by an aesthetics PhD, with no side effects',
     'An all-in-one gua sha with eight targeted zones for full-body care, head to toe. Made of 100% natural tempered white clay (ceramic), fired at 1,250°C, for long-lasting use.',
     ['8-zone full-body care', 'Use warm or cold', 'Lightweight 100 g'],
     [('100% natural tempered white clay', 'fired at 1,250°C'), ('Pressure-distributing shape', 'low irritation'), ('Four grip methods', '')],
     'Design', [('8', 'Pressure-point zones'), ('4', 'Grip methods')],
     'Warm for 30 seconds in a microwave or chill for 30 minutes in a freezer before use', 'Self-massage, lymphatic care, gifting'),
]

prod_style = '''
.lnav{position:sticky;top:84px;z-index:5;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.lnav .wrap{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-block:12px}
.lnav a{flex:none;text-decoration:none;font-size:14px;border:1px solid var(--line);border-radius:999px;padding:9px 16px;background:var(--card);min-height:44px;display:inline-flex;align-items:center}
.lnav a:hover{border-color:var(--green);color:var(--green)}
html{scroll-padding-top:160px}
.lhead{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:28px}
.lhead p{margin:0;color:var(--mute);max-width:56ch}
.plist{display:grid;gap:24px}
.pd{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);background:var(--card);border:1px solid var(--line);border-radius:28px;overflow:hidden}
.pd .vis{margin:20px;min-height:0;aspect-ratio:4/5;align-self:start}
.pd .info{gap:14px}
.pd h3{font-size:clamp(26px,2.8vw,34px);letter-spacing:-.035em}
.pd .q{font-size:17px;color:var(--ink);margin:0}
.size{font-size:13px;color:var(--mute);white-space:nowrap}
.ing{margin:0;padding:0;list-style:none;display:grid;gap:6px}
.ing li{font-size:15px;padding-bottom:6px;border-bottom:1px solid var(--line)}
.ing li b{font-weight:600}
.ing li span{color:var(--mute)}
.meta{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;font-size:14px}
.meta b{display:block;font-size:12px;color:var(--mute);font-weight:400}
.h4{font-size:12px;color:var(--mute);margin-top:6px}
@media(max-width:900px){.pd{grid-template-columns:minmax(0,1fr)}.pd .vis{aspect-ratio:1}}
@media(max-width:600px){.lnav{top:96px}html{scroll-padding-top:170px}.meta{grid-template-columns:minmax(0,1fr)}}
'''
LPAGE = {lid: f'products-{lid}.html' for lid, _, _ in LINES}
PID_PAGE = {p[1]: LPAGE[LINES[p[0]][0]] for p in P}
prod_style += '''
.lgrid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}
.lcard{display:flex;flex-direction:column;gap:10px;text-decoration:none;color:inherit}
.lcard .ph{border-radius:18px;overflow:hidden;background:var(--card);aspect-ratio:4/5}
.lcard img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.lcard:hover img{transform:scale(1.04)}
.lcard .no{font-size:12px;color:var(--mute)}
.lcard h3{font-size:19px;letter-spacing:-.02em;margin:0}
.lcard p{font-size:14px;color:var(--mute);margin:0}
.lcard .go{font-size:14px;color:var(--green);margin-top:auto}
.lhero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:40px;align-items:center}
.lhero .ph{border-radius:22px;overflow:hidden;aspect-ratio:4/5;max-height:520px}
.lhero img{width:100%;height:100%;object-fit:cover}
.lnav a[aria-current=page]{background:var(--green);color:#fff;border-color:var(--green)}
@media(prefers-reduced-motion:reduce){.lcard img{transition:none}}
@media(max-width:1000px){.lgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:700px){.lgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.lhero{grid-template-columns:minmax(0,1fr)}.lhero .ph{max-height:none;aspect-ratio:1}}
'''
SEARCH_LINE = 'A product line page of the LALUCELL English brand site. It shows the line photo and description, then every product in the line with its photo, key ingredients, clinical data, how to use and who it is for, with a row of links to switch between the five lines.'


def plural(n):
    return f"{n} product{'s' if n > 1 else ''}"


# overview: 5 line photo cards
ov = ''' <section class="phead">
  <div class="wrap">
   <div class="lbl">Products</div>
   <h1>14 formulations across 5 lines.</h1>
   <p>Full clinical data and formulation detail for every product. Pricing and MOQ are available on request.</p>
  </div>
 </section>
 <section class="sec">
  <div class="wrap">
   <div class="lgrid">
'''
for li, (lid, lname, ldesc) in enumerate(LINES):
    n = sum(1 for p in P if p[0] == li)
    ov += f'''    <a class="lcard" href="{LPAGE[lid]}">
     <div class="ph"><img src="img/lines/{lid}.webp" alt="LALUCELL {e(lname)} products" loading="lazy"></div>
     <span class="no">Line {li + 1} of 5 · {plural(n)}</span>
     <h3>{e(lname)}</h3>
     <p>{e(ldesc)}</p>
     <span class="go">View products <span aria-hidden="true">↗</span></span>
    </a>
'''
ov += '''   </div>
  </div>
 </section>
'''
ov += finale(('technology.html', 'Our technology'))
# old links such as products.html#vitamin12 keep working
redirect = '<script>{const m=' + str(PID_PAGE).replace("'", '"') + ';const h=location.hash.slice(1);if(m[h])location.replace(m[h]+"#"+h)}</script>'
page('products.html', 'Products · LALUCELL',
     "The products overview page of the LALUCELL English brand site. Five product-line cards, Plant Extract Care, Tailor-made Care, Biome Vegan Care, Mystic Light Care and VYSL Beauty Device, each with a photo and short description; selecting a line opens its own page listing that line's products in detail.",
     'products.html', prod_style, ov, redirect)

# one page per line
for li, (lid, lname, ldesc) in enumerate(LINES):
    items = [p for p in P if p[0] == li]
    cards = ''
    for (_, pid, img, name, size, quote, desc, tags, ing, dtitle, st, how, who) in items:
        ing_html = ''.join(f'<li><b>{e(a)}</b>{" — <span>" + e(b) + "</span>" if b else ""}</li>' for a, b in ing)
        cards += f'''   <article class="pd" id="{pid}">
    <div class="vis"><img src="img/products/{img}.webp" alt="LALUCELL {e(name)}" loading="lazy"></div>
    <div class="info">
     <div class="top"><span>{e(lname)}</span><span class="size">{e(size)}</span></div>
     <h3>{e(name)}</h3>
     <p class="q">“{e(quote)}”</p>
     <p>{e(desc)}</p>
     <div class="tags">{''.join(f'<span>{e(x)}</span>' for x in tags)}</div>
     <div class="h4">Key ingredients</div>
     <ul class="ing">{ing_html}</ul>
     <div class="h4">{e(dtitle)}</div>
     {stats(st)}
     <div class="meta"><div><b>How to use</b>{e(how)}</div><div><b>Made for</b>{e(who)}</div></div>
     <a class="arrow" href="{INQ}" style="align-self:flex-start">Contact for pricing &amp; MOQ <span aria-hidden="true">↗</span></a>
    </div>
   </article>
'''
    cur = ' aria-current="page"'
    lnav = ''.join(f'<a href="{LPAGE[l]}"{cur if l == lid else ""}>{n}</a>' for l, n, _ in LINES)
    body = f''' <section class="phead">
  <div class="wrap lhero">
   <div class="ph"><img src="img/lines/{lid}.webp" alt="LALUCELL {e(lname)} products" width="591" height="734"></div>
   <div>
    <div class="lbl"><a href="products.html" style="color:inherit">Products</a> / Line {li + 1} of 5 · {plural(len(items))}</div>
    <h1>{e(lname)}</h1>
    <p>{e(ldesc)}</p>
   </div>
  </div>
 </section>
 <nav class="lnav" aria-label="Product lines"><div class="wrap">{lnav}</div></nav>
 <section class="sec">
  <div class="wrap">
   <div class="plist">
{cards}   </div>
   <p class="small" style="margin-top:32px">Clinical and test figures are as reported by LALUCELL. Consumer pricing is not shown on this site.</p>
  </div>
 </section>
'''
    body += finale(('products.html', 'View all products'))
    page(LPAGE[lid], f'{lname} · LALUCELL', SEARCH_LINE, 'products.html', prod_style, body)

# point product links on other pages straight at the line pages
for fname in ('technology.html',):
    t = open(fname, encoding='utf-8').read()
    t = re.sub(r'products\.html#([\w-]+)', lambda m: f'{PID_PAGE.get(m.group(1), "products.html")}#{m.group(1)}', t)
    open(fname, 'w', encoding='utf-8', newline='\n').write(t)

# ---------------- about ----------------
HIST = [
    ('2019', ['Founded BIOCOS INC. in Seoul, Korea']),
    ('2020–2021', ['Launched LALUCELL (2021)', 'Registered trademarks in Korea, the U.S. and China', 'Certified as a Venture Business by the Korean government', 'Began exports to China, the U.S. and Singapore', 'Registered with the U.S. FDA (VCRP)']),
    ('2022', ['Entered Lotte Department Store and The Shilla Duty Free', 'Certified EVE VEGAN (France)', 'Expanded exports to Malaysia', 'Launched on Amazon U.S.']),
    ('2023', ['Monde Selection Grand Gold Award and Prize of the Jury (Belgium)', 'Registered a patent for luteolin-based skin brightening (KR 10-1931154)', 'Co-development partnership with Marriott Hotels']),
    ('2024', ['Monde Selection Grand Gold, second consecutive year', 'Expanded exports to Russia, Albania and Kazakhstan', 'Launched on Shopee Malaysia']),
    ('2025', ['Monde Selection Grand Gold, third consecutive year', 'Completed U.S. MoCRA registration', 'Completed EU CPNP and UK SCPN registration']),
    ('2026', ['Relaunched the LALUCELL product line', 'Entered Hyundai Department Store and drugstore channels nationwide']),
]
about_style = '''
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-top:1px solid var(--line)}
.facts div{padding:20px 16px 14px 0;border-bottom:1px solid var(--line)}
.facts b{display:block;font-size:12px;color:var(--mute);font-weight:400;margin-bottom:4px}
.facts span{font-size:clamp(20px,2vw,26px);font-weight:600;letter-spacing:-.02em}
.ceo{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:end}
.ceo .ph{background:linear-gradient(180deg,#e6e8df,#cfd6c8);border-radius:24px;overflow:hidden;display:flex;justify-content:center;padding-top:24px}
.ceo .ph img{width:78%;height:auto}
.ceo blockquote{margin:0}
.ceo blockquote p{font-size:clamp(17px,1.5vw,19px);margin:0 0 18px;max-width:62ch}
.ceo cite{font-style:normal;color:var(--mute);font-size:14px}
.tl{list-style:none;margin:0;padding:0;border-left:2px solid var(--line)}
.tl li{display:grid;grid-template-columns:minmax(0,130px) minmax(0,1fr);gap:20px;padding:0 0 30px 26px;position:relative}
.tl li::before{content:"";position:absolute;left:-7px;top:6px;width:12px;height:12px;border-radius:50%;background:var(--green)}
.tl .y{font-size:22px;font-weight:600;letter-spacing:-.02em;color:var(--green);white-space:nowrap}
.tl ul{margin:0;padding-left:18px;color:var(--ink)}
.tl ul li{display:list-item;padding:0 0 6px;border:0}
.tl ul li::before{display:none}
.infra{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.infra div{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:26px}
.infra h3{font-size:20px;letter-spacing:-.02em;margin-bottom:8px}
.infra p{margin:0;color:var(--mute);font-size:15px}
.contact{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.contact b{display:block;font-size:12px;color:var(--mute);font-weight:400;margin-bottom:6px}
.contact a{color:var(--green)}
@media(max-width:900px){.ceo{grid-template-columns:minmax(0,1fr)}.ceo .ph{max-width:320px}.infra,.contact{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.tl li{grid-template-columns:minmax(0,1fr);gap:6px}}
'''
about_body = f''' <section class="phead">
  <div class="wrap">
   <div class="lbl">About us</div>
   <h1>BIOCOS Inc.</h1>
   <p>The company behind LALUCELL: balanced-aging skincare backed by patented technology, CGMP-certified manufacturing and 17 export markets.</p>
  </div>
 </section>

 <section class="sec">
  <div class="wrap split">
   <div>
    <div class="lbl">Company overview</div>
    <h2>Science and clinical data behind every product.</h2>
    <p class="intro">With more than 20 years of experience in cosmetics development and marketing, LALUCELL builds every product on scientific evidence and clinical data.</p>
    <div class="facts">
     <div><b>Founded</b><span>2019</span></div>
     <div><b>Headquarters</b><span>Republic of Korea</span></div>
     <div><b>Business area</b><span>Skincare R&amp;D, manufacturing and export</span></div>
     <div><b>Export markets</b><span>17 countries</span></div>
    </div>
   </div>
   <div class="frame"><img src="img/about/office.webp" alt="BIOCOS office entrance with a green LALUCELL wall and plants" width="640" height="427"></div>
  </div>
 </section>

 <section class="sec alt">
  <div class="wrap ceo">
   <div class="ph"><img src="img/about/ceo.webp" alt="The CEO of BIOCOS Inc." width="329" height="494" loading="lazy"></div>
   <div>
    <div class="lbl">A message from our CEO</div>
    <h2>Beauty should never be put on hold.</h2>
    <blockquote>
     <p>Hello, I’m the CEO of BIOCOS INC.</p>
     <p>After more than 20 years on the front lines of cosmetics development and marketing, I founded LALUCELL in 2019 on a simple conviction: women should never have to give up their beauty through pregnancy, postpartum recovery or menopause. That belief has driven our research to reinterpret nature through science, work that has led to 4 core technologies, 7 registered patents and three consecutive years of Monde Selection Grand Gold.</p>
     <p>Growing with partners around the world, beyond the Korean market, is central to who we are. With CGMP-certified manufacturing and regulatory readiness already in place, including U.S. FDA and MoCRA, EU CPNP and UK SCPN, we continue to expand an export network that now spans 17 countries. We are always looking for the next global partner to grow with LALUCELL.</p>
     <cite>CEO, BIOCOS INC.</cite>
    </blockquote>
   </div>
  </div>
 </section>

 <section class="sec">
  <div class="wrap">
   <div class="lbl">History</div>
   <h2>From a Seoul start-up to 17 export markets.</h2>
   <ol class="tl" style="margin-top:36px">
{''.join(f'    <li><div class="y">{y}</div><ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></li>' + chr(10) for y, items in HIST)}   </ol>
  </div>
 </section>

 <section class="sec alt">
  <div class="wrap">
   <div class="lbl">Manufacturing &amp; R&amp;D</div>
   <h2>Made and tested in-house.</h2>
   <p class="intro">CGMP-certified production and in-house research support LALUCELL’s patented formulation technology.</p>
   <div class="infra">
    <div><h3>CGMP-certified facility</h3><p>Production lines that comply with Good Manufacturing Practice.</p></div>
    <div><h3>In-house R&amp;D lab</h3><p>Formulation and clinical testing capability.</p></div>
    <div><h3>4 core technologies, 7 patents</h3><p><a href="technology.html" style="color:var(--green)">TRX Advance™ · ELASOME® · E.Beam · TARAX III®</a></p></div>
   </div>
  </div>
 </section>

 <section class="sec">
  <div class="wrap">
   <div class="lbl">Contact information</div>
   <h2>Get in touch.</h2>
   <div class="contact" style="margin-top:30px">
    <div><b>Head office</b>C-756, 135, Misagangbyeonhangang-ro,<br>Hanam-si, Gyeonggi-do, Republic of Korea</div>
    <div><b>Phone and email</b>Tel. +82-31-8028-0480<br><a href="mailto:lalucell@biocosinc.com">lalucell@biocosinc.com</a></div>
    <div><b>Website</b><a href="https://www.lalucell.com">www.lalucell.com</a></div>
   </div>
  </div>
 </section>
'''
about_body += finale(('products.html', 'View products'))
page('about.html', 'About · LALUCELL',
     'The About Us page of the LALUCELL English brand site, introducing Biocos Inc. It shows a company overview, a message from the CEO with a portrait, a timeline from 2019 to 2026, manufacturing and R&D facilities and contact details. Sage and forest-green tones matching the homepage.',
     'about.html', about_style, about_body)

exec(open(__file__.replace('gen.py', 'inquiry_block.py'), encoding='utf-8').read())

# ---------------- sync header + footer on existing pages ----------------
for fname, cur in (('index.html', None), ('certifications.html', 'certifications.html')):
    t = open(fname, encoding='utf-8').read()
    t = re.sub(r'<header>.*?</header>', lambda m: header(cur), t, count=1, flags=re.S)
    t = re.sub(r'<footer>.*?</footer>', lambda m: FOOTER, t, count=1, flags=re.S)
    open(fname, 'w', encoding='utf-8', newline='\n').write(t)
print('ok')
