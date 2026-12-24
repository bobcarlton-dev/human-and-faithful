import sys; sys.path.insert(0,'/home/claude'); import stats as S
a=S.a
E=[
 (S.E[0][1], '<div><b>20%</b><span>of Americans of non-Christian faiths use AI every day for prayer, study or other religious purposes. That’s twice the rate for all U.S. adults.</span></div>',
  S.E[0][3], '<div><b>20%</b><span>de los estadounidenses de religiones no cristianas usa la IA cada día para orar, estudiar u otros fines religiosos. Es el doble que entre todos los adultos de EE. UU.</span></div>'),
 (S.E[1][1], '<div><b>70M+</b><span>faith questions reach ChatGPT every week from around the world. Nearly half are about Islam, and about a third are about Christianity.</span></div>',
  S.E[1][3], '<div><b>70M+</b><span>preguntas sobre la fe llegan a ChatGPT cada semana desde todo el mundo. Casi la mitad tratan del islam, y cerca de un tercio, del cristianismo.</span></div>'),
 (S.E[2][1], '<div><b>15%</b><span>of Americans who use AI have studied scripture or religious texts with it, and 13% have used it to write prayers.</span></div>',
  S.E[2][3], '<div><b>15%</b><span>de los estadounidenses que usan la IA ha estudiado escrituras o textos religiosos con ella, y el 13% la ha usado para escribir oraciones.</span></div>'),
 (S.E[3][1], '<div><b>75%</b><span>of those AI users still trust advice from people they know more than advice from AI, and 69% would never turn to it for spiritual advice.</span></div>',
  S.E[3][3], '<div><b>75%</b><span>de esos usuarios de IA confía más en los consejos de personas que conoce que en los de la IA, y el 69% nunca le pediría consejo espiritual.</span></div>'),
 (f' {a(S.NPR,"NPR/Ipsos")}, 1,011 U.S. adults, August 2026. {a(S.LW,"Lifeway Research")}, 1,003 Protestant pastors, September 2025.</p>',
  f' {a(S.NPR,"NPR/Ipsos")}, 1,011 U.S. adults, August 2026.</p>',
  f' {a(S.NPR,"NPR/Ipsos")}, 1.011 adultos en EE. UU., agosto de 2026. {a(S.LW,"Lifeway Research")}, 1.003 pastores protestantes, septiembre de 2025.</p>',
  f' {a(S.NPR,"NPR/Ipsos")}, 1.011 adultos en EE. UU., agosto de 2026.</p>'),
 ('<p>Many find it helpful, and many also feel uneasy about where it’s headed. Plenty of people feel both at once.</p>',
  '<p>People of every faith are bringing questions to AI, and use is highest outside Christianity. Most still trust the people in their lives more than a machine.</p>',
  '<p>A muchas les resulta útil, y muchas también sienten inquietud por el rumbo que lleva. Mucha gente siente las dos cosas a la vez.</p>',
  '<p>Personas de todas las religiones llevan sus preguntas a la IA, y el uso es mayor fuera del cristianismo. La mayoría todavía confía más en las personas de su vida que en una máquina.</p>'),
]
D='/home/claude/human-and-faithful/'
EN=[D+'index.src.html','/home/claude/mk_es.py']; ES=['/home/claude/mk_es.py']
txt={f:open(f).read() for f in set(EN+ES)}
for oe,ne,os_,ns in E:
    n=sum(txt[f].count(oe) for f in EN)
    for f in EN: txt[f]=txt[f].replace(oe,ne)
    m=sum(txt[f].count(os_) for f in ES)
    for f in ES: txt[f]=txt[f].replace(os_,ns)
    print(n,m)
for f,t in txt.items(): open(f,'w').write(t)
