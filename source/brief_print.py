# Two-page print layout for the Human and Faithful AI Brief. Writes brief-print-YYYY-MM.html,
# then brief_pdf.js turns it into files/Human-and-Faithful-AI-Brief-YYYY-MM.pdf.
import base64, sys
import brief as S

FONTS = '/tmp/fonts/node_modules/@fontsource/'
def font(fam, file, weight, style='normal'):
    b = base64.b64encode(open(FONTS + file, 'rb').read()).decode()
    return f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b}) format('woff2');font-weight:{weight};font-style:{style}}}"
FACES = '\n'.join([
    font('Instrument Serif', 'instrument-serif/files/instrument-serif-latin-400-normal.woff2', 400),
    font('Instrument Serif', 'instrument-serif/files/instrument-serif-latin-400-italic.woff2', 400, 'italic'),
    *[font('Hanken Grotesk', f'hanken-grotesk/files/hanken-grotesk-latin-{w}-normal.woff2', w) for w in (400, 500, 600, 700)],
])

LOGO = ('<svg width="22" height="22" viewBox="0 0 30 30" aria-hidden="true"><circle cx="11.5" cy="15" r="9" fill="none" stroke="#16243b" stroke-width="2.8"/>'
        '<circle cx="18.5" cy="15" r="9" fill="none" stroke="#e07a5f" stroke-width="2.8"/><path d="M15 6.71A9 9 0 0 1 15 23.29A9 9 0 0 1 15 6.71Z" fill="#e07a5f"/></svg>')

CSS = """
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box}
html,body{margin:0;background:#f7f5f0;color:#18263d;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:400 9.6pt/1.42 'Hanken Grotesk',sans-serif}
a{color:inherit;text-decoration:none}
.page{width:8.5in;height:11in;padding:.5in .55in .42in;position:relative;overflow:hidden;display:flex;flex-direction:column}
.page+.page{break-before:page}
.top{display:flex;align-items:center;justify-content:space-between;font:600 8pt/1 'Hanken Grotesk';color:#525e70;letter-spacing:.02em}
.brand{display:flex;align-items:center;gap:7px;font:400 13pt/1 'Instrument Serif';color:#18263d;letter-spacing:0}
.mast{margin:12px 0 0;padding-bottom:11px;border-bottom:1.5px solid #18263d}
.mast h1{font:400 44pt/.95 'Instrument Serif';margin:0;letter-spacing:-.01em}
.mast h1 i{color:#c0563b}
.mast p{margin:9px 0 0;font-size:10.5pt;color:#525e70;max-width:5.2in}
.kick{font:700 7.2pt/1 'Hanken Grotesk';letter-spacing:.12em;text-transform:uppercase;color:#c0563b}
.glance{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px 18px;align-items:start;padding:10px 0;border-bottom:1px solid #e2ddd2}
.glance .kick{grid-column:1/-1}
.glance a{display:flex;gap:8px;font:600 9.4pt/1.3 'Hanken Grotesk'}
.glance b{font:400 22pt/.8 'Instrument Serif';color:#c0563b}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:0 .32in;margin-top:4px;flex:1}
.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 .22in}.cols3 .item{border-bottom:0;padding-top:4px}.cols3 .item h2{font-size:14.5pt}
.item{padding:8px 0 7px;border-bottom:1px solid #e2ddd2;break-inside:avoid}
.item:last-child{border-bottom:0}
.item h2{font:400 16.5pt/1.08 'Instrument Serif';margin:5px 0 5px}
.item p{margin:0}
.try{margin:7px 0 5px;padding:6px 10px 7px;background:#e9eff6;border-radius:8px}
.try .kick{font-size:6.6pt;margin-right:5px}
.try p{display:inline;font-size:9.1pt}
.try a{display:block;margin-top:3px;font:600 8.3pt/1.2 'Hanken Grotesk';color:#2b5a8a}
.src{font-size:7.6pt;color:#6a7486}
.foot{display:flex;justify-content:space-between;align-items:center;margin-top:8px;padding-top:8px;border-top:1px solid #e2ddd2;font-size:7.6pt;color:#6a7486}
.foot b{color:#18263d;font-weight:600}
.new{background:#16243b;color:#eef2f8;border-radius:14px;padding:10px 16px 11px;margin-top:8px}.new .kick{color:#f2a48c}.new{display:grid;grid-template-columns:1.15fr 1fr;gap:20px}.ng .gt{display:block;font:400 15pt/1.08 'Instrument Serif';color:#fff;margin:6px 0 4px}.ng p{margin:0 0 6px;font-size:9pt;color:#b9c6da}.ng .gdl{font:600 8.4pt 'Hanken Grotesk';color:#f2a48c}.nn{border-left:1px solid #2e4263;padding-left:18px}.nn a{display:block;font:400 10.6pt/1.18 'Instrument Serif';color:#eef2f8;margin-top:4px}
.cols3{margin-top:12px}
.reads{background:#e9eff6;border-radius:14px;padding:13px 16px 14px;margin:10px 0 0}
.reads h3{font:400 19pt/1 'Instrument Serif';margin:0}
.reads .rp{margin:3px 0 9px;color:#525e70;font-size:8.6pt}
.rgrid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}
.rgrid h4{font:400 12.6pt/1.12 'Instrument Serif';margin:5px 0 3px}
.rgrid .by{font-size:7.8pt;color:#525e70;margin:0 0 4px}
.rgrid p{margin:0;font-size:8.8pt}
.trio{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;margin-top:12px}
.trio>div{border-radius:14px;padding:13px 14px;background:#fff;border:1px solid #e2ddd2}
.stat{background:#16243b!important;border-color:#16243b!important;color:#eef2f8}
.stat .kick{color:#f2a48c}
.stat b{display:block;font:400 36pt/1 'Instrument Serif';margin:7px 0 5px}
.stat p{margin:0;font-size:8.6pt;color:#b9c6da}
.stat .src{color:#b9c6da;margin-top:6px}
.trio h3{font:400 18pt/1 'Instrument Serif';margin:7px 0 5px}
.trio h3 i{font:italic 400 9pt 'Instrument Serif';color:#525e70}
.trio p{margin:0 0 5px;font-size:8.8pt}
.prac{border-left:4px solid #c0563b!important}
.prac .r{color:#525e70}
.prac .r span{font-weight:700;color:#c0563b}
"""

def item(it, src, u, lang, n=0):
    sec, h, body, tr, href, lab, _ = it
    return (f'<div class="item" id="n{n}"><span class="kick">{sec}</span><h2><a href="{src[0][1]}">{h}</a></h2><p>{body}</p>'
            f'<div class="try"><span class="kick">{u["tryit"]}</span><p>{tr}</p><a href="{S.SITE}{href}">{lab} →</a></div>'
            f'<p class="src">{S.srcs(src, lang)}</p></div>')

def build(iss, lang='en'):
    c, u, en = iss[lang], S.UI[lang], iss['en']
    items = [item(it, en['items'][i][6], u, lang, i) for i, it in enumerate(c['items'])]
    p1, p2 = items[:4], items[4:]
    glance = ''.join(f'<a href="#{t}"><b>{i+1}</b><span>{g}</span></a>' for i, (g, t) in enumerate(zip(c['glance'], ['n0','n2','n4'])))
    title = c['title']
    if lang == 'en': title = 'Human and Faithful <i>AI Brief</i>'
    else: title = 'Resumen de <i>IA</i> de Humanos y fieles'
    foot = lambda n: (f'<div class="foot"><span><a href="{S.SITE}{"ai-brief.html" if lang=="en" else "es-ai-brief.html"}"><b>humanandfaithful.ai/{"ai-brief.html" if lang=="en" else "es-ai-brief.html"}</b></a> · '
                      f'{"Get it each month by email on the site." if lang=="en" else "Recíbelo cada mes por correo desde el sitio."}</span><span>{c["month"]} · {n}/2</span></div>')
    reads = ''.join(f'<div><span class="kick">{en["reads"][i][2]}</span><h4><a href="{en["reads"][i][4]}">{en["reads"][i][0]}</a></h4>'
                    f'<p class="by">{en["reads"][i][1]} · {r[3]}</p><p>{r[5]}</p></div>' for i, r in enumerate(c['reads']))
    NEW = {'en': ('New on the site', [('A new “What would you do?” story about a fake photo of a teen', 'what-would-you-do.html'),
                                  ('A second youth group session, on prayer and phones', 'conversations.html'),
                                  ('The National Association of Evangelicals’ resolution on AI', 'traditions.html')]),
           'es': ('Nuevo en el sitio', [('Una nueva historia de “¿Qué harías tú?” sobre una foto falsa de una adolescente', 'es-what-would-you-do.html'),
                                  ('Una segunda sesión para jóvenes, sobre la oración y el teléfono', 'es-conversations.html'),
                                  ('La resolución sobre la IA de la Asociación Nacional de Evangélicos', 'es-traditions.html')])}[lang]
    import life
    gid, gwhy = c['guide']
    new = (f'<div class="new"><div class="ng"><span class="kick">{u["guide"]}</span><a class="gt" href="{S.SITE}{"" if lang=="en" else "es-"}conversations.html#{gid}">{life.gname(gid, lang)}</a>'
           f'<p>{gwhy}</p><a class="gdl" href="{S.SITE}{life.GPDF(gid, lang)}">{u["gdl"]} →</a></div>'
           f'<div class="nn"><span class="kick">{NEW[0]}</span>' + ''.join(f'<a href="{S.SITE}{h}">{t} →</a>' for t, h in NEW[1]) + '</div></div>')
    sv, sl, sn, _ = c['stat']; su = en['stat'][3]
    tw, tp, td, tn, _, tg = c['term']; tu = en['term'][4]
    ph, pd, pr, pu = c['practice']
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{c['title']}, {c['month']}</title><style>{FACES}{CSS}</style></head><body>
<section class="page">
 <div class="top"><a class="brand" href="{S.SITE}">{LOGO}Human and Faithful</a><span>{u['kicker']} · {c['month']}</span></div>
 <div class="mast"><h1>{title}</h1><p>{c['sub']}</p></div>
 <div class="glance"><span class="kick">{u['glance']}</span>{glance}</div>
 <div class="cols"><div>{p1[0]}{p1[1]}</div><div>{p1[2]}{p1[3]}</div></div>
 {new}
 {foot(1)}
</section>
<section class="page">
 <div class="top"><a class="brand" href="{S.SITE}">{LOGO}Human and Faithful</a><span>{c['title']} · {c['month']}</span></div>
 <div class="cols3">{''.join(p2)}</div>
 <div class="reads"><h3>{u['reads']}</h3><p class="rp">{u['readsp']}</p><div class="rgrid">{reads}</div></div>
 <div class="trio">
  <div class="stat"><span class="kick">{u['stat']}</span><a href="{su}"><b>{sv}</b></a><p>{sl}</p><p class="src"><a href="{su}">{sn}</a></p></div>
  <div><span class="kick">{u['term']}</span><h3><a href="{S.SITE}{tg}">{tw}</a> <i>{tp}</i></h3><p>{td}</p><p class="src"><a href="{tu}">{tn}</a> · <a href="{S.SITE}{tg}">{'Glossary' if lang=='en' else 'Glosario'} →</a></p></div>
  <div class="prac"><span class="kick">{u['practice']}</span><h3><a href="{S.SITE}{pu}">{ph}</a></h3><p>{pd}</p><p class="r"><span>{u['roots']}</span> {pr}</p><p class="src"><a href="{S.SITE}{pu}">{'All 13 practices' if lang=='en' else 'Las 13 prácticas'} →</a></p></div>
 </div>
 <div style="flex:1"></div>
 {foot(2)}
</section></body></html>"""

if __name__ == '__main__':
    iid = sys.argv[1] if len(sys.argv) > 1 else S.ISSUES[0]['id']
    iss = [x for x in S.ISSUES if x['id'] == iid][0]
    open(f'/home/claude/brief-print-{iid}.html', 'w').write(build(iss, 'en'))
    print('print ok')
