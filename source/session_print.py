# One-page printable "Try it together" session (EN and ES), from shape.py data.
import re, shape
from brief_print import FACES, LOGO
from guides_print import CSS, OUT, SITE
def clean(h): return re.sub(r'<a [^>]*>(.*?)</a>', r'\1', h)
CSS3 = """
.steps{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:12px}
.steps>li{display:grid;grid-template-columns:34px 1fr;gap:12px;background:#fff;border:1px solid #e2ddd2;border-radius:14px;padding:12px 16px}
.steps .n{width:30px;height:30px;border-radius:50%;background:#c0563b;color:#fff;font:700 14pt/30px 'Hanken Grotesk';text-align:center}
.steps h2{font:400 19pt/1.1 'Instrument Serif';margin:2px 0 6px}.steps h2 span{font:500 10pt 'Hanken Grotesk';color:#525e70}
.steps p{margin:0 0 6px;font-size:11.6pt}
.steps .pr{font:italic 400 14pt/1.3 'Instrument Serif';background:#e9eff6;border-left:3px solid #c0563b;border-radius:6px;padding:7px 12px}
.steps ul{margin:0;padding-left:18px}.steps ul li{font-size:11.6pt;margin:0 0 5px}
.need{margin:12px 0 0;font-size:11.6pt}
.endb{background:#16243b;color:#eef2f8;border-radius:14px;padding:12px 16px;margin-top:12px;font-size:12pt}.endb b{color:#f2a48c}
"""
L = {'en': dict(kick='Group session', foot='Free to print and share.', notes='Notes', help='Want help running this? Find Bob at bobcarlton.me.'),
     'es': dict(kick='Sesión en grupo', foot='Puedes imprimirla y compartirla.', notes='Notas', help='¿Quieren ayuda para hacerlo? Encuentren a Bob en bobcarlton.me.')}
def build(lang):
    c = shape.T[lang]; u = L[lang]
    title = c['th'].split(':')[0]; sub = c['th'].split(':')[1].strip().capitalize()
    steps = ''
    for i, (h, m, intro, pr, after) in enumerate(c['steps']):
        inner = (f'<p>{intro}</p>' if intro else '') + (f'<p class="pr">{pr}</p>' if pr else '') + (f'<p>{after}</p>' if after else '')
        if i == 2: inner += '<ul>' + ''.join(f'<li>{q}</li>' for q in c['qs']) + '</ul>'
        steps += f'<li><span class="n">{i+1}</span><div><h2>{h} <span>· {m}</span></h2>{inner}</div></li>'
    home = SITE + ('' if lang == 'en' else 'es.html')
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>{FACES}{CSS}{CSS3}</style></head><body>
<section class="page">
 <div class="top"><a class="brand" href="{home}">{LOGO}Human and Faithful</a><span>{u['kick']}</span></div>
 <div class="ghead"><span class="kick">{sub}</span><h1>{title}</h1><p>{c['tp']}</p></div>
 <ol class="steps">{steps}</ol>
 <div class="endb">{c['end']}</div>
 <div class="notes"><span class="kick">{u['notes']}</span></div>
 <div class="foot"><span><a href="{home}"><b>humanandfaithful.ai</b></a> · {u['foot']} {u['help']}</span><span>{title}</span></div>
</section></body></html>"""
if __name__ == '__main__':
    import json
    m = []
    for lang in ('en', 'es'):
        p = f'{OUT}session-{lang}.html'; open(p, 'w').write(build(lang))
        m.append([p, f'/home/claude/human-and-faithful/files/{"es-" if lang == "es" else ""}try-it-together-session.pdf'])
    open('/tmp/smap.json', 'w').write(json.dumps(m)); print('session html ok')
