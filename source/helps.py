# "Where AI helps" homepage section (EN and ES). Balance for the worries section.
X = ' target="_blank" rel="noopener"'
T = {
 'en': dict(k='Where AI helps', h='Real good, with people still in charge',
   p='In each of these examples, AI helps and people still make the final call.',
   src='Source', items=[
   ('Finding cancer earlier', 'In a Swedish trial of more than 100,000 women, AI helped radiologists find 29% more breast cancers and cut their reading work by 44%.', 'Doctors made every decision.', 'Lund University', 'https://www.lunduniversity.lu.se/article/ai-support-breast-cancer-screening-fewer-missed-cancer-cases'),
   ('Tutoring after school', 'In Nigeria, six weeks with an AI tutor gave students gains that usually take 1.5 to 2 years of school.', 'Teachers guided every session.', 'World Bank', 'https://blogs.worldbank.org/en/education/From-chalkboards-to-chatbots-Transforming-learning-in-Nigeria'),
   ('Describing the world', 'The free Be My AI feature describes photos, labels and screens for people who are blind or have low vision.', 'When it gets something wrong, users can call a human volunteer.', 'Be My Eyes', 'https://www.bemyeyes.com/'),
   ('Speeding up science', 'AlphaFold, an AI model, predicts the shapes of proteins, a puzzle scientists worked on for 50 years. Its makers shared the 2024 Nobel Prize in Chemistry.', 'Lab work still has to confirm its answers.', 'Nobel Prize', 'https://www.nobelprize.org/prizes/chemistry/2024/press-release/')]),
 'es': dict(k='Donde la IA ayuda', h='Bien real, con personas todavía a cargo',
   p='En cada uno de estos ejemplos, la IA ayuda y las personas siguen tomando la decisión final.',
   src='Fuente', items=[
   ('Detectar el cáncer antes', 'En un estudio en Suecia con más de 100,000 mujeres, la IA ayudó a los radiólogos a encontrar 29% más cánceres de mama y redujo su trabajo de lectura en 44%.', 'Los médicos tomaron todas las decisiones.', 'Universidad de Lund (en inglés)', 'https://www.lunduniversity.lu.se/article/ai-support-breast-cancer-screening-fewer-missed-cancer-cases'),
   ('Tutoría después de clases', 'En Nigeria, seis semanas con un tutor de IA dieron a los estudiantes avances que normalmente toman de 1.5 a 2 años de escuela.', 'Los maestros guiaron cada sesión.', 'Banco Mundial (en inglés)', 'https://blogs.worldbank.org/en/education/From-chalkboards-to-chatbots-Transforming-learning-in-Nigeria'),
   ('Describir el mundo', 'La función gratuita Be My AI describe fotos, etiquetas y pantallas para personas ciegas o con baja visión.', 'Cuando se equivoca, las personas pueden llamar a un voluntario humano.', 'Be My Eyes', 'https://www.bemyeyes.com/'),
   ('Acelerar la ciencia', 'AlphaFold, un modelo de IA, predice la forma de las proteínas, un rompecabezas en el que los científicos trabajaron 50 años. Sus creadores compartieron el Premio Nobel de Química 2024.', 'El trabajo de laboratorio todavía tiene que confirmar sus respuestas.', 'Premio Nobel', 'https://www.nobelprize.org/prizes/chemistry/2024/press-release/')]),
}
def block(lang):
    c = T[lang]
    cards = ''.join(f'<li><h3>{h}</h3><p>{t}</p><p class="hpc">{cav}</p><a class="hps" href="{u}"{X}>{c["src"]}: {s} ↗</a></li>' for h, t, cav, s, u in c['items'])
    return (f'<section class="sec" id="helps" aria-labelledby="hp-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{c["k"]}</span><h2 id="hp-h">{c["h"]}</h2></div><p>{c["p"]}</p></div>\n'
            f'    <ul class="helps">{cards}</ul>\n  </div>\n</section>')
