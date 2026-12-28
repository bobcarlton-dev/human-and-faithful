# "Faith communities are helping shape AI" + "Try it together" on the home page. block(lang) -> <section id="shape">.
X = ' target="_blank" rel="noopener"'
ROME = 'https://www.romecall.org/'
VAT = 'https://press.vatican.va/content/salastampa/en/info/2024/07/10/240710a.html'
CEFE = 'https://cefeai.org/'
AIF = 'https://aiandfaith.org/'
CHLOE = 'https://www.chloesl.com/'
CAL = 'https://calendly.com/bob-carlton-ji5n'

T = {
'en': dict(k='Faith and the future of AI', h='Faith communities are helping shape AI',
  p='People of faith aren’t only reacting to AI. Some are helping decide how it’s built, tested and held to account.',
  items=[
   ('A pledge across traditions', f'In 2020 the Vatican’s Pontifical Academy for Life signed the <a href="{ROME}"{X}>Rome Call for AI Ethics</a> with Microsoft and IBM. In 2024, leaders of <a href="{VAT}"{X}>eleven world religions</a> added their names in Hiroshima. Signers agree that AI must not discriminate and that someone must always answer for what a machine does.'),
   ('Testing how AI treats faith', f'<a href="{CEFE}"{X}>CEFE-AI</a>, a group of universities led by BYU, built the AllFaith Benchmark. It tests whether AI leaves faith out of everyday advice or favors some faiths over others.'),
   ('A network across traditions', f'<a href="{AIF}"{X}>AI and Faith</a> brings religious scholars, ethicists and technologists from many traditions into the public conversation about AI.'),
   ('Wisdom traditions inside AI companies', f'Some AI companies now ask religious and philosophical traditions for help. At Anthropic, <a href="{CHLOE}"{X}>Chloe S. Lubinski</a> leads research and partnerships with the world’s wisdom traditions.'),
  ],
  th='Try it together',
  tp='A class, youth group or council can learn a lot by trying AI side by side. A few ways to start:',
  tl=['Ask a chatbot about a passage you know well. Then compare its answer with what your own teachers say.',
      'Ask it about a feast, fast or holy day in your tradition, and check what it gets wrong.',
      'Have it draft a prayer. Talk about what you would change, and why.',
      'Read one of the <a href="what-would-you-do.html">What would you do?</a> stories and decide where your group draws the line.'],
  tc=f'Bob leads workshops and hackathons where groups do this together. <a href="{CAL}"{X}>Schedule a time to talk</a>.'),
'es': dict(k='La fe y el futuro de la IA', h='Las comunidades de fe ayudan a dar forma a la IA',
  p='Las personas de fe no solo reaccionan ante la IA. Algunas ayudan a decidir cómo se construye, cómo se prueba y quién responde por ella.',
  items=[
   ('Un compromiso entre tradiciones', f'En 2020, la Pontificia Academia para la Vida del Vaticano firmó el <a href="{ROME}"{X}>Llamado de Roma por una ética de la IA</a> (en inglés) junto con Microsoft e IBM. En 2024, líderes de <a href="{VAT}"{X}>once religiones del mundo</a> (en inglés) se sumaron en Hiroshima. Quienes firman acuerdan que la IA no debe discriminar y que siempre alguien debe responder por lo que hace una máquina.'),
   ('Probar cómo trata la IA a la fe', f'<a href="{CEFE}"{X}>CEFE-AI</a> (en inglés), un grupo de universidades dirigido por BYU, creó el AllFaith Benchmark. Prueba si la IA deja fuera la fe en los consejos diarios o favorece a unas religiones sobre otras.'),
   ('Una red entre tradiciones', f'<a href="{AIF}"{X}>AI and Faith</a> (en inglés) reúne a estudiosos de la religión, especialistas en ética y tecnólogos de muchas tradiciones en la conversación pública sobre la IA.'),
   ('Tradiciones de sabiduría dentro de empresas de IA', f'Algunas empresas de IA ya piden ayuda a tradiciones religiosas y filosóficas. En Anthropic, <a href="{CHLOE}"{X}>Chloe S. Lubinski</a> (en inglés) dirige la investigación y las alianzas con las tradiciones de sabiduría del mundo.'),
  ],
  th='Pruébenlo juntos',
  tp='Una clase, un grupo de jóvenes o un consejo pueden aprender mucho probando la IA lado a lado. Algunas formas de empezar:',
  tl=['Pregúntenle a un chatbot sobre un pasaje que conozcan bien. Luego comparen su respuesta con lo que dicen sus propios maestros.',
      'Pregúntenle sobre una fiesta, un ayuno o un día santo de su tradición, y revisen en qué se equivoca.',
      'Pídanle que redacte una oración. Conversen sobre qué cambiarían y por qué.',
      'Lean una de las historias de <a href="es-what-would-you-do.html">¿Qué harías tú?</a> y decidan dónde pone el límite su grupo.'],
  tc=f'Bob dirige talleres y hackatones donde los grupos hacen esto juntos. <a href="{CAL}"{X}>Agenda una conversación</a>.'),
}

def block(lang):
    c = T[lang]
    cards = ''.join(f'<div class="shcard"><h3>{h}</h3><p>{p}</p></div>' for h, p in c['items'])
    tl = ''.join(f'<li>{x}</li>' for x in c['tl'])
    return (f'<section class="sec" id="shape" aria-labelledby="sh-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{c["k"]}</span><h2 id="sh-h">{c["h"]}</h2></div><p>{c["p"]}</p></div>\n'
            f'    <div class="shgrid">{cards}</div>\n'
            f'    <div class="shtry"><h3>{c["th"]}</h3><p>{c["tp"]}</p><ul>{tl}</ul><p class="shc">{c["tc"]}</p></div>\n'
            '  </div>\n</section>\n\n')
