# "Faith communities are helping shape AI" + "Try it together" on the home page. block(lang) -> <section id="shape">.
X = ' target="_blank" rel="noopener"'
SAP = 'https://stopaipersonhood.org/'
CEFE = 'https://cefeai.org/'
AIF = 'https://aiandfaith.org/'
CHLOE = 'https://www.chloesl.com/'
CAL = 'https://calendly.com/bob-carlton-ji5n'

T = {
'en': dict(k='Faith and the future of AI', h='Faith communities are helping shape AI',
  p='People of faith aren’t only reacting to AI. Some are helping decide how it’s built, tested and held to account.',
  items=[
   ('A pledge across traditions', f'In December 2026, Catholic, evangelical, Muslim, Jewish and Buddhist leaders signed <a href="{SAP}"{X}>Against Personhood for AI</a>. They agree AI is a made thing and should never pose as a person.'),
   ('Testing how AI treats faith', f'<a href="{CEFE}"{X}>CEFE-AI</a>, a group of universities led by BYU, built the AllFaith Benchmark. It tests whether AI leaves faith out of everyday advice or favors some faiths over others.'),
   ('A network across traditions', f'<a href="{AIF}"{X}>AI and Faith</a> is a network of religious scholars, ethicists and technologists from many traditions. Together they bring faith into the public conversation about AI.'),
   ('Wisdom traditions inside AI companies', f'Some AI companies now ask religious and philosophical traditions for help. At Anthropic, <a href="{CHLOE}"{X}>Chloe S. Lubinski</a> leads research and partnerships with the world’s wisdom traditions.'),
  ],
  th='Try it together: a 30-minute session',
  tp='You need one phone or laptop with a free chatbot, like ChatGPT, Gemini or Claude, and a few people around a table. One person types. Everyone else watches and talks.',
  steps=[('Ask about something you know well', '10 minutes', 'Pick a story, verse or teaching your group knows by heart. Before anyone types, each person says what a good answer should include. Then type this:', '“Explain [the passage] and what it means for how I should live.”', 'Read the answer out loud and compare it with what your group said. What did it get right? What did it miss, flatten or get wrong?'),
         ('Ask about your own tradition', '10 minutes', 'Type this:', '“How does my community celebrate [a feast, fast or holy day]?”', 'Check the answer against what your elders or teachers would say.'),
         ('Talk about it', '10 minutes', '', '', '')],
  qs=['Where would you trust this answer, and where wouldn’t you?', 'What would a person in your community have noticed that the AI didn’t?', 'Is there anything you’d never ask it?'],
  end='<b>Before you leave,</b> each person finishes the sentence “I choose…” out loud, with one way they’ll use AI this week or one thing they’ll keep for people.',
  dl='Download this session (PDF)', more='Then try a <a href="what-would-you-do.html">What would you do?</a> story together.',
  tc=f'Want help running this with your group? <a href="{CAL}"{X}>Schedule a time to talk</a>.'),
'es': dict(k='La fe y el futuro de la IA', h='Las comunidades de fe ayudan a dar forma a la IA',
  p='Las personas de fe no solo reaccionan ante la IA. Algunas ayudan a decidir cómo se construye, cómo se prueba y quién responde por ella.',
  items=[
   ('Un compromiso entre tradiciones', f'En diciembre de 2026, líderes católicos, evangélicos, musulmanes, judíos y budistas firmaron <a href="{SAP}"{X}>Against Personhood for AI</a> (en inglés). Coinciden en que la IA es algo hecho por personas y nunca debe hacerse pasar por una persona.'),
   ('Probar cómo trata la IA a la fe', f'<a href="{CEFE}"{X}>CEFE-AI</a> (en inglés), un grupo de universidades dirigido por BYU, creó el AllFaith Benchmark. Prueba si la IA deja fuera la fe en los consejos diarios o favorece a unas religiones sobre otras.'),
   ('Una red entre tradiciones', f'<a href="{AIF}"{X}>AI and Faith</a> (en inglés) es una red de estudiosos de la religión, especialistas en ética y tecnólogos de muchas tradiciones. Juntos llevan la fe a la conversación pública sobre la IA.'),
   ('Tradiciones de sabiduría dentro de empresas de IA', f'Algunas empresas de IA ya piden ayuda a tradiciones religiosas y filosóficas. En Anthropic, <a href="{CHLOE}"{X}>Chloe S. Lubinski</a> (en inglés) dirige la investigación y las alianzas con las tradiciones de sabiduría del mundo.'),
  ],
  th='Pruébenlo juntos: una sesión de 30 minutos',
  tp='Necesitan un teléfono o una computadora con un chatbot gratuito, como ChatGPT, Gemini o Claude, y unas cuantas personas alrededor de una mesa. Una persona escribe. Las demás miran y conversan.',
  steps=[('Pregunten sobre algo que conocen bien', '10 minutos', 'Elijan una historia, un versículo o una enseñanza que su grupo conozca de memoria. Antes de escribir, cada persona dice qué debería incluir una buena respuesta. Luego escriban esto:', '“Explica [el pasaje] y qué significa para cómo debo vivir.”', 'Lean la respuesta en voz alta y compárenla con lo que dijo su grupo. ¿Qué acertó? ¿Qué pasó por alto, simplificó demasiado o dijo mal?'),
         ('Pregunten sobre su propia tradición', '10 minutos', 'Escriban esto:', '“¿Cómo celebra mi comunidad [una fiesta, un ayuno o un día santo]?”', 'Comparen la respuesta con lo que dirían sus mayores o sus maestros.'),
         ('Conversen', '10 minutos', '', '', '')],
  qs=['¿Dónde confiarían en esta respuesta, y dónde no?', '¿Qué habría notado una persona de su comunidad que la IA no notó?', '¿Hay algo que nunca le preguntarían?'],
  end='<b>Antes de irse,</b> cada persona termina en voz alta la frase “Yo elijo…”, con una forma en que usará la IA esta semana o una cosa que guardará para las personas.',
  dl='Descarga esta sesión (PDF)', more='Después, prueben juntos una historia de <a href="es-what-would-you-do.html">¿Qué harías tú?</a>.',
  tc=f'¿Quieren ayuda para hacer esto con su grupo? <a href="{CAL}"{X}>Agenda una conversación</a>.'),
}

def block(lang):
    c = T[lang]
    cards = ''.join(f'<div class="shcard"><h3>{h}</h3><p>{p}</p></div>' for h, p in c['items'])
    def step(i, t):
        h, m, intro, prompt, after = t
        inner = (f'<p>{intro}</p>' if intro else '') + (f'<p class="shp">{prompt}</p>' if prompt else '') + (f'<p>{after}</p>' if after else '')
        if i == 2: inner += '<ul>' + ''.join(f'<li>{q}</li>' for q in c['qs']) + '</ul>'
        return f'<li><span class="n">{i+1}</span><div><h4>{h} <span>· {m}</span></h4>{inner}</div></li>'
    tl = ''.join(step(i, t) for i, t in enumerate(c['steps']))
    pdf = f'files/{"es-" if lang == "es" else ""}try-it-together-session.pdf'
    return (f'<section class="sec" id="shape" aria-labelledby="sh-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{c["k"]}</span><h2 id="sh-h">{c["h"]}</h2></div><p>{c["p"]}</p></div>\n'
            f'    <div class="shgrid">{cards}</div>\n'
            f'    <div class="shtry"><h3>{c["th"]}</h3><p class="shi">{c["tp"]}</p><ol class="shsteps">{tl}</ol><p class="shend">{c["end"]}</p><p class="shbtn"><a class="btn coral" href="{pdf}" download>{c["dl"]}</a></p><p class="shc">{c["more"]} {c["tc"]}</p></div>\n'
            '  </div>\n</section>\n\n')
