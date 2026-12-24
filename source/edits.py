# Style-guide revision: (old English, new English, old Spanish, new Spanish)
D = '/home/claude/human-and-faithful/'
E = [
 ('Four questions we keep coming back to', 'Four questions to start with',
  'Cuatro preguntas a las que siempre volvemos', 'Cuatro preguntas para empezar'),
 ('Who builds it, who gains from it, and who pays for it in land, water, jobs and attention?',
  'Look at who builds these tools and who profits from them. Then look at who pays the costs in land, water, jobs and attention.',
  '¿Quién la construye, quién gana con ella y quién paga el costo en tierra, agua, empleos y atención?',
  'Fíjate en quién construye estas herramientas y quién gana con ellas. Luego fíjate en quién paga el costo en tierra, agua, empleos y atención.'),
 ('AI can write words for a prayer, but it can’t kneel beside you.', 'Prayer is a place to be honest about both.',
  'La IA puede escribir palabras para una oración, pero no puede arrodillarse a tu lado.', 'La oración es un lugar para ser honesto con las dos.'),
 ('Decide what you’ll hand to AI, what you’ll keep doing yourself, and where people need you in person.',
  'Decide what you’ll hand to AI and what you’ll keep doing yourself, especially where people need you in person.',
  'Decide qué le vas a encargar a la IA, qué seguirás haciendo tú y dónde la gente te necesita en persona.',
  'Decide qué le vas a encargar a la IA y qué seguirás haciendo tú, sobre todo donde la gente te necesita en persona.'),
 ('Many find it helpful. Many also feel uneasy about where it’s headed. If you feel both, you’re not alone.',
  'Many find it helpful, and many also feel uneasy about where it’s headed. Plenty of people feel both at once.',
  'A muchas les resulta útil. Muchas también sienten inquietud por el rumbo que lleva. Si sientes las dos cosas, no estás solo.',
  'A muchas les resulta útil, y muchas también sienten inquietud por el rumbo que lleva. Mucha gente siente las dos cosas a la vez.'),
 ('December 4–8, 2026', 'December 4 to 8, 2026', None, None),
 ('A chatbot can keep someone company, but this is work for people.',
  'A chatbot can keep someone company. Knowing and loving a person is still work for people.',
  'Un chatbot puede hacerle compañía a alguien, pero esto les toca a las personas.',
  'Un chatbot puede hacerle compañía a alguien. Conocer y amar a una persona sigue siendo tarea de personas.'),
 ('<h3>We can hand off a task, not the responsibility</h3><p>When AI acts for us, we still choose the goal, set the limits and answer for what happens.</p>',
  '<h3>We stay responsible for what AI does for us</h3><p>When AI acts for us, we still choose the goal and set the limits. We also answer for what happens.</p>',
  '<h3>Podemos delegar una tarea, no la responsabilidad</h3><p>Cuando la IA actúa por nosotros, seguimos eligiendo el objetivo, poniendo los límites y respondiendo por lo que pase.</p>',
  '<h3>Seguimos siendo responsables de lo que la IA hace por nosotros</h3><p>Cuando la IA actúa por nosotros, seguimos eligiendo el objetivo y poniendo los límites. También respondemos por lo que pase.</p>'),
 ('Time saved by AI often fills right back up.', 'And the time AI saves has a way of filling right back up.',
  'El tiempo que ahorra la IA suele llenarse enseguida.', 'Y el tiempo que ahorra la IA suele llenarse enseguida con otras cosas.'),
 ('Agents are AI that books, buys and sends email in your name. Four compared, what can go wrong and how to test one safely.',
  'Agents are AI tools that can book, buy and send email in your name. The guide compares four of them, explains what can go wrong and shows how to test one safely.',
  'Los agentes son IA que reserva, compra y envía correos en tu nombre. Cuatro comparados, qué puede salir mal y cómo probar uno con seguridad.',
  'Los agentes son herramientas de IA que pueden reservar, comprar y enviar correos en tu nombre. La guía compara cuatro, explica qué puede salir mal y muestra cómo probar uno con seguridad.'),
 ('without the work of learning. Six short reflections.', 'without the work of learning. The guide offers six short reflections.',
  'sin el trabajo de aprender. Seis reflexiones breves.', 'sin el trabajo de aprender. La guía ofrece seis reflexiones breves.'),
 ('A source you haven’t opened isn’t a source yet.', 'Don’t trust a source until you’ve opened it and seen that it says what the AI claims.',
  'Una fuente que no has abierto todavía no es una fuente.', 'No confíes en una fuente hasta abrirla y comprobar que dice lo que la IA afirma.'),
 ('How much time it saves you. Then spend that time at your neighbor’s door.', 'How much time it saved you. Use that time for the visit.',
  'Cuánto tiempo te ahorra. Luego dedica ese tiempo a tocar la puerta de tu vecino.', 'Cuánto tiempo te ahorró. Usa ese tiempo para la visita.'),
 ('<h2 id="faq-h">Short, honest answers</h2></div><p>To the questions people ask most. Tap one to open it.</p>',
  '<h2 id="faq-h">Questions people often ask</h2></div><p>Tap a question to open it.</p>',
  '<h2 id="faq-h">Respuestas breves y honestas</h2></div><p>A lo que más pregunta la gente. Toca una pregunta para abrirla.</p>',
  '<h2 id="faq-h">Lo que la gente suele preguntar</h2></div><p>Toca una pregunta para abrirla.</p>'),
 ('articles we keep returning to.', 'articles we recommend.', 'artículos a los que siempre volvemos.', 'artículos que recomendamos.'),
 ('Know something that belongs here? Want to hear when new guides are added?',
  'If you know of something that belongs here, send it along. You can also sign up to hear when new guides are added.',
  '¿Conoces algo que debería estar aquí? ¿Quieres saber cuándo agregamos guías nuevas?',
  'Si conoces algo que debería estar aquí, mándanoslo. También puedes inscribirte para saber cuándo agregamos guías nuevas.'),
 # data files
 ('Many kids use AI for homework, games and chat, sometimes before the adults around them have tried it. Start here.',
  'Many kids already use AI for homework, games and chat. These steps help you learn what they’re using and talk with them about it.',
  'Muchos niños usan la IA para tareas, juegos y conversar, a veces antes que los adultos que los rodean. Empieza aquí.',
  'Muchos niños ya usan la IA para tareas, juegos y conversar. Estos pasos te ayudan a conocer lo que usan y a hablar con ellos sobre eso.'),
 ('Your congregation is already using AI. These will help you lead the conversation and set wise limits.',
  'Chances are some of your members already use AI. These steps help you start the conversation and agree on sensible limits.',
  'Tu congregación ya usa la IA. Estos recursos te ayudarán a guiar la conversación y a poner límites sabios.',
  'Es muy probable que algunos de tus miembros ya usen la IA. Estos pasos te ayudan a abrir la conversación y a acordar límites sensatos.'),
 ('When someone you love spends hours with an AI companion, your presence matters more than any argument.',
  'When someone you love spends hours with an AI companion, showing up for them usually helps more than arguing about it.',
  'Cuando alguien que amas pasa horas con un compañero de IA, tu presencia importa más que cualquier argumento.',
  'Cuando alguien que amas pasa horas con un compañero de IA, acompañarlo suele ayudar más que discutir con él.'),
 ('Notice which ones are clear, careful and honest about what they don’t know.', 'Notice which ones admit what they don’t know.',
  'Fíjate cuáles son claros, cuidadosos y honestos sobre lo que no saben.', 'Fíjate cuáles admiten lo que no saben.'),
 ('Use AI to get unstuck, not to replace your own ideas, stories and words.', 'Use AI when you’re stuck. The ideas, stories and words should still be yours.',
  'Usa la IA para destrabarte, no para reemplazar tus ideas, tus historias y tus palabras.', 'Usa la IA cuando te trabes. Las ideas, las historias y las palabras deben seguir siendo tuyas.'),
 ('Helpful, and worth knowing what it keeps.', 'It can be helpful, and it’s worth knowing what it keeps.', None, None),
 ('protecting human dignity in an age of AI', 'protecting human dignity as AI spreads',
  'proteger la dignidad humana en la era de la IA', 'proteger la dignidad humana a medida que se extiende la IA'),
]
EN = [D+'index.src.html', D+'data-en.js', '/home/claude/mk_es.py']
ES = ['/home/claude/mk_es.py', '/home/claude/es.old.html', D+'data-es.js']
txt = {f: open(f).read() for f in set(EN + ES)}
for oe, ne, os_, ns in E:
    n = 0
    for f in EN:
        n += txt[f].count(oe); txt[f] = txt[f].replace(oe, ne)
    if n == 0: print('EN MISSING', oe[:60])
    if os_:
        m = 0
        for f in ES:
            m += txt[f].count(os_); txt[f] = txt[f].replace(os_, ns)
        if m == 0: print('ES MISSING', os_[:60])
for f, t in txt.items(): open(f, 'w').write(t)
print('done')
