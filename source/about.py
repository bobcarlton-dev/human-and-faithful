# About section. block(lang) -> the whole <section id="about">.
X = ' target="_blank" rel="noopener"'
BEDE = f'<a href="https://stbedessantafe.org/"{X}>St. Bede’s Episcopal Church</a>'
JAMES = f'<a href="https://stjamesaustin.org/"{X}>St. James’ Episcopal Church</a>'
GH = f'<a href="https://github.com/bobcarlton-dev/human-and-faithful"{X}>GitHub</a>'
ME = f'<a href="https://bobcarlton.me"{X}>bobcarlton.me</a>'

T = {
'en': dict(slot='Photo of Bob', k='About', h='Who’s behind this',
  big='Bob Carlton has spent his career helping people use new technology well. This site gathers what he shares in talks and workshops.',
  body=['He started out building some of the first digital learning products, like early online courses, e-books and homework tools. In more than a thousand conversations with parents and teenagers, he helped families make big decisions about college and career. He also launched one of the first AI tools for young people. More than 450,000 students, parents and counselors have used it.',
        'Since ChatGPT came out in November 2022, Bob has trained thousands of people to use AI well through workshops, hackathons and keynotes. He works with founders, small businesses, large companies, college counselors, youth ministers and people of faith. He also coaches founders, parents and people at turning points in their work and life.'],
  name='Bob Carlton', role='AI trainer and coach',
  facts=[('Lives in','Santa Fe, New Mexico, and Austin, Texas'),
         ('Belongs to',f'{BEDE} in Santa Fe and {JAMES} in Austin')],
  btn='Get in touch at bobcarlton.me',
  madeh='How this site was made',
  made='Bob uses AI every day, and he used it to help build this site. AI helped him research sources, draft and edit pages, translate the Spanish version and check links. Bob chose what belongs here and checked the work before it went up, and every statistic links to its source. Use AI where it helps, keep a person responsible for what goes out, and be open about how it was made.',
  fine=[('Use and share',f'The site’s text and guides are shared under a <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener license">Creative Commons BY-NC-SA 4.0 license</a>. Copy, translate and adapt them for your group. Credit Human and Faithful, don’t sell them, and share what you make the same way. Photos, logos and quotes belong to their owners. The files are on {GH}.'),
        ('Privacy',f'No ads, tracking cookies or chatbots. Visits are counted with Cloudflare Web Analytics, which uses no cookies. The sign-up and suggestion forms keep only what you send. It’s stored privately with Cloudflare and never sold or shared. To be removed, contact Bob through {ME}.'),
        ('How facts are checked',f'Bob picks every resource and reviews every page. Facts and quotes are checked against their original sources. Faith group statements are labeled by type and dated. If you spot a mistake or a broken link, let Bob know through {ME}.')]),
'es': dict(slot='Foto de Bob', k='Acerca de', h='Quién está detrás',
  big='Bob Carlton ha dedicado su carrera a ayudar a las personas a usar bien la nueva tecnología. Este sitio reúne lo que él comparte en charlas y talleres.',
  body=['Empezó creando algunos de los primeros productos de aprendizaje digital, como los primeros cursos en línea, libros electrónicos y herramientas para tareas. En más de mil conversaciones con padres y adolescentes, ayudó a familias a tomar decisiones importantes sobre la universidad y la carrera. También lanzó una de las primeras herramientas de IA para jóvenes. Más de 450.000 estudiantes, padres y orientadores la han usado.',
        'Desde que salió ChatGPT en noviembre de 2022, Bob ha capacitado a miles de personas para usar bien la IA en talleres, hackatones y conferencias. Trabaja con emprendedores, pequeños negocios, grandes empresas, orientadores universitarios, ministros de jóvenes y personas de fe. También acompaña como coach a emprendedores, padres y personas que viven un momento de cambio en su trabajo o en su vida.'],
  name='Bob Carlton', role='Formador y coach en IA',
  facts=[('Vive en','Santa Fe, Nuevo México, y Austin, Texas'),
         ('Comunidad',f'{BEDE} en Santa Fe y {JAMES} en Austin')],
  btn='Contacto en bobcarlton.me (en inglés)',
  madeh='Cómo se hizo este sitio',
  made='Bob usa la IA todos los días, y la usó para ayudar a construir este sitio. La IA le ayudó a buscar fuentes, redactar y corregir páginas, traducir la versión en español y revisar enlaces. Bob eligió lo que forma parte del sitio y revisó el trabajo antes de publicarlo, y cada estadística enlaza a su fuente. Usa la IA donde ayuda, mantén a una persona responsable de lo que se publica y di con claridad cómo se hizo.',
  fine=[('Usar y compartir',f'Los textos y las guías del sitio se comparten bajo una <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es" target="_blank" rel="noopener license">licencia Creative Commons BY-NC-SA 4.0</a>. Cópialos, tradúcelos y adáptalos para tu grupo. Da crédito a Human and Faithful, no los vendas y comparte lo que hagas de la misma forma. Las fotos, los logos y las citas pertenecen a sus dueños. Los archivos están en {GH}.'),
        ('Privacidad',f'Sin anuncios, cookies de rastreo ni chatbots. Las visitas se cuentan con Cloudflare Web Analytics, que no usa cookies. Los formularios de suscripción y de sugerencias guardan solo lo que envías. Se guarda de forma privada con Cloudflare y nunca se vende ni se comparte. Para que te eliminen, escríbele a Bob a través de {ME}.'),
        ('Cómo se revisan los datos',f'Bob elige cada recurso y revisa cada página. Los datos y las citas se comparan con sus fuentes originales. Las declaraciones de grupos de fe se identifican por tipo y llevan fecha. Si encuentras un error o un enlace roto, avísale a Bob a través de {ME}.')]),
}

def block(lang):
    c = T[lang]
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in c['facts'])
    body = ''.join(f'<p>{p}</p>' for p in c['body'])
    fine = ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in c['fine'])
    return (f'<section class="sec" id="about" aria-labelledby="about-h">\n  <div class="wrap about">\n'
            f'    <aside class="acard"><figure class="ph" data-img="about" data-alt="Bob Carlton"><span class="slot">{c["slot"]}</span></figure>'
            f'<div class="abody"><p class="aname">{c["name"]}</p><p class="arole">{c["role"]}</p><dl>{facts}</dl>'
            f'<a class="btn ghost" href="https://bobcarlton.me"{X}>{c["btn"]}</a></div></aside>\n'
            f'    <div class="amain"><span class="kicker">{c["k"]}</span><h2 id="about-h">{c["h"]}</h2><p class="big">{c["big"]}</p>{body}'
            f'<div class="amade"><h3>{c["madeh"]}</h3><p>{c["made"]}</p></div></div>\n  </div>\n'
            f'  <div class="wrap afine">{fine}</div>\n</section>')
