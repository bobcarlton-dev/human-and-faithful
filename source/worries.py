# "What people worry about" strip on the home page. block(lang) -> <section id="worries">.
PEW = 'https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/'

T = {
'en': dict(k='What people worry about', h='Common worries, and where to start',
  p=f'You’re not alone in your worries. When the <a href="{PEW}">Pew Research Center</a> asked Americans to explain their worries about AI, the one named most often was AI weakening our skills and our ties to each other. Pick the one closest to yours.',
  items=[
   ('Jobs and money','Will my work still count?','everyday-life.html#l-work'),
   ('Kids and screens','Are apps built to hook my children?','everyday-life.html#l-parenting'),
   ('Loneliness','Can a chatbot take the place of a friend?','everyday-life.html#l-friendship'),
   ('Thinking for ourselves','Will I lose skills I don’t practice?','checklist.html'),
   ('Privacy and fairness','Who sees my information, and is AI judging me fairly?','when-you-didnt-choose.html'),
   ('Fakes and scams','Can I trust what I see and hear?','everyday-life.html#l-scams'),
   ('Land, water and power','What does AI cost my town?','everyday-life.html#l-datacenter'),
   ('Faith','Should AI have a say in my faith?','everyday-life.html#l-faith'),
  ], go='Start here'),
'es': dict(k='Lo que preocupa a la gente', h='Preocupaciones comunes, y por dónde empezar',
  p=f'No estás solo en tus preocupaciones. Cuando el <a href="{PEW}">Pew Research Center</a> (en inglés) pidió a los estadounidenses que explicaran sus preocupaciones sobre la IA, la que más mencionaron fue que la IA debilite nuestras habilidades y nuestros lazos con los demás. Elige la que más se parezca a la tuya.',
  items=[
   ('Trabajo y dinero','¿Seguirá contando mi trabajo?','es-everyday-life.html#l-work'),
   ('Niños y pantallas','¿Están hechas las aplicaciones para enganchar a mis hijos?','es-everyday-life.html#l-parenting'),
   ('Soledad','¿Puede un chatbot reemplazar a un amigo?','es-everyday-life.html#l-friendship'),
   ('Pensar por nosotros mismos','¿Perderé habilidades que no practico?','es-checklist.html'),
   ('Privacidad y justicia','¿Quién ve mi información, y me juzga la IA con justicia?','es-when-you-didnt-choose.html'),
   ('Falsificaciones y estafas','¿Puedo confiar en lo que veo y oigo?','es-everyday-life.html#l-scams'),
   ('Tierra, agua y energía','¿Cuánto le cuesta la IA a mi pueblo?','es-everyday-life.html#l-datacenter'),
   ('La fe','¿Debería la IA opinar sobre mi fe?','es-everyday-life.html#l-faith'),
  ], go='Empieza aquí'),
}

def block(lang):
    c = T[lang]
    cards = ''.join(f'<a class="wcard" href="{u}"><h3>{h}</h3><p>{q}</p><span class="go">→</span></a>' for h, q, u in c['items'])
    return (f'<section class="sec" id="worries" aria-labelledby="wr-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{c["k"]}</span><h2 id="wr-h">{c["h"]}</h2></div><p>{c["p"]}</p></div>\n'
            f'    <div class="wgrid">{cards}</div>\n  </div>\n</section>')
