import hq
ROAD = 'https://www.humanetech.com/ai-roadmap'
GUIDE = 'https://www.humanetech.com/youth/imagine-humane-technology'
ORGS = [
 ('Center for Humane Technology', 'https://www.humanetech.com/', 'Pushes for changes in the rules and incentives behind technology.', 'Impulsa cambios en las reglas e incentivos detrás de la tecnología.'),
 ('LOG OFF', 'https://www.logoffmovement.org/', 'Young people helping other young people build a healthier relationship with technology.', 'Jóvenes que ayudan a otros jóvenes a tener una relación más sana con la tecnología.'),
 ('Common Sense Media', 'https://www.commonsensemedia.org/', 'Research, ratings and policy work on kids, families and technology.', 'Investigación, reseñas y trabajo de políticas sobre niños, familias y tecnología.'),
 ('Future of Life Institute', 'https://futureoflife.org/', 'Works on how the most powerful AI should be governed.', 'Trabaja en cómo se debe gobernar la IA más poderosa.'),
]
T = {
 'en': dict(q='“AI is the defining civil and human rights issue of our lifetime.”', qa='Chris Hyams, former CEO of Indeed, and Meme Styles, founder and president of Measure.', kicker='Speak up together', credit='Drawing on the work of', h2='What we can do together',
   lede='Personal choices matter, and so do shared ones. Whatever you think about AI, you have a say in how it’s built and used. A sense of agency grows by acting, and it grows with other people. No one gains real power over their own life alone. Small wins add up, especially when people act together. You don’t have to choose between today’s harms and tomorrow’s risks. You can work on both. These ideas draw on the <a href="https://www.humanetech.com/" target="_blank" rel="noopener">Center for Humane Technology</a>’s work.',
   c1='What to ask for', c1n='',
   l1=['Demand independent safety testing and public risk reports', 'Insist companies answer for harm they could foresee', 'Protect kids and teens from emotionally exploitative chatbots', 'Defend meaningful work and give workers a say', 'Protect your data, likeness and privacy from surveillance', 'Back international limits and public oversight of AI'],
   c2='Ways to speak up', c2n='',
   l2=['Meet elected officials and testify at public hearings', 'Share your story if technology has hurt you', 'Switch from harmful products and request better ones', 'Organize with parents and teachers who share concerns', 'Change your own tech habits, then help others', 'Teach others how tech companies profit from attention'],
   c3='Ideas for faith communities', c3n='',
   l3=['Partner with local groups pushing for AI guardrails', 'Ask companies to disclose how their AI works', 'Set AI safeguards for your schools and hospitals', 'Weigh in when data centers are planned nearby', 'Use your purchases and investments to demand accountability', 'Give young people a real seat in advocacy'],
   orgs='Groups working on this', src='Group descriptions are our own summaries.',
   rm_h='Go deeper: the AI Roadmap', rm_p='The Center for Humane Technology’s 2026 report explains each principle, what lawmakers and researchers are already doing, and five first steps that are possible now: clear responsibility for AI products, safer designs that don’t pretend to be human, control over your data and likeness, protection for whistleblowers, and calling your representatives about the AI issues in your own life.', rm_b='Read the AI Roadmap'),
 'es': dict(q='“La IA es el gran tema de derechos civiles y derechos humanos de nuestra vida.”', qa='Chris Hyams, ex director ejecutivo de Indeed, y Meme Styles, fundadora y presidenta de Measure. Traducción nuestra.', kicker='Alcemos la voz juntos', credit='Basado en el trabajo de', h2='Lo que podemos hacer juntos',
   lede='Las decisiones personales importan, y las compartidas también. Pienses lo que pienses de la IA, puedes opinar sobre cómo se construye y se usa. La capacidad de actuar crece al actuar, y crece junto a otras personas. Nadie logra poder real sobre su propia vida a solas. Los pequeños logros suman, sobre todo cuando las personas actúan juntas. No hace falta elegir entre los daños de hoy y los riesgos de mañana. Se puede trabajar en ambos. Estas ideas se basan en el trabajo del <a href="https://www.humanetech.com/" target="_blank" rel="noopener">Center for Humane Technology</a>.',
   c1='Qué pedir', c1n='',
   l1=['Exige pruebas de seguridad independientes e informes públicos de riesgos', 'Insiste en que las empresas respondan por daños previsibles', 'Protege a niños y adolescentes de chatbots que explotan sus emociones', 'Defiende el trabajo con sentido y que los trabajadores opinen', 'Protege tus datos, tu imagen y tu privacidad de la vigilancia', 'Apoya límites internacionales y supervisión pública de la IA'],
   c2='Formas de alzar la voz', c2n='',
   l2=['Reúnete con tus representantes y habla en audiencias públicas', 'Comparte tu historia si la tecnología te ha dañado', 'Deja los productos dañinos y pide mejores opciones', 'Organízate con padres y maestros que comparten tus preocupaciones', 'Cambia tus propios hábitos con la tecnología y ayuda a otros', 'Enseña a otros cómo lucran las empresas con nuestra atención'],
   c3='Ideas para comunidades de fe', c3n='',
   l3=['Únanse a grupos locales que piden límites para la IA', 'Pidan a las empresas que expliquen cómo funciona su IA', 'Pongan salvaguardas de IA en sus escuelas y hospitales', 'Opinen cuando se planee un centro de datos cerca', 'Usen sus compras e inversiones para exigir rendición de cuentas', 'Den a los jóvenes un lugar real en la incidencia'],
   orgs='Grupos que trabajan en esto', src='Las descripciones de los grupos son resúmenes nuestros.',
   rm_h='Para profundizar: el AI Roadmap', rm_p='El informe de 2026 del Center for Humane Technology explica cada principio, lo que legisladores e investigadores ya están haciendo y cinco primeros pasos posibles hoy: responsabilidad clara por los productos de IA, diseños más seguros que no se hacen pasar por humanos, control sobre tus datos y tu imagen, protección para quienes denuncian riesgos y llamar a tus representantes sobre los temas de IA que afectan tu vida. Está en inglés.', rm_b='Leer el AI Roadmap'),
}
ALT={'en':'Meme Styles and Chris Hyams','es':'Meme Styles y Chris Hyams'}
K={'en':'What’s at stake','es':'Lo que está en juego'}
def block(lang):
    t = T[lang]; i = 2 if lang == 'en' else 3
    col = lambda h, n, l: f'<div class="actcol"><h3>{h}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in l) + (f'</ul><p class="actnote">{n}</p></div>' if n else '</ul></div>')
    orgs = ''.join(f'<a href="{u}" target="_blank" rel="noopener"><b>{n}</b><span>{o[i]}</span></a>' for o in ORGS for n, u in [(o[0], o[1])])
    return (f'<section class="sec" id="act" aria-labelledby="act-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{t["kicker"]}</span><h2 id="act-h">{t["h2"]}</h2></div><div><p>{t["lede"]}</p></div></div>\n'
            f'    <div class="act-harris act-harris-q">{hq.block(lang)}</div>\n'
            f'    <div class="actgrid">{col(t["c1"],t["c1n"],t["l1"])}{col(t["c2"],t["c2n"],t["l2"])}{col(t["c3"],t["c3n"],t["l3"])}</div>\n'
            f'    <div class="roadmap"><div><h3>{t["rm_h"]}</h3><p>{t["rm_p"]}</p></div><a class="btn" href="{ROAD}" target="_blank" rel="noopener">{t["rm_b"]}</a></div>\n'
            f'    <h3 class="orgs-h">{t["orgs"]}</h3><div class="orgs">{orgs}</div>\n'
            f'    <p class="src">{t["src"]}</p>\n  </div>\n</section>\n\n')
CSS = """
.act-quote{margin:4px 0 18px;padding:2px 0 2px 18px;border-left:3px solid var(--coral-fill)}
.act-quote blockquote{margin:0;font:italic 400 clamp(22px,2.2vw,28px)/1.25 var(--serif);color:var(--ink)}
.act-quote figcaption{margin-top:6px;font-size:14px;color:#525e70}
.act-quote figcaption a{color:inherit}
.roadmap{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;align-items:center;margin-top:18px;padding:24px 28px;background:var(--navy);color:var(--on-navy);border-radius:var(--r)}
.roadmap h3{font:400 clamp(24px,2.4vw,30px)/1.15 var(--serif);margin-bottom:8px;color:#fff}
.roadmap p{margin:0;color:var(--on-navy-soft);max-width:72ch}
.roadmap .btn{background:#fff;color:var(--navy);border-color:#fff;white-space:nowrap}
@media(max-width:760px){.roadmap{grid-template-columns:minmax(0,1fr)}}
.act-credit{display:inline-flex;align-items:center;gap:14px;margin-top:6px;padding:10px 14px;background:#fff;border:1px solid var(--line);border-radius:12px;text-decoration:none}
.act-credit span{font-size:13px;color:#525e70}
.act-credit img{height:46px;width:auto}
/* Speak up together */
.actgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.actcol{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:24px 24px 18px;display:flex;flex-direction:column}
.actcol h3{font:400 26px/1.15 var(--serif);margin-bottom:12px}
.actcol ul{margin:0 0 14px;padding:0;list-style:none}
.actcol li{position:relative;padding:9px 0 9px 22px;border-top:1px solid var(--line);font-size:16px;line-height:1.45}
.actcol li::before{content:"";position:absolute;left:2px;top:17px;width:8px;height:8px;border-radius:50%;background:var(--coral-fill)}
.actnote{margin:auto 0 0;font-size:14px;color:var(--soft)}
.orgs-h{font:400 clamp(24px,2.4vw,30px)/1.1 var(--serif);margin:clamp(36px,4vw,52px) 0 14px}
.orgs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.orgs a{display:flex;flex-direction:column;gap:4px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;color:var(--ink);text-decoration:none}
.orgs a:hover{border-color:var(--blue)}
.orgs b{font-size:15.5px}
.orgs span{font-size:14px;color:var(--soft);line-height:1.4}
#act .src{margin-top:14px}
@media(max-width:1000px){.actgrid{grid-template-columns:minmax(0,1fr)}.orgs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.orgs{grid-template-columns:minmax(0,1fr)}}
"""
ANCHOR = '<section class="sec" id="try"'
if __name__ == '__main__':
    D = '/home/claude/human-and-faithful/'
    s = open(D+'index.src.html').read()
    if 'id="act"' not in s:
        assert s.count(ANCHOR) == 1
        s = s.replace(ANCHOR, block('en') + ANCHOR)
    s = s.replace('<a href="#practice">Take a step</a><a href="#try">Try AI safely</a>', '<a href="#practice">Take a step</a><a href="#act">Speak up together</a><a href="#try">Try AI safely</a>', 1)
    open(D+'index.src.html', 'w').write(s)
    c = open(D+'site.css').read()
    if 'Speak up together' not in c: open(D+'site.css', 'a').write(CSS)
    m = open('/home/claude/mk_es.py').read()
    m = m.replace('<a href="#practice">Take a step</a><a href="#try">Try AI safely</a>', '<a href="#practice">Take a step</a><a href="#act">Speak up together</a><a href="#try">Try AI safely</a>')
    m = m.replace('<a href="#practice">Da un paso</a><a href="#try">Prueba la IA con seguridad</a>', '<a href="#practice">Da un paso</a><a href="#act">Alcemos la voz juntos</a><a href="#try">Prueba la IA con seguridad</a>')
    if '# act block' not in m:
        k = m.index("open('/home/claude/es.full.html','w')")
        m = m[:k] + "\n# act block\nimport act\ns=s.replace(act.block('en'),act.block('es'))\n" + m[k:]
    open('/home/claude/mk_es.py', 'w').write(m)
    print('ok')


def fortune(lang):
    t = T[lang]
    return f'<div class="act-harris act-fortune ckp-harris"><figure class="hero-quote"><img src="images/hyams-styles-sq.jpg" alt="{ALT[lang]}" width="76" height="76"><div><p class="hq-k">{K[lang]}</p><blockquote>{t["q"]}</blockquote><p class="hq-c">{t["qa"]}</p></div></figure></div>'
