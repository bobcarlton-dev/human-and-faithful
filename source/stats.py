# Integrate the faith and AI usage statistics, with sources. (old_en, new_en, old_es, new_es)
PRRI = 'https://prri.org/spotlight/faith-in-age-of-ai-religous-americans/'
RJ = 'https://religionjournalism.org/chatgpt-receives-70-million-religion-related-requests-weekly-openai-finds/'
NPR = 'https://www.ipsos.com/en-us/most-americans-skeptical-turning-ai-spiritual-guidance'
LW = 'https://research.lifeway.com/wp-content/uploads/2026/04/Lifeway-Pastors-Sept-2025-AI-Report.pdf'
CTT = 'https://churchtechtoday.com/2025-state-of-ai-in-the-church-national-survey-results-are-in/'
FACCT = 'https://facctconference.org/static/docs/facct2025-206archivalpdfs/facct2025-final1335-acmpaginated.pdf'
EPI = 'https://extranet.generalconvention.org/staff/files/download/33148'
def a(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

E = [
 # Home stats band
 ('<div><b>44%</b><span>of practicing Christians use AI often in their personal lives, compared with 31% of all U.S. adults</span></div>',
  '<div><b>10%</b><span>of U.S. adults use AI every day for Bible study, prayer, spiritual guidance or other religious purposes. Among people of non-Christian faiths, it’s 20%.</span></div>',
  '<div><b>44%</b><span>de los cristianos practicantes usa la IA con frecuencia en su vida personal, frente al 31% de todos los adultos en EE. UU.</span></div>',
  '<div><b>10%</b><span>de los adultos en EE. UU. usa la IA cada día para estudiar la Biblia, orar, buscar guía espiritual u otros fines religiosos. Entre personas de otras religiones no cristianas, es el 20%.</span></div>'),
 ('<div><b>1 in 3</b><span>practicing Christians asked AI for spiritual or Bible help in the past month</span></div>',
  '<div><b>70M+</b><span>requests about faith and spirituality reach ChatGPT every week, from people around the world</span></div>',
  '<div><b>1 de 3</b><span>cristianos practicantes le pidió a la IA ayuda espiritual o bíblica en el último mes</span></div>',
  '<div><b>70M+</b><span>preguntas sobre fe y espiritualidad llegan a ChatGPT cada semana, de personas de todo el mundo</span></div>'),
 ('<div><b>34%</b><span>of practicing Christians say AI’s spiritual advice is as trustworthy as a pastor’s</span></div>',
  '<div><b>69%</b><span>of Americans who use AI say they would never turn to it for spiritual advice</span></div>',
  '<div><b>34%</b><span>de los cristianos practicantes dice que los consejos espirituales de la IA son tan confiables como los de un pastor</span></div>',
  '<div><b>69%</b><span>de los estadounidenses que usan la IA dice que nunca le pediría consejo espiritual</span></div>'),
 ('<div><b>71%</b><span>of Americans fear AI will cause a major crisis in the U.S. in 2027</span></div>',
  '<div><b>42%</b><span>of Protestant pastors are experimenting with AI or use it regularly. Another 18% are intentionally avoiding it.</span></div>',
  '<div><b>71%</b><span>de los estadounidenses teme que la IA cause una crisis grave en EE. UU. en 2027</span></div>',
  '<div><b>42%</b><span>de los pastores protestantes está experimentando con la IA o la usa con regularidad. Otro 18% la evita a propósito.</span></div>'),
 ('<p class="src">Barna Group, 1,514 U.S. adults, November 2025. Washington Post-Ipsos, December 4 to 8, 2026.</p>',
  f'<p class="src">Sources: {a(PRRI,"PRRI")}, 5,539 U.S. adults, August to September 2026. {a(RJ,"OpenAI analysis of ChatGPT requests")}, September 2025 to September 2026, as reported by Religion Journalism. {a(NPR,"NPR/Ipsos")}, 1,011 U.S. adults, August 2026. {a(LW,"Lifeway Research")}, 1,003 Protestant pastors, September 2025.</p>',
  '<p class="src">Barna Group, 1.514 adultos en EE. UU., noviembre de 2025. Washington Post-Ipsos, 4 a 8 de diciembre de 2026.</p>',
  f'<p class="src">Fuentes: {a(PRRI,"PRRI")}, 5,539 adultos en EE. UU., agosto a septiembre de 2026. {a(RJ,"Análisis de OpenAI sobre las preguntas a ChatGPT")}, septiembre de 2025 a septiembre de 2026, según Religion Journalism. {a(NPR,"NPR/Ipsos")}, 1.011 adultos en EE. UU., agosto de 2026. {a(LW,"Lifeway Research")}, 1.003 pastores protestantes, septiembre de 2025.</p>'),
 # Convictions
 ('“must not be delegated to AI systems.”</p></li>',
  '“must not be delegated to AI systems.” In the report’s survey, 85% of Episcopal clergy and 87% of laity said using AI for personal spiritual guidance or confession is off-limits.</p></li>',
  '“no deben delegarse a sistemas de IA”.</p></li>',
  '“no deben delegarse a sistemas de IA”. En la encuesta del informe, el 85% del clero episcopal y el 87% de los laicos dijo que usar la IA para la guía espiritual personal o la confesión está fuera de lugar.</p></li>'),
 ('to the workers and neighbors who were not asked.</p></li>',
  'to the workers and neighbors who were not asked. About six in ten Episcopal clergy and laity in the same survey said they worry about how much energy AI uses.</p></li>',
  'hasta los trabajadores y vecinos a quienes nadie consultó.</p></li>',
  'hasta los trabajadores y vecinos a quienes nadie consultó. En la misma encuesta, cerca de seis de cada diez miembros del clero y laicos episcopales dijeron que les preocupa cuánta energía usa la IA.</p></li>'),
 ('Proposed guidelines, not yet adopted.</p>',
  f'Proposed guidelines, not yet adopted. Survey figures are from the {a(EPI,"report’s early 2025 survey")} of 1,168 people, nearly all from Episcopal congregations. It isn’t a national sample.</p>',
  'Orientaciones propuestas, aún no aprobadas. Citas traducidas del inglés.</p>',
  f'Orientaciones propuestas, aún no aprobadas. Citas traducidas del inglés. Las cifras vienen de la {a(EPI,"encuesta del informe")}, hecha a comienzos de 2025 a 1.168 personas, casi todas de congregaciones episcopales. No es una muestra nacional.</p>'),
 # Try AI safely, third exercise
 ('<dt>Watch for</dt><dd>For questions that matter to you, also ask a pastor or a trusted friend.</dd>',
  f'<dt>Watch for</dt><dd>For questions that matter to you, also ask a pastor or a trusted friend. In {a(FACCT,"one study")}, Muslim Americans preferred AI’s answers to religious questions over scholars’ answers 81% of the time, yet experts spotted problems the users missed.</dd>',
  '<dt>Ten cuidado</dt><dd>Para las preguntas que te importan, pregúntale también a un pastor o a un amigo de confianza.</dd>',
  f'<dt>Ten cuidado</dt><dd>Para las preguntas que te importan, pregúntale también a un pastor o a un amigo de confianza. En {a(FACCT,"un estudio")}, musulmanes estadounidenses prefirieron las respuestas de la IA a preguntas religiosas sobre las de los expertos el 81% de las veces, pero los expertos encontraron problemas que los usuarios no vieron.</dd>'),
 # FAQ
 ('If you use it, read every word, make it your own and be open about how you used it.</p>',
  f'If you use it, read every word, make it your own and be open about how you used it. Practice is split. In {a(CTT,"one 2025 survey")}, 64% of church leaders who prepare sermons used AI somewhere in the process, while 55% of Episcopal clergy and 60% of laity in {a(EPI,"another")} called AI help with sermon writing off-limits.</p>',
  'Si la usas, lee cada palabra, hazla tuya y di con claridad cómo la usaste.</p>',
  f'Si la usas, lee cada palabra, hazla tuya y di con claridad cómo la usaste. Las prácticas varían. En {a(CTT,"una encuesta de 2025")}, el 64% de los líderes de iglesia que preparan sermones usó la IA en alguna parte del proceso, mientras que en {a(EPI,"otra")} el 55% del clero episcopal y el 60% de los laicos dijo que usar la IA para escribir sermones está fuera de lugar.</p>'),
 ('It also means it can state something false with total confidence. Check anything that matters.</p>',
  f'It also means it can state something false with total confidence. Check anything that matters. Pastors agree: {a(LW,"84% of Protestant pastors")} say AI-written content should be edited on the assumption that it has errors.</p>',
  'También por eso puede decir algo falso con total seguridad. Verifica todo lo que sea importante.</p>',
  f'También por eso puede decir algo falso con total seguridad. Verifica todo lo que sea importante. Los pastores coinciden. {a(LW,"El 84% de los pastores protestantes")} dice que el contenido escrito por IA debe revisarse dando por hecho que tiene errores.</p>'),
 ('Many people do, and some find it helps them put feelings into words. It can’t know you the way people do.',
  f'Many people do, and some find it helps them put feelings into words. In an {a(NPR,"NPR/Ipsos poll")}, AI users who chose it over a person for a hard topic often said it was always available, and 23% said they didn’t want to be judged. Still, 75% of AI users trust advice from people they know more than advice from AI. It can’t know you the way people do.',
  'Mucha gente lo hace, y a algunos les ayuda a poner sus sentimientos en palabras. Pero no puede conocerte como te conocen las personas.',
  f'Mucha gente lo hace, y a algunos les ayuda a poner sus sentimientos en palabras. En una {a(NPR,"encuesta de NPR/Ipsos")}, quienes preferían la IA a una persona para un tema difícil solían decir que siempre está disponible, y el 23% dijo que no quería sentirse juzgado. Aun así, el 75% de los usuarios de IA confía más en los consejos de personas que conoce. Pero no puede conocerte como te conocen las personas.'),
 # Checklist (data files)
 ('If there is no policy yet, offer to help write one."],',
  'If there is no policy yet, offer to help write one. In one 2025 survey of 594 church leaders, only 6% had an AI policy."],',
  'Si todavía no hay normas, ofrécete a ayudar a escribirlas."],',
  'Si todavía no hay normas, ofrécete a ayudar a escribirlas. En una encuesta de 2025 a 594 líderes de iglesia, solo el 6% tenía una política sobre IA."],'),
]
if __name__ == '__main__':
    D = '/home/claude/human-and-faithful/'
    EN = [D+'index.src.html', D+'data-en.js', '/home/claude/mk_es.py']
    ES = ['/home/claude/mk_es.py', '/home/claude/es.old.html', D+'data-es.js']
    txt = {f: open(f).read() for f in set(EN+ES)}
    for oe, ne, os_, ns in E:
        n = 0
        for f in EN: n += txt[f].count(oe); txt[f] = txt[f].replace(oe, ne)
        m = 0
        for f in ES: m += txt[f].count(os_); txt[f] = txt[f].replace(os_, ns)
        if not n: print('EN MISSING', oe[:60])
        if not m: print('ES MISSING', os_[:60])
    for f, t in txt.items(): open(f, 'w').write(t)
    print('done')
