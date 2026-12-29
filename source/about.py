# About section. block(lang) -> the whole <section id="about">.
X = ' target="_blank" rel="noopener"'
BEDE = f'<a href="https://stbedessantafe.org/"{X}>St. Bede’s Episcopal Church</a>'
JAMES = f'<a href="https://stjamesaustin.org/"{X}>St. James’ Episcopal Church</a>'
GH = f'<a href="https://github.com/bobcarlton-dev/human-and-faithful"{X}>GitHub</a>'
ME = f'<a href="https://bobcarlton.me"{X}>bobcarlton.me</a>'
CAL = 'https://calendly.com/bob-carlton-ji5n'

T = {
'en': dict(slot='Photo of Bob', k='About', h='Who’s behind this',
  big='Bob Carlton helps people spot change early and use new technology well. Since ChatGPT came out in November 2022, he has trained thousands of people and hundreds of organizations to use AI through workshops, hackathons and keynotes.',
  body=['He also coaches people who want to use AI well and stay human. Along with the how-to, they talk about what to hand to AI, what to keep and who they want to become.', 'For nearly three decades, Bob has launched new ideas, starting with some of the first digital learning products. He has been part of five successful exits, in different roles and industries. Over the last 10 years, he helped thousands of teenagers and parents through the college search. He also built one of the first AI tools for teenagers, which helps them find what they love and turn it into real activities. More than 500,000 teens, parents and counselors have used it.', 'This site gathers what he shares in talks and workshops. If your congregation, school or team wants to work through these questions together, Bob would be glad to help.'],
  name='Bob Carlton', role='AI trainer and coach',
  facts=[('Lives in','Santa Fe, New Mexico, and Austin, Texas'),
         ('Is a member of',f'{BEDE} in Santa Fe and {JAMES} in Austin')],
  btn='Schedule a time to talk', btn2='Or get in touch at bobcarlton.me',
  madeh='How this site was made',
  made='Bob uses AI every day, and he used it to help build this site. AI helped him research sources, draft and edit pages, translate the Spanish version and check links. Bob chose what belongs here and checked the work before it went up, and every statistic links to its source.',
  key=dict(k='Keynote slides · 27 slides · December 2026', h='Human and Faithful in an Age of AI', p='Bob gives this talk as a keynote or a hands-on session for congregations, schools and teams. People learn four steps for living with AI, which are look, ask, pray and go another way. They talk through a story at their tables and close in prayer. Since 2022, Bob has trained thousands of people on AI, from youth ministers to college counselors.', b='Download the slides (PDF)', b2='Invite Bob to speak', alt='First slide of the keynote, Human and Faithful in an Age of AI'),
  audio=dict(k='Audio overview · 41 min', h='Reclaiming Human Agency From AI',
    p='What will it mean to be human and faithful in an age of AI in 2027? Made with Gemini NotebookLM, this audio overview explores how we can hold on to our humanity, make wise choices and care for one another. It also asks what part our faith and our communities can play. Listen on a walk, or share it with your group before you meet.'),
  fine=[('Use and share',f'The site’s text and guides are shared under a <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener license">Creative Commons BY-NC-SA 4.0 license</a>. Copy, translate and adapt them for your group. Credit Human and Faithful, don’t sell them, and share what you make the same way. Photos, logos and quotes belong to their owners. The files are on {GH}.'),
        ('Privacy',f'No ads, tracking cookies or chatbots. Visits are counted with Cloudflare Web Analytics, which uses no cookies. The sign-up and suggestion forms keep only what you send. It’s kept in a private Google Sheet in Bob’s account and never sold or shared. Welcome emails come from Bob’s Gmail. To stop getting emails, reply to any of them, or contact Bob through {ME}.'),
        ('How facts are checked',f'Bob picks every resource and reviews every page. Facts and quotes are checked against their original sources. Faith group statements are labeled by type and dated. If you spot a mistake or a broken link, let Bob know through {ME}.')]),
'es': dict(slot='Foto de Bob', k='Acerca de', h='Quién está detrás',
  big='Bob Carlton ayuda a las personas a ver venir el cambio y a usar bien la nueva tecnología. Desde que salió ChatGPT en noviembre de 2022, ha capacitado a miles de personas y cientos de organizaciones para usar la IA en talleres, hackatones y conferencias.',
  body=['También acompaña como coach a personas que quieren usar bien la IA sin dejar de ser humanas. Además de aprender a usarla, conversan sobre qué dejarle a la IA, qué conservar y quiénes quieren llegar a ser.', 'Durante casi tres décadas, Bob ha lanzado ideas nuevas, empezando por algunos de los primeros productos de aprendizaje digital. Ha participado en cinco ventas exitosas de empresas, en distintos roles e industrias. En los últimos 10 años ayudó a miles de adolescentes y padres en la búsqueda de universidad. También creó una de las primeras herramientas de IA para adolescentes, que les ayuda a descubrir lo que les apasiona y convertirlo en actividades reales. Más de 500.000 adolescentes, padres y orientadores la han usado.', 'Este sitio reúne lo que él comparte en charlas y talleres. Si tu congregación, escuela o equipo quiere trabajar estas preguntas en grupo, Bob con gusto puede ayudar.'],
  name='Bob Carlton', role='Formador y coach en IA',
  facts=[('Vive en','Santa Fe, Nuevo México, y Austin, Texas'),
         ('Es miembro de',f'{BEDE} en Santa Fe y {JAMES} en Austin')],
  btn='Agenda una conversación', btn2='O escríbele en bobcarlton.me',
  madeh='Cómo se hizo este sitio',
  made='Bob usa la IA todos los días, y la usó para ayudar a construir este sitio. La IA le ayudó a buscar fuentes, redactar y corregir páginas, traducir la versión en español y revisar enlaces. Bob eligió lo que forma parte del sitio y revisó el trabajo antes de publicarlo, y cada estadística enlaza a su fuente.',
  key=dict(k='Diapositivas · 27 diapositivas · diciembre de 2026 · en inglés', h='Human and Faithful in an Age of AI', p='Bob da esta charla como conferencia principal o como taller práctico para congregaciones, escuelas y equipos. Las personas aprenden cuatro pasos para vivir con la IA, que son mirar, preguntar, orar e ir por otro camino. Conversan sobre una historia en sus mesas y terminan con una oración. Desde 2022, Bob ha capacitado en IA a miles de personas, desde líderes juveniles hasta orientadores universitarios.', b2='Invita a Bob a tu grupo', b='Descarga las diapositivas (PDF)', alt='Primera diapositiva de la charla, Human and Faithful in an Age of AI'),
  audio=dict(k='Resumen en audio · 41 min · en inglés', h='Reclaiming Human Agency From AI',
    p='¿Qué significará ser humanos y fieles en la era de la IA en 2027? Creado con Gemini NotebookLM, este resumen en audio explora cómo conservar nuestra humanidad, tomar decisiones sabias y cuidarnos unos a otros. También pregunta qué papel pueden tener nuestra fe y nuestras comunidades. Escúchalo en una caminata o compártelo con tu grupo antes de reunirse.'),
  fine=[('Usar y compartir',f'Los textos y las guías del sitio se comparten bajo una <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es" target="_blank" rel="noopener license">licencia Creative Commons BY-NC-SA 4.0</a>. Cópialos, tradúcelos y adáptalos para tu grupo. Da crédito a Human and Faithful, no los vendas y comparte lo que hagas de la misma forma. Las fotos, los logos y las citas pertenecen a sus dueños. Los archivos están en {GH}.'),
        ('Privacidad',f'Sin anuncios, cookies de rastreo ni chatbots. Las visitas se cuentan con Cloudflare Web Analytics, que no usa cookies. Los formularios de suscripción y de sugerencias guardan solo lo que envías. Se guarda en una hoja de Google privada en la cuenta de Bob y nunca se vende ni se comparte. Los correos de bienvenida salen del Gmail de Bob. Para dejar de recibir correos, responde a cualquiera de ellos o escríbele a Bob a través de {ME}.'),
        ('Cómo se revisan los datos',f'Bob elige cada recurso y revisa cada página. Los datos y las citas se comparan con sus fuentes originales. Las declaraciones de grupos de fe se identifican por tipo y llevan fecha. Si encuentras un error o un enlace roto, avísale a Bob a través de {ME}.')]),
}

def block(lang):
    c = T[lang]
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in c['facts'])
    body = ''.join(f'<p>{p}</p>' for p in c['body'])
    fine = ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in c['fine'])
    return (f'<section class="sec" id="about" aria-labelledby="about-h">\n  <div class="wrap about">\n'
            f'    <figure class="ph aphoto" data-img="about" data-alt="Bob Carlton"><span class="slot">{c["slot"]}</span></figure>\n'
            f'    <div class="amain"><span class="kicker">{c["k"]}</span><h2 id="about-h">{c["h"]}</h2><p class="big">{c["big"]}</p>{body}'
            f'</div>\n    <div class="ameta"><dl>{facts}</dl><a class="btn" href="{CAL}"{X}>{c["btn"]}</a><a class="amore" href="https://bobcarlton.me"{X}>{c["btn2"]}</a></div>\n  </div>\n'
            f'  <div class="wrap amedia"><div class="akey"><a class="akey-img" href="files/Human-and-Faithful-keynote-December-2026.pdf" download><img src="images/keynote.jpg" alt="{c["key"]["alt"]}" width="1200" height="675" loading="lazy"></a>'
            f'<div class="akey-t"><p class="aaudio-k">{c["key"]["k"]}</p><h3>{c["key"]["h"]}</h3><p>{c["key"]["p"]}</p><a class="btn" href="files/Human-and-Faithful-keynote-December-2026.pdf" download>{c["key"]["b"]}</a> <a class="btn ghost" href="https://calendly.com/bob-carlton-ji5n" target="_blank" rel="noopener">{c["key"]["b2"]}</a></div></div>'
            f'<div class="aaudio" id="aaudio" hidden><figure class="ph aimg"><img src="images/audio.jpg" alt="" loading="lazy" width="1200" height="675"><figcaption>{"Foto" if lang=="es" else "Photo"}: Jehyun Sung / <a href="https://unsplash.com/photos/6U5AEmQIajg?utm_source=human_and_faithful&utm_medium=referral" target="_blank" rel="noopener">Unsplash</a></figcaption></figure><div class="aaudio-t"><p class="aaudio-k">{c["audio"]["k"]}</p><h3>{c["audio"]["h"]}</h3><p>{c["audio"]["p"]}</p></div>'
            f'<div class="aaudio-p"><audio controls controlslist="nodownload noplaybackrate" preload="none" src="reclaiming-human-agency.m4a"></audio></div></div></div>\n'
            f'  <div class="wrap afine">{fine}</div>\n</section>')
