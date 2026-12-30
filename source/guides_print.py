# Two-page printable conversation guides (EN and ES), matching the site's look.
# Writes /home/claude/guide-print/<id>-<lang>.html; guides_pdf.js turns them into human-and-faithful/files/*.pdf
import os, life, guides_extra as GX, guides_new as GN
from brief_print import FACES, LOGO, CSS as BCSS
SITE = 'https://humanandfaithful.ai/'
OUT = '/home/claude/guide-print/'
os.makedirs(OUT, exist_ok=True)

FILES = life.GFILES
def pdf_name(gid, lang):
    return f'files/{"es-" if lang == "es" else ""}guide-{FILES[gid]}.pdf'

CSS = BCSS + """
.ghead{margin:18px 0 0;padding-bottom:14px;border-bottom:1.5px solid #18263d}
.ghead h1{font:400 40pt/1 'Instrument Serif';margin:6px 0 8px}
.ghead p{margin:0;font-size:12.5pt;max-width:6.2in}
.meta{display:grid;grid-template-columns:1.1fr 2fr;gap:18px;padding:14px 0;border-bottom:1px solid #e2ddd2}
.meta .when{font:400 17pt/1.2 'Instrument Serif'}
.meta ol{margin:6px 0 0;padding-left:16px}.meta li{margin:0 0 4px;font-size:11pt}
.qs{flex:1;padding-top:12px}
.qs h2{font:400 18pt/1 'Instrument Serif';margin:0 0 8px}
.qcols{columns:2;column-gap:.35in}
.qgroup{break-inside:avoid;margin:0 0 14px}
.qgroup h3{margin:0 0 5px}
.qgroup ol{margin:0;padding-left:20px}
.qgroup li{margin:0 0 9px;font-size:12.4pt;line-height:1.36}
.qs{padding-top:16px}.qgroup li::marker{font:400 14pt 'Instrument Serif';color:#c0563b}
.tip{background:#16243b;color:#eef2f8;border-radius:14px;padding:12px 16px;margin-top:8px}
.tip .kick{color:#f2a48c}.tip p{margin:4px 0 0;font:400 16pt/1.25 'Instrument Serif'}
.story{background:#fff;border:1px solid #e2ddd2;border-left:4px solid #c0563b;border-radius:14px;padding:14px 16px;margin-top:14px}
.story h2{font:400 22pt/1.05 'Instrument Serif';margin:5px 0 6px}
.story p{margin:0 0 8px;font-size:12pt}
.story ol{margin:0;padding-left:20px}.story li{margin:0 0 4px;font-size:11.5pt}
.wis{margin-top:14px}
.wis h2{font:400 22pt/1 'Instrument Serif';margin:0 0 3px}
.wis .wp{margin:0 0 9px;color:#525e70;font-size:9pt}
.wgrid{display:grid;grid-template-columns:1fr 1fr;gap:9px 18px}
.wgrid div{border-top:1px solid #e2ddd2;padding-top:7px}
.wgrid div:last-child{grid-column:1/-1;background:#e9eff6;border:0;border-radius:10px;padding:9px 12px}
.wgrid p{margin:4px 0 0;font-size:11pt}
.dual{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px}
.dual>div{border-radius:14px;padding:12px 14px;background:#fff;border:1px solid #e2ddd2}
.dual h3{font:400 19pt/1.05 'Instrument Serif';margin:5px 0 5px}
.dual p{margin:0 0 5px;font-size:10.6pt}
.dual a.go{font:600 8.6pt 'Hanken Grotesk';color:#2b5a8a}
.qs.dense .qgroup li{font-size:10.6pt;margin-bottom:4px}.qs.dense .qgroup{margin-bottom:9px}.page:has(.dense) .ghead h1{font-size:34pt}.page:has(.dense) .meta{padding:10px 0}.qs.mid .qgroup li{font-size:11.8pt;margin-bottom:8px}
.notes{flex:1;margin-top:14px;border-radius:14px;border:1px solid #e2ddd2;background:repeating-linear-gradient(#fff 0 27px,#e2ddd2 27px 28px);padding:10px 16px}.notes .kick{background:#fff;padding-right:6px}
.links a{display:block;font:400 14pt/1.3 'Instrument Serif';margin:4px 0 0}
"""

L = {'en': dict(kick='Conversation guide', before='Before you start', qh='Questions', tip='Try this', story='A story to talk about',
                storyp='From What would you do? on the site. There’s no single right answer.', wis='Wisdom to share',
                wisp='Many traditions, and people with no faith tradition, have something to bring to this conversation.',
                prac='A practice to try', roots='Where it comes from', more='Find more on the site', foot='Free to print and share.',
                pre='', stories='what-would-you-do.html', practices='practices.html'),
     'es': dict(kick='Guía para conversar', before='Antes de empezar', qh='Preguntas', tip='Prueba esto', story='Una historia para conversar',
                storyp='De ¿Qué harías tú? en el sitio. No hay una sola respuesta correcta.', wis='Sabiduría para compartir',
                wisp='Muchas tradiciones, y también quienes no siguen una tradición de fe, tienen algo que aportar a esta conversación.',
                prac='Una práctica para probar', roots='De dónde viene', more='Más en el sitio', foot='Puedes imprimirla y compartirla.',
                pre='es-', stories='es-what-would-you-do.html', practices='es-practices.html')}

def esc(t): return t

def build(gid, lang):
    u = L[lang]; g = [x for x in life.CONV[lang]['guides'] if x[0] == gid][0]
    _, title, intro, groups, tip = g
    if gid == 'g-leaders': title = 'A meeting guide for church leaders' if lang == 'en' else 'Una guía de reunión para líderes de iglesia'
    x = GX.X[gid][lang]; xx = GX.X[gid]
    dil = {d[0]: d for d in [v for v in life.DIL[lang].values() if isinstance(v, list)][0]}[xx['story']]
    pi = life.SL.index(xx['practice']); ph, pdo, proots = life.PRA[lang]['items'][pi]
    qg = ''.join(f'<div class="qgroup">' + (f'<h3 class="kick">{h}</h3>' if h else '') + '<ol>' + ''.join(f'<li>{q}</li>' for q in qs) + '</ol></div>' for h, qs in groups)
    qg += f'<div class="qgroup"><h3 class="kick">{x["moreh"]}</h3><ol>' + ''.join(f'<li>{q}</li>' for q in x['more']) + '</ol></div>'
    nq = sum(len(q) for _, q in groups) + len(x['more'])
    dens = 'dense' if nq > 12 or (lang == 'es' and nq > 10) else ('mid' if nq > 8 else '')
    how = ''.join(f'<li>{h}</li>' for h in x['how'])
    wis = ''.join(f'<div><span class="kick">{t}</span><p>{w}</p></div>' for t, w in x['wisdom'])
    def lk(h):
        if h.startswith('index.html'): return ('' if lang == 'en' else 'es.html') + h[len('index.html'):] if lang == 'es' else h
        return u['pre'] + h
    links = ''.join(f'<a href="{SITE}{lk(h)}">{(en if lang == "en" else es)} →</a>' for h, en, es in xx['links'])
    page = 'conversations.html'
    foot = lambda n: (f'<div class="foot"><span><a href="{SITE}{u["pre"]}{page}"><b>humanandfaithful.ai</b></a> · {u["foot"]}</span><span>{title} · {n}/2</span></div>')
    top = f'<div class="top"><a class="brand" href="{SITE}{"" if lang=="en" else "es.html"}">{LOGO}Human and Faithful</a><span>{u["kick"]}</span></div>'
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>{FACES}{CSS}</style></head><body>
<section class="page">
 {top}
 <div class="ghead"><span class="kick">{u['kick']}</span><h1>{title}</h1><p>{intro}</p></div>
 <div class="meta"><div class="when">{x['when']}</div><div><span class="kick">{u['before']}</span><ol>{how}</ol></div></div>
 <div class="qs {dens}"><div class="qcols">{qg}</div></div>
 <div class="tip"><span class="kick">{u['tip']}</span><p>{tip}</p></div>
 {foot(1)}
</section>
<section class="page">
 {top}
 <div class="story"><span class="kick">{u['story']}</span><h2><a href="{SITE}{u['stories']}">{dil[1]}</a></h2><p>{dil[2]}</p><ol>{''.join(f'<li>{q}</li>' for q in dil[3])}</ol></div>
 <div class="wis"><h2>{u['wis']}</h2><p class="wp">{u['wisp']}</p><div class="wgrid">{wis}</div></div>
 <p class="ichoose" style="margin:0 0 10px">{GN.UI[lang]['choose']}</p>
 <div class="dual">
  <div><span class="kick">{u['prac']}</span><h3><a href="{SITE}{u['practices']}#p-{xx['practice']}">{ph}</a></h3><p>{pdo}</p><p class="r" style="color:#525e70"><b style="color:#c0563b">{u['roots']}</b> {proots}</p></div>
  <div class="links"><span class="kick">{u['more']}</span>{links}<a href="{SITE}{u['pre']}{page}">{'All the conversation guides' if lang=='en' else 'Todas las guías para conversar'} →</a></div>
 </div>
 <div class="notes"><span class="kick">{'Notes' if lang=='en' else 'Notas'}</span></div>
 {foot(2)}
</section></body></html>"""

CSS2 = """
.ichoose{margin:8px 0 0;font-size:11.2pt;color:#16243b}.ichoose b{color:#c0563b}
.story1{background:#fff;border:1px solid #e2ddd2;border-left:4px solid #c0563b;border-radius:14px;padding:13px 16px;margin-top:14px}
.story1 h2{font:400 19pt/1.05 'Instrument Serif';margin:5px 0 5px}
.story1 p{margin:0;font-size:11.6pt}
.q5{flex:1;padding-top:14px}
.q5 h2{font:400 20pt/1 'Instrument Serif';margin:0 0 10px}
.q5 ol{margin:0;padding-left:24px}
.q5 li{font-size:13.2pt;line-height:1.36;margin:0 0 12px}
.q5 li::marker{font:400 15pt 'Instrument Serif';color:#c0563b}
.deep{margin-top:16px;padding:14px 16px;border-radius:14px;background:#e9eff6}
.deep h2{font:400 20pt/1 'Instrument Serif';margin:4px 0 6px}
.deep p{margin:0;font-size:12pt}
.safe{margin-top:14px;padding:11px 14px;border-radius:10px;border-left:4px solid #c0563b;background:#fff6f2;font-size:10.6pt}
.safe b{display:block;color:#c0563b;margin-bottom:3px}
"""

def build_new(gid, lang):
    u = L[lang]; d = GN.G[gid][lang]; U = GN.UI[lang]; slug = GN.G[gid]['practice']
    pi = life.SL.index(slug); ph, pdo, proots = life.PRA[lang]['items'][pi]
    def lk(h):
        if h.startswith('http'): return h
        if h.startswith('index.html'): return SITE + (('es.html' + h[len('index.html'):]) if lang == 'es' else h)
        return SITE + ('' if h.startswith('files/') else u['pre']) + h
    page = 'conversations.html'
    setting = [n for k, n, _ in GN.SETTINGS[lang] if k == GN.SETTING_OF[gid]][0]
    foot = lambda n: (f'<div class="foot"><span><a href="{SITE}{u["pre"]}{page}"><b>humanandfaithful.ai</b></a> · {u["foot"]}</span><span>{d["title"]} · {n}/2</span></div>')
    top = f'<div class="top"><a class="brand" href="{SITE}{"" if lang=="en" else "es.html"}">{LOGO}Human and Faithful</a><span>{u["kick"]} · {setting}</span></div>'
    qs = ''.join(f'<li>{q}</li>' for q in d['qs'])
    res = ''.join(f'<a href="{lk(h)}">{t} →</a>' for t, h in d['res'])
    safe = f'<div class="safe"><b>{U["safe"]}</b>{d["safe"]}</div>' if d['safe'] else ''
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{d['title']}</title><style>{FACES}{CSS}{CSS2}</style></head><body>
<section class="page">
 {top}
 <div class="ghead"><span class="kick">{u['kick']}</span><h1>{d['title']}</h1><p>{d['intro']}</p></div>
 <div class="meta" style="grid-template-columns:1fr"><div class="when">{d['when']}</div></div>
 <div class="story1"><span class="kick">{U['story']}</span><h2>{d['story'][0]}</h2><p>{d['story'][1]}</p></div>
 <div class="q5"><h2>{U['talk']}</h2><ol>{qs}</ol></div>
 <div class="tip"><span class="kick">{U['tryit']}</span><p>{d['tryit']}</p></div>
 <p class="ichoose">{U['choose']}</p>
 {foot(1)}
</section>
<section class="page">
 {top}
 <div class="deep"><span class="kick">{U['deeper']}</span><h2>{'A question for your faith or values' if lang=='en' else 'Una pregunta para tu fe o tus valores'}</h2><p>{d['deeper']}</p></div>
 {safe}
 <div class="dual">
  <div><span class="kick">{U['practice']}</span><h3><a href="{SITE}{u['practices']}#p-{slug}">{ph}</a></h3><p>{pdo}</p><p class="r" style="color:#525e70"><b style="color:#c0563b">{u['roots']}</b> {proots}</p></div>
  <div class="links"><span class="kick">{U['res']}</span>{res}<a href="{SITE}{u['pre']}{page}">{'All the conversation guides' if lang=='en' else 'Todas las guías para conversar'} →</a></div>
 </div>
 <div class="notes"><span class="kick">{'Notes' if lang=='en' else 'Notas'}</span></div>
 {foot(2)}
</section></body></html>"""

if __name__ == '__main__':
    for gid in FILES:
        for lang in ('en', 'es'):
            open(f'{OUT}{gid}-{lang}.html', 'w').write(build_new(gid, lang) if gid in GN.G else build(gid, lang))
    print('guides html ok')
