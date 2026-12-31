"""'In their own words' contributor page (EN and ES). Run after brief.py and before sacred.py."""
import html, sacred
D = '/home/claude/human-and-faithful/'
def e(s): return html.escape(s, quote=True)
MAIL = 'bob@humanandfaithful.ai'
T = {
'en': dict(fn='your-story.html', title='In their own words: how our lives shape our relationship with AI', k='In their own words',
  h='How our lives shape our relationship with AI',
  desc='Real people write about AI from inside their own lives. A teacher, a parent, a teenager, a priest and someone who chose not to use AI. Here is how to take part.',
  intro=['Most talk about AI comes from the people who build it or study it. This series asks people who live with it. Each piece is short and written by the person, in their own words, about one real moment or choice.',
         'The first stories are being gathered now. If one of the roles below fits you, or you know someone it fits, we would love to hear from you.'],
  t1h='Who we hope to hear from', t1c=('Contributor', 'What they could explore'),
  t1=[('A parish priest','Preparing a sermon while protecting spiritual formation'),('A middle school teacher','Using AI without diminishing student curiosity'),('A parent','Deciding when to introduce AI to their children'),('A teenager','How AI affects friendships and learning'),('A caregiver','Using technology while remaining emotionally present'),('A small business owner','Saving time without treating people as transactions'),('An artist','Deciding what parts of the creative process to protect'),('Someone who chooses not to use AI','The reasons for their decision and what it has taught them')],
  t2h='Voices we don’t want to miss', t2n='Starting now, every round of stories and every new Sacred Algorithm issue will include at least one of these voices.', t2c=('Whose voice', 'What we might learn'),
  t2=[('People with disabilities','Different ways of understanding independence and interdependence'),('Teenagers','What adults misunderstand about growing up with technology'),('People displaced by automation','The relationship between work, dignity and identity'),('Indigenous communities','Understandings of land, stewardship and collective responsibility'),('People who have left organized religion','Where people find meaning and spiritual belonging'),('Artists and craftspeople','The importance of creative processes'),('People living in poverty','What technological progress looks like when resources are scarce'),('People who refuse AI','Alternative ways of imagining a good life')],
  howh='How to take part',
  how=['Write 400 to 800 words about one real moment or choice with AI in your life.','Write it yourself. A spell checker is fine, but the story and the words should be yours.','Say what you’re still unsure about. Honest questions are welcome here.','Email it to Bob with your name and how you’d like to be described. Add a photo of yourself if you’d like one with your piece.','Bob reads every piece. He may suggest small edits, and you approve the final version before anything is posted.'],
  btn='Email your story', subj='My story for Human and Faithful', back='Back to the home page', home='index.html'),
'es': dict(fn='es-your-story.html', title='En sus propias palabras: cómo nuestra vida moldea nuestra relación con la IA', k='En sus propias palabras',
  h='Cómo nuestra vida moldea nuestra relación con la IA',
  desc='Personas reales escriben sobre la IA desde su propia vida. Una maestra, un padre, una adolescente, un sacerdote y alguien que decidió no usar la IA. Así puedes participar.',
  intro=['Casi todo lo que se dice sobre la IA viene de quienes la construyen o la estudian. Esta serie les pregunta a quienes viven con ella. Cada texto es breve y lo escribe la propia persona, con sus palabras, sobre un momento o una decisión real.',
         'Estamos reuniendo las primeras historias. Si alguno de estos papeles te describe, o conoces a alguien así, nos encantaría saber de ti.'],
  t1h='A quiénes esperamos escuchar', t1c=('Quién escribe', 'Qué podría explorar'),
  t1=[('Un sacerdote de parroquia','Preparar un sermón cuidando la formación espiritual'),('Una maestra de secundaria','Usar la IA sin apagar la curiosidad de sus estudiantes'),('Un padre o una madre','Decidir cuándo presentarles la IA a sus hijos'),('Una persona adolescente','Cómo la IA afecta la amistad y el aprendizaje'),('Alguien que cuida a otra persona','Usar la tecnología sin dejar de estar presente'),('Dueña de un pequeño negocio','Ahorrar tiempo sin tratar a las personas como transacciones'),('Un artista','Decidir qué partes del proceso creativo proteger'),('Alguien que decidió no usar la IA','Las razones de su decisión y lo que le ha enseñado')],
  t2h='Voces que no queremos perder', t2n='Desde ahora, cada ronda de historias y cada nuevo número de Algoritmo sagrado incluirá al menos una de estas voces.', t2c=('Qué voz', 'Qué podríamos aprender'),
  t2=[('Personas con discapacidad','Otras formas de entender la independencia y la interdependencia'),('Adolescentes','Lo que los adultos no entienden de crecer con la tecnología'),('Personas desplazadas por la automatización','La relación entre el trabajo, la dignidad y la identidad'),('Comunidades indígenas','Formas de entender la tierra, el cuidado y la responsabilidad colectiva'),('Personas que dejaron la religión organizada','Dónde encuentran sentido y pertenencia espiritual'),('Artistas y artesanos','La importancia de los procesos creativos'),('Personas que viven en la pobreza','Cómo se ve el progreso tecnológico cuando los recursos escasean'),('Personas que rechazan la IA','Otras formas de imaginar una buena vida')],
  howh='Cómo participar',
  how=['Escribe entre 400 y 800 palabras sobre un momento o una decisión real con la IA en tu vida.','Escríbelo tú. Puedes usar un corrector ortográfico, pero la historia y las palabras deben ser tuyas.','Cuenta también lo que todavía no tienes claro. Aquí las preguntas honestas son bienvenidas.','Envíalo por correo a Bob con tu nombre y cómo quieres que te presentemos. Si quieres, agrega una foto tuya para acompañar tu texto.','Bob lee cada texto. Puede sugerir pequeños cambios, y tú apruebas la versión final antes de que se publique.'],
  btn='Envía tu historia', subj='Mi historia para Humanos y fieles', back='Volver a la página principal', home='es.html'),
}
CSS = """
/* In their own words */
.ow{padding-block:clamp(48px,6vw,80px)}
.ow h1{font:400 clamp(38px,5vw,60px)/1.08 var(--serif);margin:6px 0 18px;max-width:20ch}
.ow .owi p{font-size:clamp(18px,1.6vw,21px);line-height:1.55;max-width:62ch;margin:0 0 14px}
.ow h2{font:400 clamp(28px,3vw,38px)/1.15 var(--serif);margin:44px 0 12px}
.ow table{width:100%;border-collapse:collapse;max-width:900px}
.ow th,.ow td{text-align:left;padding:12px 10px;border-bottom:1px solid var(--line);font-size:16.5px;vertical-align:top}
.ow th{font-weight:600}
.ow td:first-child{font-weight:600;width:38%}
.ow .own{color:var(--soft);margin:0 0 10px}
.ow ol{max-width:62ch;padding-left:22px}.ow ol li{margin:0 0 10px;font-size:17px;line-height:1.55}
.ow .owb{margin-top:18px}
"""
def page(lang):
    c = T[lang]
    tab = lambda cols, rows: '<table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in cols) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows) + '</tbody></table>'
    from urllib.parse import quote
    mail = f'mailto:{MAIL}?subject={quote(c["subj"])}'
    body = (f'<section class="ow"><div class="wrap"><span class="kicker">{c["k"]}</span><h1>{c["h"]}</h1><div class="owi">' + ''.join(f'<p>{p}</p>' for p in c['intro']) + '</div>'
            f'<h2>{c["t1h"]}</h2>{tab(c["t1c"], c["t1"])}'
            f'<h2>{c["t2h"]}</h2><p class="own">{c["t2n"]}</p>{tab(c["t2c"], c["t2"])}'
            f'<h2>{c["howh"]}</h2><ol>' + ''.join(f'<li>{x}</li>' for x in c['how']) + '</ol>'
            f'<p class="owb"><a class="btn coral" href="{mail}">{c["btn"]}</a></p><p><a href="{c["home"]}">← {c["back"]}</a></p></div></section>')
    h, tail = sacred.shell(lang, None, c['fn'], c['title'] + (' | Human and Faithful' if lang == 'en' else ' | Humanos y fieles'), c['desc'], ogtitle=c['h'])
    open(D + c['fn'], 'w').write(h + '\n' + body + '\n' + tail)
def build():
    for l in ('en', 'es'): page(l)
    print('contrib ok')
if __name__ == '__main__': build()
