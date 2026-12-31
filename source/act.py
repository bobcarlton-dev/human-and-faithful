import hq
ROAD = 'https://www.humanetech.com/ai-roadmap'
GUIDE = 'https://www.humanetech.com/youth/imagine-humane-technology'
ORGS = [
 ('Center for Humane Technology', 'https://www.humanetech.com/', 'Pushes for changes in the rules and incentives behind technology.', 'Impulsa cambios en las reglas e incentivos detrás de la tecnología.'),
 ('LOG OFF', 'https://www.logoffmovement.org/', 'Young people helping other young people build a healthier relationship with technology.', 'Jóvenes que ayudan a otros jóvenes a tener una relación más sana con la tecnología.'),
 ('Common Sense Media', 'https://www.commonsensemedia.org/', 'Research, ratings and policy work on kids, families and technology.', 'Investigación, reseñas y trabajo de políticas sobre niños, familias y tecnología.'),
 ('Faith Family Technology Network', 'https://www.faithfamilytech.org/', 'Faith leaders, researchers and tech experts working on how technology can serve families.', 'Líderes de fe, investigadores y expertos en tecnología que trabajan para que la tecnología sirva a las familias.'),
]
T = {
 'en': dict(q='“AI is the defining civil and human rights issue of our lifetime.”', qa='Chris Hyams, former CEO of Indeed, and Meme Styles, founder and president of Measure, writing in <a href="https://fortune.com/2026/03/11/ai-civil-human-rights-issue-hbcus/" target="_blank" rel="noopener"><i>Fortune</i></a>.', kicker='Speak up together', credit='Drawing on the work of', h2='What we can do together',
   lede='Personal choices matter, and so do shared ones. Whatever you think about AI, you have a say in how it’s built and used, and that power grows when people act together. Some people building AI say no one can stop it. Neighbors who organize have already changed what gets built. You can work on today’s harms and tomorrow’s risks at the same time. These ideas draw on the <a href="https://www.humanetech.com/" target="_blank" rel="noopener">Center for Humane Technology</a>’s work.',
   c1='What to ask for', c1n='',
   l1=['Insist companies answer for harm they could foresee', 'Protect kids and teens from emotionally exploitative chatbots', 'Protect your data, likeness and privacy from surveillance'],
   c2='Ways to speak up', c2n='',
   l2=['Share your story if technology has hurt you', 'Organize with parents and teachers who share concerns', 'Change your own tech habits, then help others'],
   c3='Ideas for faith communities', c3n='Local action counts. City councils and county boards decide on data centers and on AI in public services, and their meetings are open to the public.',
   l3=['Weigh in when data centers are planned nearby', 'Set AI safeguards for your schools', 'Give young people a real seat in advocacy', 'Revisit your community’s approach to AI every few months, since the tools keep changing'],
   orgs='Groups working on this', src='Group descriptions are our own summaries.',
   rm_h='Go deeper with the AI Roadmap', rm_p='The Center for Humane Technology’s 2026 report explains each principle and offers five steps you can take now, including protecting your data and calling your representatives.', rm_b='Read the AI Roadmap'),
 'es': dict(q='“La IA es el gran tema de derechos civiles y derechos humanos de nuestra vida.”', qa='Chris Hyams, ex director ejecutivo de Indeed, y Meme Styles, fundadora y presidenta de Measure, en <a href="https://fortune.com/2026/03/11/ai-civil-human-rights-issue-hbcus/" target="_blank" rel="noopener"><i>Fortune</i></a> (en inglés). Traducción nuestra.', kicker='Alcemos la voz juntos', credit='Basado en el trabajo de', h2='Lo que podemos hacer juntos',
   lede='Las decisiones personales importan, y las compartidas también. Pienses lo que pienses de la IA, puedes opinar sobre cómo se construye y se usa, y esa fuerza crece cuando las personas actúan juntas. Algunas personas que construyen la IA dicen que nadie puede detenerla. Los vecinos que se organizan ya han cambiado lo que se construye. Se puede trabajar a la vez en los daños de hoy y en los riesgos de mañana. Estas ideas se basan en el trabajo del <a href="https://www.humanetech.com/" target="_blank" rel="noopener">Center for Humane Technology</a>.',
   c1='Qué pedir', c1n='',
   l1=['Insiste en que las empresas respondan por daños previsibles', 'Protege a niños y adolescentes de chatbots que explotan sus emociones', 'Protege tus datos, tu imagen y tu privacidad de la vigilancia'],
   c2='Formas de alzar la voz', c2n='',
   l2=['Comparte tu historia si la tecnología te ha dañado', 'Organízate con padres y maestros que comparten tus preocupaciones', 'Cambia tus propios hábitos con la tecnología y ayuda a otros'],
   c3='Ideas para comunidades de fe', c3n='Lo local cuenta. Los concejos municipales y los condados deciden sobre centros de datos y sobre la IA en los servicios públicos, y sus reuniones son abiertas al público.',
   l3=['Opinen cuando se planee un centro de datos cerca', 'Pongan salvaguardas de IA en sus escuelas', 'Den a los jóvenes un lugar real en la incidencia', 'Revisen el enfoque de su comunidad sobre la IA cada pocos meses, porque las herramientas siguen cambiando'],
   orgs='Grupos que trabajan en esto', src='Las descripciones de los grupos son resúmenes nuestros.',
   rm_h='Profundiza con el AI Roadmap', rm_p='El informe de 2026 del Center for Humane Technology explica cada principio y ofrece cinco pasos que puedes dar ahora, como proteger tus datos y llamar a tus representantes. Está en inglés.', rm_b='Leer el AI Roadmap'),
}
COM = {
 'en': dict(h='The future belongs to all of us', p='Help your community become a place where people meet face to face.', photo='Photo', items=[
   ('Families', 'Create rituals where children experience the full attention of adults and contribute meaningfully to family life.', 'images/community-families.jpg', 'Kampus Production', 'https://www.pexels.com/photo/8507673/'),
   ('Schools', 'Protect opportunities for curiosity, disagreement, collaboration and the satisfaction of figuring something out.', 'images/community-schools.jpg', 'Yan Krukau', 'https://www.pexels.com/photo/8617984/'),
   ('Neighborhoods', 'Create more opportunities for people to know one another, share skills and become people their neighbors can count on.', 'images/community-neighborhoods.jpg', '', 'https://www.pexels.com/photo/5029923/')]),
 'es': dict(h='El futuro nos pertenece a todos', p='Ayuda a que tu comunidad sea un lugar donde las personas se encuentran cara a cara.', photo='Foto', items=[
   ('Familias', 'Crea rituales en los que los niños reciban toda la atención de los adultos y aporten algo real a la vida familiar.', 'images/community-families.jpg', 'Kampus Production', 'https://www.pexels.com/photo/8507673/'),
   ('Escuelas', 'Protege los espacios para la curiosidad, el desacuerdo, la colaboración y la satisfacción de descubrir algo por uno mismo.', 'images/community-schools.jpg', 'Yan Krukau', 'https://www.pexels.com/photo/8617984/'),
   ('Barrios', 'Crea más oportunidades para que las personas se conozcan, compartan habilidades y se vuelvan alguien con quien sus vecinos pueden contar.', 'images/community-neighborhoods.jpg', '', 'https://www.pexels.com/photo/5029923/')]),
}
def comrow(lang):
    c = COM[lang]; X = ' target="_blank" rel="noopener"'
    it = ''.join(f'<li><figure><img src="{img}" alt="" loading="lazy" width="1200" height="800"><figcaption>{c["photo"]}: {(who + " / ") if who else ""}<a href="{u}"{X}>Pexels</a></figcaption></figure><h4>{h}</h4><p>{t}</p></li>' for h, t, img, who, u in c['items'])
    return f'<div class="comrow"><h3>{c["h"]}</h3><p class="comp">{c["p"]}</p><ul>{it}</ul></div>'
ALT={'en':'Meme Styles and Chris Hyams','es':'Meme Styles y Chris Hyams'}
K={'en':'What’s at stake','es':'Lo que está en juego'}
def block(lang):
    t = T[lang]; i = 2 if lang == 'en' else 3
    col = lambda h, n, l: f'<div class="actcol"><h3>{h}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in l) + (f'</ul><p class="actnote">{n}</p></div>' if n else '</ul></div>')
    orgs = ''.join(f'<a href="{u}" target="_blank" rel="noopener"><b>{n}</b><span>{o[i]}</span></a>' for o in ORGS for n, u in [(o[0], o[1])])
    return (f'<section class="sec" id="act" aria-labelledby="act-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{t["kicker"]}</span><h2 id="act-h">{t["h2"]}</h2></div><div><p>{t["lede"]}</p></div></div>\n'
            f'    <div class="act-harris act-harris-q">{hq.block(lang)}</div>\n'
            f'    {comrow(lang)}\n'
            f'    <div class="actgrid">{col(t["c1"],t["c1n"],t["l1"])}{col(t["c2"],t["c2n"],t["l2"])}{col(t["c3"],t["c3n"],t["l3"])}</div>\n'
            f'    <div class="roadmap"><div><h3>{t["rm_h"]}</h3><p>{t["rm_p"]}</p></div><a class="btn" href="{ROAD}" target="_blank" rel="noopener">{t["rm_b"]}</a></div>\n'
            f'    <h3 class="orgs-h">{t["orgs"]}</h3><div class="orgs">{orgs}</div>\n'
            '  </div>\n</section>\n\n')
CSS = """
.comrow{margin:28px 0 30px}
.comrow h3{font:400 clamp(26px,2.6vw,34px)/1.15 var(--serif);margin:0 0 6px}
.comrow .comp{margin:0 0 18px;color:var(--soft)}
.comrow ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.comrow figure{margin:0 0 12px;position:relative}
.comrow img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:14px;display:block}
.comrow figcaption{font-size:12px;color:var(--soft);margin-top:6px}
.comrow figcaption a{color:inherit}
.comrow h4{font:600 18px/1.3 var(--sans);margin:0 0 6px}
.comrow p{margin:0;font-size:16.5px;line-height:1.55}
@media(max-width:760px){.comrow ul{grid-template-columns:minmax(0,1fr)}}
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
