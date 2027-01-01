# "What we hold onto" convictions section. block(lang)
import trad
N = sum(len(v) for v in trad.ITEMS.values())
T = {
'en': dict(slot='Photo', k='What we hold onto', h='Nine convictions for a fast-moving time',
  intro='However fast the news about AI changes, these help us stay steady. AI grows through choices people make about money, land and laws, so we can still shape it.',
  items=[
   ('People are to be known and loved','A chatbot can keep someone company. Knowing and loving them is still our work.'),
   ('Wisdom is embodied','Wisdom grows in us through practice, struggle and time with people. AI can describe it, and living it is still up to us.'),
   ('Your worth isn’t measured by what you produce','You matter when you’re working and when you’re resting, when you’re learning and when you need help. No tool can measure the value of your life.'),
   ('Prayer is ours to offer','AI can help us get ready to pray. The praying itself is between us and God.'),
   ('AI can be a real gift','It can read a page aloud for someone who can’t see well and help scientists search for new medicines. Use gifts like these with care.'),
   ('People answer for what AI does','AI can sound caring and act on its own. The people who build and use it still answer for what it does.'),
   ('Confidences stay with people','When someone trusts us with their grief or a family worry, their story stays with us.'),
   ('Every tool has a cost','Ask who carries it, including neighbors of data centers and workers who were never asked.'),
   ('We are still learning','No one knows yet what AI will become. We can listen to people who see it another way and change our minds when the evidence changes.'),
  ],
  trad=f'Christian, Jewish, Muslim, Buddhist and interfaith bodies have published {N} statements on AI, and they keep coming back to these themes. Researchers also ask whether AI treats people of faith fairly. Often it leaves faith out of its answers.',
  b1='See what faith traditions say →', b2='See the research ↗',
  more='See all nine convictions', less='Show fewer',
  sk='A statement across traditions', sh='Against Personhood for AI',
  sp='In December 2026, Catholic, evangelical, Muslim, Jewish and Buddhist leaders signed a statement together. They say AI is a made thing and should not be built to imitate a person or ask for our empathy. People who work at AI companies signed it too.',
  sb='Read the statement ↗'),
'es': dict(slot='Foto', k='Lo que nos sostiene', h='Nueve convicciones para un tiempo que corre',
  intro='Por más rápido que cambien las noticias sobre la IA, estas nos ayudan a mantenernos firmes. La IA crece por decisiones que toman personas sobre dinero, tierra y leyes, así que todavía podemos darle forma.',
  items=[
   ('Las personas han de ser conocidas y amadas','Un chatbot puede acompañar a alguien. Conocerlo y amarlo sigue siendo tarea nuestra.'),
   ('La sabiduría se vive','La sabiduría crece en nosotros con la práctica, el esfuerzo y el tiempo con otras personas. La IA puede describirla, y vivirla sigue dependiendo de nosotros.'),
   ('Tu valor no se mide por lo que produces','Importas cuando trabajas y cuando descansas, cuando aprendes y cuando necesitas ayuda. Ninguna herramienta puede medir el valor de tu vida.'),
   ('La oración nos corresponde a nosotros','La IA puede ayudarnos a prepararnos para orar. La oración misma queda entre nosotros y Dios.'),
   ('La IA puede ser un verdadero regalo','Puede leer en voz alta para alguien que no ve bien y ayudar a los científicos a buscar nuevos medicamentos. Usemos estos regalos con cuidado.'),
   ('Las personas responden por lo que hace la IA','La IA puede sonar cariñosa y actuar por su cuenta. Quienes la crean y la usan siguen respondiendo por lo que hace.'),
   ('Las confidencias se quedan entre personas','Cuando alguien nos confía su duelo o una preocupación familiar, su historia se queda con nosotros.'),
   ('Toda herramienta tiene un costo','Preguntemos quién lo paga, incluidos los vecinos de los centros de datos y los trabajadores a quienes nadie consultó.'),
   ('Todavía estamos aprendiendo','Nadie sabe todavía en qué se convertirá la IA. Podemos escuchar a quienes la ven de otra manera y cambiar de opinión cuando cambien las pruebas.'),
  ],
  trad=f'Organismos cristianos, judíos, musulmanes, budistas e interreligiosos han publicado {N} declaraciones sobre la IA, y vuelven una y otra vez a estos temas. También hay investigadores que se preguntan si la IA trata con justicia a las personas de fe. A menudo deja la fe fuera de sus respuestas.',
  b1='Ver qué dicen las tradiciones de fe →', b2='Ver la investigación ↗',
  more='Ver las nueve convicciones', less='Ver menos',
  sk='Una declaración entre tradiciones', sh='Against Personhood for AI',
  sp='En diciembre de 2026, líderes católicos, evangélicos, musulmanes, judíos y budistas firmaron juntos una declaración. Dicen que la IA es algo hecho por personas y que no debe diseñarse para imitar a una persona ni para pedirnos empatía. También la firmaron personas que trabajan en empresas de IA.',
  sb='Leer la declaración (en inglés) ↗'),
}

def block(lang):
    t = T[lang]
    li = lambda xs: '\n'.join(f'        <li><h3>{h}</h3><p>{p}</p></li>' for h, p in xs)
    lis = li(t['items'][:3])
    rest = li(t['items'][3:])
    return f'''<section class="sec" aria-labelledby="hold-h">
  <div class="wrap hold">
    <figure class="ph" data-img="hold"><span class="slot">{t["slot"]}</span></figure>
    <div>
      <span class="kicker">{t["k"]}</span>
      <h2 id="hold-h">{t["h"]}</h2>
      <p class="intro">{t["intro"]}</p>
      <ol class="convictions">
{lis}
      </ol>
      <details class="hold-more"><summary><span class="m">{t["more"]}</span><span class="l">{t["less"]}</span></summary>
      <ol class="convictions" start="4">
{rest}
      </ol>
      </details>
      <div class="hold-spot"><span class="kicker">{t["sk"]}</span><h3>{t["sh"]}</h3><p>{t["sp"]}</p><a href="https://stopaipersonhood.org/" target="_blank" rel="noopener">{t["sb"]}</a></div>
      <div class="hold-trad"><p>{t["trad"]}</p><div class="hold-btns"><a class="btn coral" href="#traditions">{t["b1"]}</a><a class="btn ghost" href="https://cefeai.org/" target="_blank" rel="noopener">{t["b2"]}</a></div></div>
    </div>
  </div>
</section>'''
