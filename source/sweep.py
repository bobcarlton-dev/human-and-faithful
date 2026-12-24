# Faith leaders, not church leaders; don't foreground the Episcopal Church. (old_en, new_en, old_es, new_es)
import re
EPI = 'https://extranet.generalconvention.org/staff/files/download/33148'
L = f'<a href="{EPI}" target="_blank" rel="noopener">'
E = [
 ('<p>Proposed Episcopal Church guidance says people are “to be known, loved, accompanied, and held in prayer.” A chatbot',
  '<p>Across many traditions, people are meant to be known, loved, accompanied and held in prayer. A chatbot',
  '<p>Una propuesta de orientación de la Iglesia Episcopal dice que las personas han de ser “conocidas, amadas, acompañadas y sostenidas en oración”. Un chatbot',
  '<p>En muchas tradiciones, las personas han de ser conocidas, amadas, acompañadas y sostenidas en oración. Un chatbot'),
 ('The same proposal says prayer and worship “must not be delegated to AI systems.” In the report’s survey, 85% of Episcopal clergy and 87% of laity',
  'Guidance from many traditions draws a line at handing prayer, worship and spiritual direction to a machine. In one denomination’s survey, 85% of clergy and 87% of laity',
  'La misma propuesta dice que la oración y el culto “no deben delegarse a sistemas de IA”. En la encuesta del informe, el 85% del clero episcopal y el 87% de los laicos',
  'Las orientaciones de muchas tradiciones ponen un límite: no entregarle a una máquina la oración, el culto ni la dirección espiritual. En la encuesta de una denominación, el 85% del clero y el 87% de los laicos'),
 ('About six in ten Episcopal clergy and laity in the same survey', 'About six in ten clergy and laity in the same survey',
  'cerca de seis de cada diez miembros del clero y laicos episcopales', 'cerca de seis de cada diez miembros del clero y laicos'),
 ('Report to the 82nd General Convention, AI Subcommittee, December 3, 2026. Proposed guidelines, not yet adopted.', 'Survey source:',
  'Informe a la 82.ª Convención General, Subcomité de IA, 3 de diciembre de 2026. Orientaciones propuestas, aún no aprobadas. Citas traducidas del inglés.', 'Fuente de la encuesta:'),
 (f'Survey figures are from the {L}report’s early 2025 survey</a> of 1,168 people, nearly all from Episcopal congregations.',
  f'an {L}early 2025 survey</a> of 1,168 people, nearly all from Episcopal congregations.',
  f'Las cifras vienen de la {L}encuesta del informe</a>, hecha a comienzos de 2025 a 1.168 personas',
  f'una {L}encuesta</a> hecha a comienzos de 2025 a 1.168 personas'),
 ('(your hometown or church)', '(your hometown or congregation)', '(tu pueblo o tu iglesia)', '(tu pueblo o tu congregación)'),
 ('a family or a church staff', 'a family or the staff of a faith community', 'una familia o el equipo de una iglesia', 'una familia o el equipo de una comunidad de fe'),
 ('Is it wrong for a Christian to use AI?', 'Is it wrong for a person of faith to use AI?', '¿Está mal que un cristiano use la IA?', '¿Está mal que una persona de fe use la IA?'),
 ('Many church leaders don’t think so.', 'Many faith leaders don’t think so.', 'Muchos líderes de iglesia no lo creen.', 'Muchos líderes de fe no lo creen.'),
 ('Some church guidance, like the proposed Episcopal guidelines, draws a line at handing over prayer itself.', 'Some faith guidance draws a line at handing over prayer itself.',
  'Algunas orientaciones de iglesias, como la propuesta episcopal, ponen un límite: no entregarle la oración misma.', 'Algunas orientaciones religiosas ponen un límite: no entregarle la oración misma.'),
 (f'55% of Episcopal clergy and 60% of laity in {L}another</a>', f'55% of clergy and 60% of laity in {L}a survey of one denomination</a>',
  f'en {L}otra</a> el 55% del clero episcopal', f'en {L}una encuesta de una denominación</a> el 55% del clero'),
 ('friends, family or church,', 'friends, family or faith community,', 'tus amigos, tu familia o tu iglesia,', 'tus amigos, tu familia o tu comunidad de fe,'),
 ('so you can tell a church’s official teaching from one leader’s reflection.', 'so you can tell a faith body’s official teaching from one leader’s reflection.',
  'para distinguir la enseñanza oficial de una iglesia de la reflexión de un líder.', 'para distinguir la enseñanza oficial de una comunidad de fe de la reflexión de un líder.'),
 ('magazine-style church resource hub', 'magazine-style faith resource hub', None, None),
 # data files
 ('label:"Church leaders",who:"Clergy, vestry and staff"', 'label:"Faith leaders",who:"Clergy, lay leaders and staff"',
  'label:"Líderes de iglesia",who:"Clero, junta parroquial y personal"', 'label:"Líderes de fe",who:"Clero, líderes laicos y personal"'),
 ('  ["Read the proposed Episcopal guidance","The December 2026 task force report. Guidelines begin on page 15.","https://extranet.generalconvention.org/staff/files/download/33148"],',
  '  ["See what faith traditions say","Guidance on AI from Catholic, Protestant, Jewish, Muslim, Buddhist and interfaith groups, side by side.","traditions.html"],',
  '  ["Lee la orientación episcopal propuesta","El informe del grupo de trabajo de diciembre de 2026. Las orientaciones empiezan en la página 15 (en inglés).","https://extranet.generalconvention.org/staff/files/download/33148"],',
  '  ["Mira qué dicen las tradiciones de fe","Orientaciones sobre la IA de grupos católicos, protestantes, judíos, musulmanes, budistas e interreligiosos, lado a lado.","es-traditions.html"],'),
 ('Do it with your staff or vestry.', 'Do it with your staff or board.', 'Háganla con su equipo o junta parroquial.', 'Háganla con su equipo o su junta.'),
 ('For church work, use accounts and tools your church has approved, not a personal app.', 'For work in your faith community, use accounts and tools it has approved, not a personal app.',
  'Para el trabajo de la iglesia, usa cuentas y herramientas que tu iglesia haya aprobado, no una aplicación personal.', 'Para el trabajo de tu comunidad de fe, usa cuentas y herramientas que ella haya aprobado, no una aplicación personal.'),
 ('If your church uses AI', 'If your congregation uses AI', 'Si tu iglesia usa la IA', 'Si tu congregación usa la IA'),
 ('Find out what your church, diocese or workplace says', 'Find out what your congregation, denomination or workplace says',
  'qué dice tu iglesia, tu diócesis o tu trabajo', 'qué dice tu congregación, tu denominación o tu trabajo'),
 ('vestry meetings', 'board meetings', None, None),
 ('"Church statements"', '"Statements from faith groups"', '"Declaraciones de iglesias"', '"Declaraciones de grupos de fe"'),
]
if __name__ == '__main__':
    D = '/home/claude/human-and-faithful/'
    EN = [D+'index.src.html', D+'data-en.js', '/home/claude/mk_es.py', '/home/claude/trad.py']
    ES = ['/home/claude/mk_es.py', '/home/claude/es.old.html', D+'data-es.js', '/home/claude/trad.py']
    txt = {f: open(f).read() for f in set(EN+ES)}
    for oe, ne, os_, ns in E:
        n = sum(txt[f].count(oe) for f in EN)
        for f in EN: txt[f] = txt[f].replace(oe, ne)
        if not n: print('EN MISSING', oe[:70])
        if os_:
            m = sum(txt[f].count(os_) for f in ES)
            for f in ES: txt[f] = txt[f].replace(os_, ns)
            if not m: print('ES MISSING', os_[:70])
    # drop the extra leaders step added earlier (now first)
    for f, pat in [(D+'data-en.js', r',\n  \["See what other traditions say",[^\n]*?"traditions.html"\]\]\},'), (D+'data-es.js', r',\n  \["Mira qué dicen otras tradiciones",[^\n]*?"es-traditions.html"\]\]\},')]:
        t, k = re.subn(pat, ']},', txt[f]); print('drop extra step', k); txt[f] = t
    for f, t in txt.items(): open(f, 'w').write(t)
    print('done')
