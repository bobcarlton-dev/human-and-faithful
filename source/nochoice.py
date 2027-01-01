# "When you didn't choose the AI" section. block(lang) -> one section (id="nochoice").
PEW = 'https://www.pewresearch.org/science/2025/09/17/ai-in-americans-lives-awareness-experiences-and-attitudes/'
BAL = 'https://stateline.org/2026/11/04/voters-across-the-country-reject-data-centers'
GOO = 'https://www.edweek.org/technology/schools-win-google-lets-districts-disable-ai-without-losing-search/2026/12'
FTC_EN, FTC_ES = 'https://reportfraud.ftc.gov/', 'https://reportefraude.ftc.gov/'
CFPB_EN, CFPB_ES = 'https://www.consumerfinance.gov/complaint/', 'https://www.consumerfinance.gov/es/enviar-una-queja/'
HHS = 'https://www.hhs.gov/hipaa/filing-a-complaint/index.html'
IC3 = 'https://www.ic3.gov/'
LAW = 'https://www.lawhelp.org/'

T = {
'en': dict(k='Your say', h='When you didn’t choose the AI',
  p=f'More and more, AI shapes decisions about you, such as a job application, a loan or a bill, and it picks much of what shows up in your feeds and search results. You may not get a say in whether it’s used. You can still ask questions, reach a person and act with others. About six in ten Americans say they want <a href="{PEW}">more control</a> over how AI is used in their lives.',
  items=[
   ('Ask if AI was part of it', 'If a decision surprised you, ask three things. Was AI or an automated system used? What information about me did it use? How can I check it or fix a mistake?'),
   ('Ask for a person', 'Ask to talk with a person, and ask in writing if you can. Write down names, dates and what you were told. Many companies have a way to appeal, but you often have to ask for it.'),
   ('At work', 'If your workplace brings in AI tools, ask what they do, what they track and who sees the results. Ask with coworkers when you can. A question from a group is harder to brush off.'),
   ('Protect your information', 'Share less with chatbots and apps. Check privacy settings and turn off what you don’t need. Keep health, money and family details out of any tool you don’t trust.'),
   ('When you’re being watched', 'Cameras, trackers and monitoring software are spreading at work, at school and in stores. You can ask what is collected, how long it’s kept and who gets to see it.'),
   ('Act with others', f'Change often starts with neighbors. In 2026 voters passed nearly all of the <a href="{BAL}">local measures</a> to limit data centers. More than 36,000 parents, teachers and advocates asked Google to let schools use search without AI. In December, <a href="{GOO}">Google agreed</a>.'),
  ],
  rh='Where to report a problem',
  rep=[(FTC_EN,'Federal Trade Commission','Scams and unfair business practices'),
       (CFPB_EN,'Consumer Financial Protection Bureau','Banks, loans, credit and debt collectors'),
       (HHS,'HHS Office for Civil Rights','Health privacy'),
       (IC3,'FBI Internet Crime Complaint Center','Online fraud and cybercrime')],
  note=f'This page isn’t legal advice. If a decision affects your job, housing, money or health, a legal aid office can explain your rights where you live. <a href="{LAW}">LawHelp.org</a> lists free legal aid in every state.'),
'es': dict(k='Tu voz', h='Cuando no elegiste la IA',
  p=f'Cada vez más, la IA influye en decisiones sobre ti, como una solicitud de empleo, un préstamo o una factura, y elige mucho de lo que aparece en tus redes y en tus búsquedas. Puede que no te pregunten si quieres que se use. Pero puedes hacer preguntas, hablar con una persona y actuar junto con otros. Cerca de seis de cada diez estadounidenses dicen que quieren <a href="{PEW}">más control</a> sobre cómo se usa la IA en su vida (en inglés).',
  items=[
   ('Pregunta si hubo IA', 'Si una decisión te sorprendió, pregunta tres cosas. ¿Se usó IA o un sistema automático? ¿Qué información mía usó? ¿Cómo puedo revisarla o corregir un error?'),
   ('Pide hablar con una persona', 'Pide hablar con una persona, y hazlo por escrito si puedes. Anota nombres, fechas y lo que te dijeron. Muchas empresas tienen una forma de apelar, pero a menudo hay que pedirla.'),
   ('En el trabajo', 'Si tu trabajo empieza a usar herramientas de IA, pregunta qué hacen, qué registran y quién ve los resultados. Pregunta junto con tus compañeros cuando puedas. Es más difícil ignorar una pregunta de un grupo.'),
   ('Protege tu información', 'Comparte menos con los chatbots y las aplicaciones. Revisa la configuración de privacidad y apaga lo que no necesites. No pongas datos de salud, dinero o familia en una herramienta en la que no confías.'),
   ('Cuando te vigilan', 'Las cámaras, los rastreadores y los programas de monitoreo se extienden en el trabajo, en la escuela y en las tiendas. Puedes preguntar qué se recoge, cuánto tiempo se guarda y quién lo puede ver.'),
   ('Actúa junto con otros', f'El cambio suele empezar con los vecinos. En 2026 los votantes aprobaron casi todas las <a href="{BAL}">medidas locales</a> para limitar los centros de datos. Más de 36.000 padres, maestros y defensores le pidieron a Google que las escuelas pudieran usar el buscador sin IA. En diciembre, <a href="{GOO}">Google aceptó</a>.'),
  ],
  rh='Dónde reportar un problema',
  rep=[(FTC_ES,'Comisión Federal de Comercio','Estafas y prácticas comerciales injustas'),
       (CFPB_ES,'Oficina para la Protección Financiera del Consumidor','Bancos, préstamos, crédito y cobradores de deudas'),
       (HHS,'Oficina de Derechos Civiles de HHS','Privacidad de la salud (en inglés)'),
       (IC3,'Centro de Denuncias de Delitos por Internet del FBI','Fraude en línea y ciberdelitos (en inglés)')],
  note=f'Esta página no es asesoría legal. Si una decisión afecta tu trabajo, tu vivienda, tu dinero o tu salud, una oficina de ayuda legal puede explicarte tus derechos donde vives. <a href="{LAW}">LawHelp.org</a> reúne la ayuda legal gratuita de cada estado (en inglés).'),
}

def block(lang):
    c = T[lang]
    cards = ''.join(f'<article class="nc"><span class="n">{i:02d}</span><h3>{h}</h3><p>{p}</p></article>' for i, (h, p) in enumerate(c['items'], 1))
    rep = ''.join(f'<li><a href="{u}">{n}</a><span>{d}</span></li>' for u, n, d in c['rep'])
    return (f'<section class="sec" id="nochoice" aria-labelledby="nc-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{c["k"]}</span><h2 id="nc-h">{c["h"]}</h2></div><p>{c["p"]}</p></div>\n'
            f'    <div class="ncs">{cards}</div>\n'
            f'    <div class="ncrep"><h3>{c["rh"]}</h3><ul>{rep}</ul><p class="ncnote">{c["note"]}</p></div>\n  </div>\n</section>')
