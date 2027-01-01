# About section. block(lang) -> the whole <section id="about">.
X = ' target="_blank" rel="noopener"'
BEDE = f'<a href="https://stbedessantafe.org/"{X}>St. Bede’s Episcopal Church</a>'
JAMES = f'<a href="https://stjamesaustin.org/"{X}>St. James’ Episcopal Church</a>'
GH = f'<a href="https://github.com/bobcarlton-dev/human-and-faithful"{X}>GitHub</a>'
ME = f'<a href="https://bobcarlton.me"{X}>bobcarlton.me</a>'
CAL = 'https://calendly.com/bob-carlton-ji5n'
EM = '<a href="mailto:bob@humanandfaithful.ai">bob@humanandfaithful.ai</a>'

T = {
'en': dict(slot='Photo of Bob', k='About', h='Who’s behind this',
  big='Bob Carlton helps people spot change early and use new technology well. Since ChatGPT came out in November 2022, he has run workshops, hackathons and keynotes for thousands of people and hundreds of organizations.',
  body=['He also coaches people who want to use AI well and stay human. Before that, he spent nearly three decades launching digital learning products and 10 years helping teenagers and parents through the college search. His full story is at '+ME+'.'],
  whereh='Where I’m coming from',
  agents='I build and use AI agents in my own work. In December, more than 20,000 people used one I built with Claude Code to go deeper in reflecting on their year and planning for 2027. I write guides as I go, and you can find them at <a href="https://www.bobcarlton.me/guides/">bobcarlton.me/guides</a>.',
  built='I wrote and built this site myself. I used Claude Opus 5.5, an AI model made by Anthropic, to help me research, translate and check it. Some of these ideas came up while I was talking with AI, and I can’t always say where mine end.',
  where='In January 2023, I started urging faith leaders of every background to join the conversation about what it means to be human and faithful with AI. I’m a pew sitter in two Christian communities, and I’ve failed at meditation for more than 40 years. I don’t work for a church or for any of the companies that make AI tools. For two and a half years I’ve tracked how Gen Z and Gen Alpha live with AI, and how different that is from older generations. I helped both of my adult daughters learn to use AI responsibly in their work. It has served them well, even as their worries about AI have grown over the last two years.',
  name='Bob Carlton', role='AI trainer and coach',
  facts=[('Lives in','Santa Fe, New Mexico, and Austin, Texas'),
         ('Is a member of',f'{BEDE} in Santa Fe and {JAMES} in Austin')],
  btn='Schedule a time to talk', btn2='bob@humanandfaithful.ai',
  madeh='How this site was made',
  made='Bob built and wrote this site from scratch, using AI to help research, translate and check it. He chose what belongs here and reviewed every page before it went up. Every statistic links to its source.',
  key=dict(k='Keynote slides · 27 slides · December 2026', h='Human and Faithful in an Age of AI', p='How do we stay human and faithful when AI is in our phones, our schools and our work? In this talk, Bob helps a room look honestly at what AI is changing, ask what matters most and choose how they want to live. It works as a keynote or a hands-on session, and Bob has trained thousands of people on AI since 2022.', b='Download the slides (PDF)', b2='Invite Bob to speak', alt='First slide of the keynote, Human and Faithful in an Age of AI'),
  audio=dict(k='Audio overview · 41 min', h='Reclaiming Human Agency From AI',
    p='What will it mean to be human and faithful in an age of AI in 2027? Made with Google NotebookLM, this audio overview explores how we can hold on to our humanity, make wise choices and care for one another. It also asks what part our faith and our communities can play. Listen on a walk, or share it with your group before you meet.'),
  fine=[('Use and share',f'The site’s text and guides are shared under a <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener license">Creative Commons BY-NC-SA 4.0 license</a>. Copy, translate and adapt them for your group. Credit Human and Faithful, don’t sell them, and share what you make the same way. Photos, logos and quotes belong to their owners. The files are on {GH}.'),
        ('Privacy',f'No ads, tracking cookies or chatbots. Visits are counted with Cloudflare Web Analytics, which uses no cookies. The sign-up and suggestion forms keep only what you send. It’s kept in a private Google Sheet in Bob’s account and never sold or shared. Welcome emails come from Bob’s Gmail. To stop getting emails, reply to any of them, or email Bob at {EM}.'),
        ('How facts are checked',f'Bob picks every resource and reviews every page. Facts and quotes are checked against their original sources. Faith group statements are labeled by type and dated. If you spot a mistake or a broken link, email Bob at {EM}.')]),
'es': dict(slot='Foto de Bob', k='Acerca de', h='Quién está detrás',
  big='Bob Carlton ayuda a las personas a ver venir el cambio y a usar bien la nueva tecnología. Desde que salió ChatGPT en noviembre de 2022, ha dado talleres, hackatones y conferencias para miles de personas y cientos de organizaciones.',
  body=['También acompaña como coach a personas que quieren usar bien la IA sin dejar de ser humanas. Antes, pasó casi tres décadas lanzando productos de aprendizaje digital y 10 años acompañando a adolescentes y padres en la búsqueda de universidad. Su historia completa está en '+ME+'.'],
  whereh='De dónde vengo',
  agents='Construyo y uso agentes de IA en mi propio trabajo. En diciembre, más de 20.000 personas usaron uno que creé con Claude Code para reflexionar a fondo sobre su año y planear el 2027. Escribo guías sobre la marcha, y puedes encontrarlas en <a href="https://www.bobcarlton.me/guides/">bobcarlton.me/guides</a> (en inglés).',
  built='Escribí y construí este sitio yo mismo. Usé Claude Opus 5.5, un modelo de IA de Anthropic, para ayudarme a investigar, traducir y revisarlo. Algunas de estas ideas surgieron mientras hablaba con la IA, y no siempre puedo decir dónde terminan las mías.',
  where='En enero de 2023 empecé a animar a líderes de fe de todas las tradiciones a unirse a la conversación sobre lo que significa ser humanos y fieles con la IA. Soy feligrés de dos comunidades cristianas, y llevo más de 40 años fracasando en la meditación. No trabajo para ninguna iglesia ni para ninguna de las empresas que crean herramientas de IA. Desde hace dos años y medio sigo cómo la generación Z y la generación Alfa viven con la IA, y lo distinto que es de las generaciones mayores. Ayudé a mis dos hijas adultas a aprender a usar la IA con responsabilidad en su trabajo. Les ha servido mucho, aunque sus preocupaciones sobre la IA han crecido en los últimos dos años.',
  name='Bob Carlton', role='Formador y coach en IA',
  facts=[('Vive en','Santa Fe, Nuevo México, y Austin, Texas'),
         ('Es miembro de',f'{BEDE} en Santa Fe y {JAMES} en Austin')],
  btn='Agenda una conversación', btn2='bob@humanandfaithful.ai',
  madeh='Cómo se hizo este sitio',
  made='Bob creó y escribió este sitio desde cero, con ayuda de la IA para investigar, traducir y revisarlo. Él eligió qué incluir y revisó cada página antes de publicarla. Cada estadística enlaza a su fuente.',
  key=dict(k='Diapositivas · 27 diapositivas · diciembre de 2026 · en inglés', h='Human and Faithful in an Age of AI', p='¿Cómo seguimos siendo humanos y fieles cuando la IA está en nuestros teléfonos, nuestras escuelas y nuestro trabajo? En esta charla, Bob ayuda a un grupo a mirar con honestidad lo que la IA está cambiando, preguntarse qué importa más y elegir cómo quiere vivir. Funciona como conferencia principal o como taller práctico, y Bob ha capacitado en IA a miles de personas desde 2022.', b2='Invita a Bob a tu grupo', b='Descarga las diapositivas (PDF)', alt='Primera diapositiva de la charla, Human and Faithful in an Age of AI'),
  audio=dict(k='Resumen en audio · 41 min · en inglés', h='Reclaiming Human Agency From AI',
    p='¿Qué significará ser humanos y fieles en la era de la IA en 2027? Creado con Google NotebookLM, este resumen en audio explora cómo conservar nuestra humanidad, tomar decisiones sabias y cuidarnos unos a otros. También pregunta qué papel pueden tener nuestra fe y nuestras comunidades. Escúchalo en una caminata o compártelo con tu grupo antes de reunirse.'),
  fine=[('Usar y compartir',f'Los textos y las guías del sitio se comparten bajo una <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es" target="_blank" rel="noopener license">licencia Creative Commons BY-NC-SA 4.0</a>. Cópialos, tradúcelos y adáptalos para tu grupo. Da crédito a Human and Faithful, no los vendas y comparte lo que hagas de la misma forma. Las fotos, los logos y las citas pertenecen a sus dueños. Los archivos están en {GH}.'),
        ('Privacidad',f'Sin anuncios, cookies de rastreo ni chatbots. Las visitas se cuentan con Cloudflare Web Analytics, que no usa cookies. Los formularios de suscripción y de sugerencias guardan solo lo que envías. Se guarda en una hoja de Google privada en la cuenta de Bob y nunca se vende ni se comparte. Los correos de bienvenida salen del Gmail de Bob. Para dejar de recibir correos, responde a cualquiera de ellos o escríbele a Bob a {EM}.'),
        ('Cómo se revisan los datos',f'Bob elige cada recurso y revisa cada página. Los datos y las citas se comparan con sus fuentes originales. Las declaraciones de grupos de fe se identifican por tipo y llevan fecha. Si encuentras un error o un enlace roto, escríbele a Bob a {EM}.')]),
}

def block(lang):
    c = T[lang]
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in c['facts'])
    body = ''.join(f'<p>{p}</p>' for p in c['body'])
    fine = ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in c['fine'])
    return (f'<section class="sec" id="about" aria-labelledby="about-h">\n  <div class="wrap about">\n'
            f'    <figure class="ph aphoto" data-img="about" data-alt="Bob Carlton"><span class="slot">{c["slot"]}</span></figure>\n'
            f'    <div class="amain"><span class="kicker">{c["k"]}</span><h2 id="about-h">{c["h"]}</h2><p class="big">{c["big"]}</p>{body}<h3 class="amade">{c["whereh"]}</h3><p>{c["where"]}</p><p>{c["agents"]}</p><p>{c["built"]}</p>'
            f'</div>\n    <div class="ameta"><dl>{facts}</dl><a class="amore" href="mailto:bob@humanandfaithful.ai">{c["btn2"]}</a></div>\n  </div>\n'
            f'  <div class="wrap amedia"><div class="akey"><a class="akey-img" href="files/Human-and-Faithful-keynote-December-2026.pdf?v=20261230b" download><img src="images/keynote.jpg" alt="{c["key"]["alt"]}" width="1200" height="675" loading="lazy"></a>'
            f'<div class="akey-t"><p class="aaudio-k">{c["key"]["k"]}</p><h3>{c["key"]["h"]}</h3><p>{c["key"]["p"]}</p><a class="btn" href="files/Human-and-Faithful-keynote-December-2026.pdf?v=20261230b" download>{c["key"]["b"]}</a> <a class="btn ghost" href="https://calendly.com/bob-carlton-ji5n" target="_blank" rel="noopener">{c["key"]["b2"]}</a></div></div>'
            f'<div class="aaudio" id="aaudio" hidden><figure class="ph aimg"><img src="images/audio.jpg" alt="" loading="lazy" width="1200" height="675"><figcaption>{"Foto" if lang=="es" else "Photo"}: Jehyun Sung / <a href="https://unsplash.com/photos/6U5AEmQIajg?utm_source=human_and_faithful&utm_medium=referral" target="_blank" rel="noopener">Unsplash</a></figcaption></figure><div class="aaudio-t"><p class="aaudio-k">{c["audio"]["k"]}</p><h3>{c["audio"]["h"]}</h3><p>{c["audio"]["p"]}</p></div>'
            f'<div class="aaudio-p"><audio controls controlslist="nodownload noplaybackrate" preload="none" src="reclaiming-human-agency.m4a"></audio></div></div></div>\n'
            '</section>')
