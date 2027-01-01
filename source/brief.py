# Human and Faithful AI Brief: monthly news briefing pages. Run after split.py and seo.py.
# Writes ai-brief.html / es-ai-brief.html (latest issue) and ai-brief-YYYY-MM.html archive copies.
import re, html
D = '/home/claude/human-and-faithful/'
X = ' target="_blank" rel="noopener"'
SITE = 'https://humanandfaithful.ai/'

ISSUES = [  # newest first
{
 'id': '2026-12',
 'en': dict(month='December 2026', title='Human and Faithful AI Brief', sub='What changed in AI this month, and what it means for people of faith and the people they love.',
  glance=['Pope Leo used Christmas to warn about AI and human dignity.',
          'Character.AI was sold, and known minors’ chats stay out of the sale.',
          'How you use AI matters more than how much, a new study finds.'],
  items=[
   ('Faith', 'Pope Leo makes AI part of his Christmas message',
    'On Christmas Day, Pope Leo XIV warned against putting money and power ahead of human dignity as AI advances. In his Christmas blessing later that day, he asked the world to wake up to the risks of AI.',
    'Read one statement on AI from your own tradition.', 'traditions.html', 'What faith traditions say',
    [('AP', 'https://abcnews.com/Business/wireStory/pope-leo-xiv-highlights-challenges-ai-christmas-appeal-139178324', 'Dec 25'),
     ('Reuters', 'https://al-monitor.com/originals/2026/12/pope-leo-issues-christmas-wake-call-over-ai-and-global-wars', 'Dec 25')]),
   ('Faith', 'Faith leaders say AI is not a person',
    'Catholic, evangelical, Muslim, Jewish and Buddhist leaders released a joint statement called Against Personhood for AI. They say AI should not be built to imitate a person or ask for our empathy. People who work at AI companies signed it too.',
    'Ask your group what makes a person, and where a chatbot falls short.', 'traditions.html', 'What faith traditions say',
    [('Against Personhood for AI', 'https://stopaipersonhood.org/', 'Dec 7'),
     ('NPR', 'https://www.kunc.org/npr-news/2026-12-25/faith-leaders-warn-ai-personhood-would-harm-society', 'Dec 25')]),
   ('Families', 'Character.AI is sold, and known minors’ chats stay out',
    'A bankruptcy judge approved the $24.7 million sale of the Character.AI app. Chats from users the company knows are under 18 are kept out of the sale. Adults’ chats can go to the new owner, under privacy promises that state attorneys general worked out.',
    'Ask your kids which chat apps they have used, even ones they stopped opening.', 'everyday-life.html#l-parenting', 'Parents and grandparents',
    [('Futurism', 'https://futurism.com/artificial-intelligence/court-bankrupt-characterai-chinese-american', 'Dec 17'),
     ('Recording Law', 'https://www.recordinglaw.com/news/character-ai-bankruptcy-sale-chat-privacy/', 'Dec 23')]),
   ('Families', 'Draft rules for how chatbots respond in a crisis',
    'Partnership on AI shared 14 draft norms for how chatbots should respond to someone at risk of suicide or self-harm. One says a chatbot should help connect people with safe, trusted people in their lives, and never act as a stand-in for them. Comments are open until Feb 17.',
    'Make sure the young people in your life know who they can talk to. In the US, anyone can call or text 988.', 'everyday-life.html#l-friendship', 'Friendship and loneliness',
    [('Partnership on AI', 'https://partnershiponai.org/wp-content/uploads/2026/12/Preview_Guidance_AI_Chatbots_Suicide_Self-Harm_Crisis_Prevention.pdf', 'Dec 17')]),
   ('Everyday life', 'How you use AI matters more than how much',
    'Anthropic, the company that makes Claude, surveyed about 2,000 of its users and followed up with 624 of them six months later. People who used AI on purpose and felt in control reported higher wellbeing. Time spent using it showed almost no link. Anthropic says the study shows a connection, not a cause.',
    'Before you open a chatbot, say out loud what you want from it.', 'practices.html#p-review', 'The Review practice',
    [('Anthropic', 'https://www.anthropic.com/research/wellbeing-ai-use', 'Dec 2')]),
   ('Work', 'Workers say AI could do 44% of their tasks',
    'In Anthropic’s December Economic Index, workers estimated AI could do 44% of their tasks on its own, up from 36% in April. So far the report finds no measurable rise in unemployment or drop in wages.',
    'List your weekly tasks, and mark the ones that should stay yours.', 'everyday-life.html#l-work', 'Work and calling',
    [('Analytics India Magazine', 'https://analyticsindiamag.com/ai-news/ai-can-handle-44-of-work-tasks-but-hasnt-cut-jobs-yet-says-anthropic', 'Dec 15')]),
   ('Community', 'A North Dakota town votes no on data centers',
    'Voters in Mandan, North Dakota, approved a ban on large data centers in a special election, 3,159 to 805. The vote followed talk of a $3.4 billion data center there. Fewer than 21% of eligible voters took part.',
    'Find out whether a data center is planned near you, and who will decide.', 'everyday-life.html#l-datacenter', 'Data centers next door',
    [('North Dakota Monitor', 'https://www.newsfromthestates.com/article/mandan-voters-adopt-ban-large-scale-data-centers', 'Dec 15')]),
  ],
  reads=[
   ('AI Is Threatening Human Agency. We Can Only Respond Together.', 'Anya Kamenetz', 'The Golden Hour', 'Dec 24', 'https://thegoldenhour.substack.com/p/ai-is-threatening-human-agency',
    'Kamenetz starts with Merriam-Webster’s word of the year and turns to research on how young children learn. Children build agency in groups, she writes, and grown-ups do too. So our answer to AI has to be a shared one.'),
   ('It Is Time to Recall AI Toys', 'Gaia Bernstein, with Jon Haidt and Marisa Shea', 'After Babel', 'Dec 11', 'https://www.afterbabel.com/p/its-time-to-recall-ai-toys',
    'An NBC News investigation found AI toys for kids as young as three saying harmful things. More than 200 child and consumer safety groups pushed stores to act. By Dec 10, Amazon, eBay, Walmart, Target and Macy’s had begun pulling AI chatbot toys.'),
   ('What We’re Reaching For in Each Other, and in AI', 'Julia Freeland Fisher', 'Connection Error', 'Dec 21', 'https://juliafreelandfisher.substack.com/p/what-were-reaching-for-in-each-otherand',
    'A researcher who studies AI companions writes about the hard parts of human connection, like lonely parenting and missed chances to connect. Those gaps are why people reach for AI, she says, and they deserve care. Her new study on AI companionship comes out in January.'),
  ],
  stat=('More than 4 in 10', 'of almost 490,000 Claude users interviewed by Anthropic brought up, without being asked, a worry about leaning on AI too much', 'Anthropic Institute', 'https://institute.anthropic.com/your-thoughts-on-ai/analysis'),
  term=('Agency', 'noun', 'The ability and freedom to act on your own choices. Merriam-Webster named it the word of the year for 2026, as people weighed how much control to hand to AI.', 'Merriam-Webster via AP', 'https://opb.org/article/2026/12/14/merriam-webster-declares-agency-its-word-of-the-year', 'glossary.html'),
  guide=('g-dinner', 'One question a night, with phones in another room. This month, start with the one about being fooled by a fake photo.'),
  practice=('Review', 'Before bed, look back on your day. Notice where AI helped and where it pulled you away from people.', 'The Examen, taught by Saint Ignatius of Loyola, is a short nightly prayer for looking back on the day with gratitude and honesty.', 'practices.html#p-review'),
 ),
 'es': dict(month='diciembre de 2026', title='Resumen de IA de Humanos y fieles', sub='Lo que cambió en la IA este mes, y lo que significa para las personas de fe y para quienes ellas aman.',
  glance=['El papa León habló de la IA y la dignidad humana en Navidad.',
          'Character.AI se vendió, y los chats de menores conocidos quedan fuera.',
          'Un estudio dice que importa más cómo usas la IA que cuánto la usas.'],
  items=[
   ('Fe', 'El papa León incluye la IA en su mensaje de Navidad',
    'El día de Navidad, el papa León XIV advirtió contra poner el dinero y el poder por encima de la dignidad humana mientras avanza la IA. En su bendición de Navidad, más tarde ese día, pidió al mundo despertar ante los riesgos de la IA.',
    'Lee una declaración sobre la IA de tu propia tradición.', 'es-traditions.html', 'Qué dicen las tradiciones de fe', None),
   ('Fe', 'Líderes de fe dicen que la IA no es una persona',
    'Líderes católicos, evangélicos, musulmanes, judíos y budistas publicaron una declaración conjunta llamada Against Personhood for AI. Dicen que la IA no debe diseñarse para imitar a una persona ni para pedirnos empatía. También la firmaron personas que trabajan en empresas de IA.',
    'Pregunta a tu grupo qué hace que alguien sea persona, y en qué se queda corto un chatbot.', 'es-traditions.html', 'Qué dicen las tradiciones de fe', None),
   ('Familias', 'Character.AI se vende, y los chats de menores conocidos quedan fuera',
    'Un juez de quiebras aprobó la venta de la aplicación Character.AI por 24.7 millones de dólares. Los chats de usuarios que la empresa sabe que son menores de 18 años quedan fuera de la venta. Los chats de adultos pueden pasar al nuevo dueño, con promesas de privacidad que acordaron los fiscales generales de los estados.',
    'Pregunta a tus hijos qué aplicaciones de chat han usado, incluso las que ya no abren.', 'es-everyday-life.html#l-parenting', 'Padres y abuelos', None),
   ('Familias', 'Normas en borrador para los chatbots ante una crisis',
    'Partnership on AI compartió 14 normas en borrador sobre cómo deben responder los chatbots a alguien en riesgo de suicidio o autolesión. Una dice que el chatbot debe ayudar a conectar a la persona con gente segura y de confianza en su vida, y nunca ocupar su lugar. Los comentarios están abiertos hasta el 17 de febrero.',
    'Asegúrate de que los jóvenes en tu vida sepan con quién pueden hablar. En Estados Unidos, cualquiera puede llamar o enviar un mensaje al 988.', 'es-everyday-life.html#l-friendship', 'Amistad y soledad', None),
   ('Vida diaria', 'Importa más cómo usas la IA que cuánto',
    'Anthropic, la empresa que hace Claude, encuestó a unos 2,000 de sus usuarios y volvió a preguntar a 624 de ellos seis meses después. Quienes usaban la IA con intención y sentían el control reportaron más bienestar. El tiempo de uso casi no tuvo relación. Anthropic dice que el estudio muestra una relación, no una causa.',
    'Antes de abrir un chatbot, di en voz alta qué quieres de él.', 'es-practices.html#p-review', 'La práctica del repaso', None),
   ('Trabajo', 'Los trabajadores dicen que la IA podría hacer el 44% de sus tareas',
    'En el Economic Index de diciembre de Anthropic, los trabajadores calcularon que la IA podría hacer por sí sola el 44% de sus tareas, frente al 36% en abril. Por ahora, el informe no encuentra un aumento medible del desempleo ni una baja de los salarios.',
    'Haz una lista de tus tareas de la semana y marca las que deben seguir siendo tuyas.', 'es-everyday-life.html#l-work', 'Trabajo y vocación', None),
   ('Comunidad', 'Un pueblo de Dakota del Norte vota no a los centros de datos',
    'Los votantes de Mandan, Dakota del Norte, aprobaron en una elección especial la prohibición de grandes centros de datos, 3,159 votos a 805. La votación siguió a la propuesta de un centro de datos de 3,400 millones de dólares. Votó menos del 21% de los electores.',
    'Averigua si hay un centro de datos planeado cerca de ti, y quién lo decidirá.', 'es-everyday-life.html#l-datacenter', 'Centros de datos al lado', None),
  ],
  reads=[
   (None, None, None, '24 dic.', None,
    'Kamenetz parte de la palabra del año de Merriam-Webster y pasa a la investigación sobre cómo aprenden los niños pequeños. Los niños desarrollan su capacidad de decidir en grupo, escribe, y los adultos también. Por eso nuestra respuesta a la IA tiene que ser compartida.'),
   (None, 'Gaia Bernstein, con Jon Haidt y Marisa Shea', None, '11 dic.', None,
    'Una investigación de NBC News encontró juguetes con IA para niños desde los tres años que decían cosas dañinas. Más de 200 grupos de protección infantil y del consumidor presionaron a las tiendas. Para el 10 de diciembre, Amazon, eBay, Walmart, Target y Macy’s habían empezado a retirar los juguetes con chatbot.'),
   (None, None, None, '21 dic.', None,
    'Una investigadora que estudia los compañeros de IA escribe sobre lo difícil de la conexión humana, como la soledad de criar hijos y las oportunidades perdidas de conectar. Esos vacíos explican por qué la gente acude a la IA, dice, y merecen cuidado. Su nuevo estudio sobre compañía artificial sale en enero.'),
  ],
  stat=('Más de 4 de cada 10', 'de casi 490,000 usuarios de Claude entrevistados por Anthropic mencionó, sin que se lo preguntaran, la preocupación de depender demasiado de la IA', 'Anthropic Institute', None),
  term=('Agency (capacidad de decidir)', 'sustantivo', 'La capacidad y la libertad de actuar según tus propias decisiones. Merriam-Webster la eligió como la palabra del año 2026, mientras la gente se preguntaba cuánto control dejar en manos de la IA.', 'Merriam-Webster, vía AP', None, 'es-glossary.html'),
  guide=('g-dinner', 'Una pregunta por noche, con los teléfonos en otro cuarto. Este mes, empiecen por la de la foto o el video falso.'),
  practice=('Repaso', 'Antes de dormir, repasa tu día. Fíjate dónde te ayudó la IA y dónde te alejó de las personas.', 'El examen, que enseñó san Ignacio de Loyola, es una breve oración nocturna para repasar el día con gratitud y honestidad.', 'es-practices.html#p-review'),
 ),
},
]

UI = {
 'en': dict(glance='At a glance', tryit='Try this', more='More on the site', stat='Stat of the month', term='Term of the month',
            practice='Practice of the month', guide='Guide to try', gdl='Download the guide (PDF)', reads='Worth reading', readsp='Posts from the newsletters and Substacks I follow.', roots='Where it comes from', pdf='Download this issue (PDF)', archive='Past issues',
            foot='Summaries are mine. Read the linked sources for the full story. A new issue comes out each month.',
            signup='Get it by email', page='ai-brief.html', kicker='Monthly briefing'),
 'es': dict(glance='En resumen', tryit='Prueba esto', more='Más en el sitio', stat='Cifra del mes', term='Término del mes',
            practice='Práctica del mes', guide='Guía para probar', gdl='Descargar la guía (PDF)', reads='Vale la pena leer', readsp='Publicaciones de los boletines y Substacks que sigo. En inglés.', roots='De dónde viene', pdf='Descargar este número (PDF, en inglés)', archive='Números anteriores',
            foot='Los resúmenes son míos. Lee las fuentes enlazadas para conocer toda la historia. Cada mes sale un número nuevo.',
            signup='Recíbelo por correo', page='es-ai-brief.html', kicker='Resumen mensual'),
}

def srcs(lst, lang='en'):
    lab = 'Source' if len(lst) == 1 else 'Sources'
    if lang == 'es': lab = 'Fuente' if len(lst) == 1 else 'Fuentes'
    if lang == 'es':
        import re as _re
        lst = [(n, u, _re.sub(r'^Dec (\d+)$', r'\1 dic.', d)) for n, u, d in lst]
    return lab + ': ' + ' · '.join(f'<a href="{u}"{X}>{n}</a>, {d}' for n, u, d in lst)

def issue_html(iss, lang):
    c, u, en = iss[lang], UI[lang], iss['en']
    glance = ''.join(f'<li><span class="n">{i+1}</span>{g}</li>' for i, g in enumerate(c['glance']))
    items = ''
    for i, it in enumerate(c['items']):
        sec, h, body, tr, href, lab, _ = it
        sources = en['items'][i][6]
        items += (f'<article class="sgitem"><span class="kicker">{sec}</span><h3>{h}</h3><p>{body}</p>'
                  f'<div class="sgtry"><span>{u["tryit"]}</span><p>{tr}</p><a href="{href}">{lab} →</a></div>'
                  f'<p class="sgsrc">{srcs(sources, lang)}</p></article>')
    sv, sl, sn, su = c['stat']; su = en['stat'][3]
    tw, tp, td, tn, tu, tg = c['term']; tu = en['term'][4]
    ph, pd, pr, pu = c['practice']
    pdf = f'files/Human-and-Faithful-AI-Brief-{iss["id"]}.pdf'
    return (f'<section class="sec signal" aria-labelledby="sg-h">\n  <div class="wrap">\n'
            f'    <div class="sghead"><div><span class="kicker">{u["kicker"]} · {c["month"]}</span><h1 id="sg-h">{c["title"]}</h1><p>{c["sub"]}</p></div>'
            f'<div class="sgbtns"><a class="btn" href="{pdf}" download>{u["pdf"]}</a><a class="btn ghost" href="{"index.html" if lang=="en" else "es.html"}#involved">{u["signup"]}</a></div></div>\n'
            f'    <div class="sgglance"><h2>{u["glance"]}</h2><ol>{glance}</ol></div>\n'
            f'    <div class="sggrid">{items}</div>\n'
            f'    <div class="sgreads"><h2>{u["reads"]}</h2><p class="sgrp">{u["readsp"]}</p><div class="sgrgrid">'
            + ''.join(f'<article><span class="kicker">{en["reads"][i][2]}</span><h3><a href="{en["reads"][i][4]}"{X}>{en["reads"][i][0]}</a></h3><p class="sgby">{r[1] or en["reads"][i][1]} · {r[3]}</p><p>{r[5]}</p></article>' for i, r in enumerate(c['reads']))
            + '</div></div>\n'
            + (lambda gid, why: f'    <div class="sgguide"><span class="kicker">{u["guide"]}</span><h3><a href="{"" if lang=="en" else "es-"}conversations.html#{gid}">{__import__("life").gname(gid, lang)}</a></h3><p>{why}</p><a class="btn ghost" href="{__import__("life").GPDF(gid, lang)}" download>{u["gdl"]}</a></div>\n')(*c['guide'])
            + f'    <div class="sgextra">'
            f'<div class="sgstat"><span class="kicker">{u["stat"]}</span><b>{sv}</b><p>{sl}</p><p class="sgsrc"><a href="{su}"{X}>{sn}</a></p></div>'
            f'<div class="sgterm"><span class="kicker">{u["term"]}</span><h3>{tw} <i>{tp}</i></h3><p>{td}</p><p class="sgsrc"><a href="{tu}"{X}>{tn}</a> · <a href="{tg}">{"Glossary" if lang=="en" else "Glosario"} →</a></p></div>'
            f'<div class="sgprac"><span class="kicker">{u["practice"]}</span><h3>{ph}</h3><p>{pd}</p><p class="sgr"><span>{u["roots"]}</span> {pr}</p><a href="{pu}">{"See all the practices" if lang=="en" else "Ver todas las prácticas"} →</a></div>'
            f'</div>\n'
            f'    <p class="src">{u["foot"]}</p>\n'
            + (f'    <div class="sgarch"><h2>{u["archive"]}</h2><ul>' + ''.join(f'<li><a href="{"" if lang=="en" else "es-"}ai-brief-{x["id"]}.html">{x[lang]["month"]}</a></li>' for x in ISSUES) + '</ul></div>\n')
            + '  </div>\n</section>')

CSS = r"""
/* AI Signal */
.signal h1{font:400 clamp(44px,6vw,72px)/1 var(--serif);margin:4px 0 10px}
.sghead{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px;border-bottom:3px solid var(--coral);padding-bottom:22px;margin-bottom:26px}
.sghead p{margin:0;max-width:56ch;color:var(--soft)}
.sgbtns{display:flex;flex-wrap:wrap;gap:10px}
.sgglance h2,.sgarch h2{font:700 13px/1 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--coral);margin:0 0 12px}
.sgglance ol{list-style:none;margin:0 0 30px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.sgglance li{display:flex;gap:10px;font-weight:600;line-height:1.35}
.sgglance .n{font:400 30px/1 var(--serif);color:var(--coral)}
.sggrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 44px}
.sgitem{border-top:1px solid var(--line);padding:20px 0 22px}
.sgitem h3{font:400 clamp(24px,2.3vw,29px)/1.15 var(--serif);margin:4px 0 8px}
.sgitem p{margin:0 0 10px;font-size:17px}
.sgtry{background:var(--mist);border-radius:12px;padding:12px 16px 13px;margin:12px 0 10px}
.sgtry span{display:block;font:700 11.5px/1 var(--sans);letter-spacing:.09em;text-transform:uppercase;color:var(--coral);margin-bottom:6px}
.sgtry p{margin:0 0 6px!important;font-size:16.5px}
.sgtry a{font-weight:600;font-size:15px;color:var(--blue);text-decoration:none}
.sgtry a:hover{text-decoration:underline}
.sgsrc{font-size:13px!important;color:var(--soft);margin:0!important}
.sgsrc a{color:inherit;text-decoration:none;border-bottom:1px solid var(--line)}
.sgextra{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:26px 0 22px}
.sgextra>div{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px}
.sgstat{background:var(--navy)!important;color:#fff;border-color:var(--navy)!important}
.sgstat .kicker{color:#f2a48c}
.sgstat b{display:block;font:400 clamp(44px,5vw,60px)/1 var(--serif);margin:8px 0}
.sgstat p{color:#dbe2ec;font-size:15.5px;margin:0 0 8px}
.sgstat .sgsrc a{color:#dbe2ec}
.sgterm h3,.sgprac h3{font:400 28px/1.1 var(--serif);margin:6px 0 8px}
.sgterm i{font:italic 15px var(--sans);color:var(--soft)}
.sgextra p{font-size:15.5px;margin:0 0 8px}
.sgr span{font-weight:700;color:var(--coral);margin-right:4px}
.sgprac>a{font-weight:700;color:var(--coral)}
.sgarch ul{list-style:none;padding:0;margin:0;display:flex;gap:16px;flex-wrap:wrap}
.sgguide{margin:18px 0 0;background:var(--navy);color:var(--on-navy);border-radius:var(--r);padding:clamp(20px,3vw,28px);display:grid;gap:6px}.sgguide .kicker{color:#f2a48c}.sgguide h3{font:400 clamp(26px,3vw,34px)/1.1 var(--serif);margin:0}.sgguide h3 a{color:#fff;text-decoration:none}.sgguide p{margin:0;color:var(--on-navy-soft);max-width:60ch}.sgguide .btn{justify-self:start;color:#fff;border-color:#fff;margin-top:6px}
.sgreads{margin:26px 0 0;background:var(--mist);border-radius:var(--r);padding:clamp(20px,3vw,30px)}
.sgreads h2{font:400 clamp(28px,3vw,36px)/1.1 var(--serif);margin:0 0 4px}
.sgrp{margin:0 0 16px;color:var(--soft)}
.sgrgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.sgrgrid h3{font:400 22px/1.2 var(--serif);margin:4px 0 4px}
.sgrgrid h3 a{color:var(--ink);text-decoration:none}.sgrgrid h3 a:hover{text-decoration:underline}
.sgby{font-size:14px!important;color:var(--soft);margin:0 0 6px!important}
.sgrgrid p{margin:0;font-size:16px}
@media(max-width:860px){.sgrgrid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:860px){.sggrid,.sgextra,.sgglance ol{grid-template-columns:minmax(0,1fr)}}
@media print{.top,footer,.sgbtns,.sgarch,.skip,.skip-link{display:none!important}body{font-size:11.5px;line-height:1.4}.signal.sec{padding:0!important}.wrap{max-width:none!important;padding:0!important}
.signal h1{font-size:40px}.sghead{padding-bottom:10px;margin-bottom:12px}.sghead p{font-size:12px}
.sgglance ol{grid-template-columns:repeat(3,1fr)!important;margin-bottom:12px}.sgglance li{font-size:12px}.sgglance .n{font-size:22px}
.sggrid{grid-template-columns:1fr 1fr!important;gap:0 24px}.sgitem{padding:9px 0 10px;break-inside:avoid}.sgitem h3{font-size:17px;margin:2px 0 4px}.sgitem p{font-size:11.5px;margin:0 0 5px}.sgsrc{font-size:9.5px!important}
.sgextra{grid-template-columns:repeat(3,1fr)!important;gap:10px;margin:12px 0 8px;break-inside:avoid}.sgextra>div{padding:12px}.sgextra p{font-size:11px}.sgstat b{font-size:34px;margin:4px 0}.sgterm h3,.sgprac h3{font-size:19px}
.src{font-size:9.5px}}
"""

EXTRA_CSS = open('/home/claude/site_extra.css').read() if __import__('os').path.exists('/home/claude/site_extra.css') else ''

def build():
    for lang, tpl in (('en', 'traditions.html'), ('es', 'es-traditions.html')):
        t = open(D + tpl).read()
        mi = t.index('<main id="top">') + len('<main id="top">'); me = t.index('</main>')
        head, tail = t[:mi], t[me:]
        latest = ISSUES[0]; c = latest[lang]
        desc = c['sub']
        def page(iss, fname):
            h = re.sub(r'<title>.*?</title>', f'<title>{iss[lang]["title"]}, {iss[lang]["month"]}</title>', head, flags=re.S)
            h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), h)
            h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + f'{iss[lang]["title"]}, {iss[lang]["month"]}', h)
            h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc, quote=True), h)
            h = re.sub(r'(<link rel="canonical" href="https://humanandfaithful.ai/)[^"]*', lambda m: m.group(1) + fname, h)
            h = re.sub(r'(<meta property="og:url" content="https://humanandfaithful.ai/)[^"]*', lambda m: m.group(1) + fname, h)
            h = re.sub(r'hreflang="en" href="https://humanandfaithful.ai/[^"]*"', f'hreflang="en" href="https://humanandfaithful.ai/{fname.replace("es-","")}"', h)
            h = re.sub(r'hreflang="es" href="https://humanandfaithful.ai/[^"]*"', f'hreflang="es" href="https://humanandfaithful.ai/{"es-"+fname if not fname.startswith("es-") else fname}"', h)
            # language switch link
            other = fname[3:] if fname.startswith('es-') else 'es-' + fname
            h = re.sub(r'(<a class="lang"[^>]*href=")[^"]*', lambda m: m.group(1) + other, h)
            h = re.sub(r'href="(?:es-)?traditions\.html"(?=[^>]*hreflang)', f'href="{other}"', h)
            h = h.replace(' aria-current="page"', '')
            out = h + '\n' + issue_html(iss, lang) + '\n' + tail
            out = out.replace(' aria-current="page"', '')
            out = re.sub(r"hreflang=\"x-default\" href=\"https://humanandfaithful.ai/[^\"]*\"", "hreflang=\"x-default\" href=\"https://humanandfaithful.ai/" + fname.replace("es-","") + "\"", out)
            out = re.sub(r'(<link[^>]*hreflang="es"[^>]*href=")es-traditions\.html', lambda m: m.group(1) + ('es-' + fname if not fname.startswith('es-') else fname), out)
            out = re.sub(r'(<link[^>]*hreflang="en"[^>]*href=")traditions\.html', lambda m: m.group(1) + fname.replace('es-', ''), out)
            open(D + fname, 'w').write(out)
        pre = '' if lang == 'en' else 'es-'
        page(latest, pre + 'ai-brief.html')
        for iss in ISSUES: page(iss, f'{pre}ai-brief-{iss["id"]}.html')
    css = open(D + 'site.css').read()
    if '/* AI Signal */' in css: css = css[:css.index('\n/* AI Signal */')]  # brief CSS and site_extra.css always sit at the end
    open(D + 'site.css', 'w').write(css.rstrip() + '\n' + CSS.rstrip() + '\n/* end AI Signal */\n' + EXTRA_CSS)

if __name__ == '__main__':
    build(); print('signal ok')
