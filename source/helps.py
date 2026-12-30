# "Where AI helps" homepage section (EN and ES). Balance for the worries section.
X = ' target="_blank" rel="noopener"'
T = {
 'en': dict(k='Where AI helps', h='Real good, with people still in charge',
   p='Alongside the real worries, AI is already doing real good. In each of these examples, people still make the final call.',
   src='Source', items=[
   ('Finding cancer earlier', 'In a Swedish trial of more than 100,000 women, AI helped radiologists find 29% more breast cancers without more false alarms. It also cut their reading work by 44%.', 'Doctors still made every decision, and the trial took place in one country.', 'Lund University', 'https://www.lunduniversity.lu.se/article/ai-support-breast-cancer-screening-fewer-missed-cancer-cases'),
   ('Tutoring after school', 'In Nigeria, students who used an AI tutor for six weeks gained what usually takes 1.5 to 2 years of school.', 'Teachers guided every session and chose the prompts.', 'World Bank', 'https://blogs.worldbank.org/en/education/From-chalkboards-to-chatbots-Transforming-learning-in-Nigeria'),
   ('Describing the world', 'Be My AI, a free feature in the Be My Eyes app, describes photos for people who are blind or have low vision, like a food label, a menu or a screen.', 'It can still get things wrong, so users can call a human volunteer for harder requests.', 'Be My Eyes', 'https://www.bemyeyes.com/'),
   ('Speeding up science', 'An AI model called AlphaFold predicts the shapes of proteins, a puzzle scientists worked on for 50 years. It won the 2024 Nobel Prize in Chemistry and has been used by more than two million people in 190 countries.', 'It helps scientists ask better questions. Lab work still has to confirm the answers.', 'Nobel Prize', 'https://www.nobelprize.org/prizes/chemistry/2024/press-release/')]),
 'es': dict(k='Donde la IA ayuda', h='Bien real, con personas todavía a cargo',
   p='Junto a las preocupaciones reales, la IA ya está haciendo un bien real. En cada uno de estos ejemplos, las personas siguen tomando la decisión final.',
   src='Fuente', items=[
   ('Detectar el cáncer antes', 'En un estudio en Suecia con más de 100,000 mujeres, la IA ayudó a los radiólogos a encontrar 29% más cánceres de mama sin más falsas alarmas. También redujo su trabajo de lectura en 44%.', 'Los médicos tomaron todas las decisiones, y el estudio se hizo en un solo país.', 'Universidad de Lund (en inglés)', 'https://www.lunduniversity.lu.se/article/ai-support-breast-cancer-screening-fewer-missed-cancer-cases'),
   ('Tutoría después de clases', 'En Nigeria, estudiantes que usaron un tutor de IA durante seis semanas avanzaron lo que normalmente toma de 1.5 a 2 años de escuela.', 'Los maestros guiaron cada sesión y eligieron las instrucciones.', 'Banco Mundial (en inglés)', 'https://blogs.worldbank.org/en/education/From-chalkboards-to-chatbots-Transforming-learning-in-Nigeria'),
   ('Describir el mundo', 'Be My AI, una función gratuita de la aplicación Be My Eyes, describe fotos para personas ciegas o con baja visión, como una etiqueta, un menú o una pantalla.', 'Todavía puede equivocarse, así que las personas pueden llamar a un voluntario humano para pedidos más difíciles.', 'Be My Eyes', 'https://www.bemyeyes.com/'),
   ('Acelerar la ciencia', 'Un modelo de IA llamado AlphaFold predice la forma de las proteínas, un rompecabezas en el que los científicos trabajaron 50 años. Ganó el Premio Nobel de Química 2024 y lo han usado más de dos millones de personas en 190 países.', 'Ayuda a los científicos a hacer mejores preguntas. El trabajo de laboratorio todavía tiene que confirmar las respuestas.', 'Premio Nobel', 'https://www.nobelprize.org/prizes/chemistry/2024/press-release/')]),
}
def block(lang):
    c = T[lang]
    cards = ''.join(f'<li><h3>{h}</h3><p>{t}</p><p class="hpc">{cav}</p><a class="hps" href="{u}"{X}>{c["src"]}: {s} ↗</a></li>' for h, t, cav, s, u in c['items'])
    return (f'<section class="sec" id="helps" aria-labelledby="hp-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{c["k"]}</span><h2 id="hp-h">{c["h"]}</h2></div><p>{c["p"]}</p></div>\n'
            f'    <ul class="helps">{cards}</ul>\n  </div>\n</section>')
