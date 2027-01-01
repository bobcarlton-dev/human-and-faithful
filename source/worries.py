# "What people worry about" strip on the home page. block(lang) -> <section id="worries">.
PEW = 'https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/'

T = {
'en': dict(k='What’s on people’s minds', h='Honest worries, and what we hope for',
  p=f'When the <a href="{PEW}">Pew Research Center</a> asked Americans to explain their worries about AI, the answer given most often was that it could weaken our skills and our ties to each other. Pick the worry closest to yours.',
  items=[
   ('Jobs and money','Will my work still count?','everyday-life.html#l-work','Start with the work that depends on knowing people.'),
   ('Kids and screens','Are apps built to hook my children?','everyday-life.html#l-parenting','You don’t have to be an expert to stay close.'),
   ('Loneliness','Can a chatbot take the place of a friend?','everyday-life.html#l-friendship','One honest conversation with a friend still counts most.'),
   ('Thinking and choosing for ourselves','Will I lose skills I don’t practice, or let AI make choices that should be mine?','conversations.html#g-handover','Pick one skill to keep practicing and one decision to keep making yourself.'),
   ('Privacy and fairness','Who sees my information, and is AI judging me fairly?','everyday-life.html#l-fairness','You can ask to talk with a person about a decision.'),
   ('Fakes and scams','Can I trust what I see and hear?','everyday-life.html#l-scams','A family code word can stop a fake call.'),
   ('Land, water and power','What does AI cost my town?','everyday-life.html#l-datacenter','Neighbors who speak up early can change plans.'),
   ('Faith','Should AI have a say in my faith?','everyday-life.html#l-faith','Bring these questions to people you trust.'),
  ], go='Start here'),
'es': dict(k='Lo que piensa la gente', h='Preocupaciones reales, y lo que esperamos',
  p=f'Cuando el <a href="{PEW}">Pew Research Center</a> (en inglés) pidió a los estadounidenses que explicaran sus preocupaciones sobre la IA, la respuesta más común fue que podría debilitar nuestras habilidades y nuestros lazos con los demás. Elige la preocupación que más se parezca a la tuya.',
  items=[
   ('Trabajo y dinero','¿Seguirá contando mi trabajo?','es-everyday-life.html#l-work','Empieza por el trabajo que depende de conocer a la gente.'),
   ('Niños y pantallas','¿Están hechas las aplicaciones para enganchar a mis hijos?','es-everyday-life.html#l-parenting','No necesitas ser experto para seguir cerca.'),
   ('Soledad','¿Puede un chatbot reemplazar a un amigo?','es-everyday-life.html#l-friendship','Una conversación sincera con un amigo sigue valiendo más.'),
   ('Pensar y decidir por nosotros mismos','¿Perderé habilidades que no practico, o dejaré que la IA tome decisiones que me tocan a mí?','es-conversations.html#g-handover','Elige una habilidad para seguir practicando y una decisión que seguirás tomando tú.'),
   ('Privacidad y justicia','¿Quién ve mi información, y me juzga la IA con justicia?','es-everyday-life.html#l-fairness','Puedes pedir hablar con una persona sobre una decisión.'),
   ('Falsificaciones y estafas','¿Puedo confiar en lo que veo y oigo?','es-everyday-life.html#l-scams','Una palabra clave en familia puede frenar una llamada falsa.'),
   ('Tierra, agua y energía','¿Cuánto le cuesta la IA a mi pueblo?','es-everyday-life.html#l-datacenter','Los vecinos que hablan a tiempo pueden cambiar los planes.'),
   ('La fe','¿Debería la IA opinar sobre mi fe?','es-everyday-life.html#l-faith','Lleva estas preguntas a personas de confianza.'),
  ], go='Empieza aquí'),
}

def block(lang):
    c = T[lang]
    cards = ''.join(f'<a class="wcard" href="{u}"><h3>{h}</h3><p>{q}</p><p class="whope">{o}</p><span class="go">→</span></a>' for h, q, u, o in c['items'])
    return (f'<section class="sec" id="worries" aria-labelledby="wr-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{c["k"]}</span><h2 id="wr-h">{c["h"]}</h2></div><p>{c["p"]}</p></div>\n'
            f'    <div class="wgrid">{cards}</div>\n  </div>\n</section>')
