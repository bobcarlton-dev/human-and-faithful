import re, html
D = '/home/claude/human-and-faithful/'
MOVED = [  # page, section id
    ('everyday-life', 'everyday'),
    ('what-would-you-do', 'dilemmas'),
    ('practices', 'practices'),
    ('conversations', 'together'),
    ('when-you-didnt-choose', 'nochoice'),
    ('checklist', 'checklist'),
    ('questions', 'faq'),
    ('traditions', 'traditions'),
    ('glossary', 'glossary'),
    ('library', 'library'),
    ('take-a-step', 'practice'),
]
L = {
 'en': dict(src=D+'index.src.html', pre='', home='index.html', other_pre='es-', other_home='es.html', other_lang_href='es.html',
   names={'checklist':'Checklist','questions':'Common questions','traditions':'Faith traditions','glossary':'Glossary','library':'Resources','take-a-step':'Start here','everyday-life':'Everyday life','what-would-you-do':'What would you do?','practices':'Practices','conversations':'Conversation guides','when-you-didnt-choose':'When you didn’t choose it'},
   desc={'checklist':'Twenty everyday habits for staying human and faithful with AI. Tick them off as you go.',
         'take-a-step':'Three small steps to begin, plus safe ways to try AI for yourself.',
         'questions':'Straight answers to the questions people ask most about AI and faith.',
         'traditions':'Guidance on AI from Christian, Jewish, Muslim, Buddhist and interfaith groups, side by side.',
         'glossary':'More than 100 terms you’ll run into, each explained in a sentence or two.',
         'library':'Prayers from many traditions, plus videos, books, podcasts and sites worth your time.',
         'everyday-life':'Short reads on friendship, parenting, work, AI agents, grief, caregiving, faith, fairness, scams and data centers, with questions and one thing to try.',
         'what-would-you-do':'Twelve short stories about real choices with AI. Talk them over, alone or with others.',
         'practices':'Fifteen small practices for being human that anyone can try. Each one comes from a faith tradition.',
         'conversations':'Thirty printable guides for families, friends, teens, people in transition, teams and communities.',
         'when-you-didnt-choose':'What you can do when AI shapes a decision about you, like asking for a person or acting with neighbors.'},
   prayline=('Pray', 'Prayers for an age of AI, from many traditions'),
   home_card=('Home','Human and Faithful','Back to the start, with the paths, guides and checklist.'),
   more=('Go deeper','More to explore','Each has its own page to save or send to a friend.'),
   keep=('Keep exploring','Where to next'), open='Open',
   prev=('Checklist','Our habits shape who we become. Twenty everyday habits put this site’s convictions into practice. Open the full checklist to tick them off and keep track as you go.','Open the full checklist','habits')),
 'es': dict(src='/home/claude/es.full.html', pre='es-', home='es.html', other_pre='', other_home='index.html', other_lang_href='index.html',
   names={'checklist':'Lista','questions':'Preguntas frecuentes','traditions':'Tradiciones de fe','glossary':'Glosario','library':'Recursos','take-a-step':'Empieza aquí','everyday-life':'Vida diaria','what-would-you-do':'¿Qué harías tú?','practices':'Prácticas','conversations':'Guías para conversar','when-you-didnt-choose':'Cuando no lo elegiste'},
   desc={'checklist':'Veinte hábitos cotidianos para seguir siendo humanos y fieles con la IA. Márcalos a medida que avanzas.',
         'take-a-step':'Tres pasos pequeños para empezar, y formas seguras de probar la IA por tu cuenta.',
         'questions':'Respuestas directas a lo que más pregunta la gente sobre la IA y la fe.',
         'traditions':'Orientaciones sobre la IA de grupos cristianos, judíos, musulmanes, budistas e interreligiosos, lado a lado.',
         'glossary':'Más de 100 términos que vas a encontrar, cada uno explicado en una o dos frases.',
         'library':'Oraciones de muchas tradiciones, y videos, libros, pódcasts y sitios que valen la pena.',
         'everyday-life':'Lecturas breves sobre la amistad, la crianza, el trabajo, los agentes de IA, el duelo, el cuidado de otros, la fe, la justicia, las estafas y los centros de datos, con preguntas y algo para probar.',
         'what-would-you-do':'Doce historias breves sobre decisiones reales con la IA. Conversa sobre ellas, a solas o con otros.',
         'practices':'Quince prácticas pequeñas para ser humanos que cualquiera puede probar. Cada una viene de una tradición de fe.',
         'conversations':'Treinta guías para imprimir para familias, amigos, adolescentes, personas en cambio, equipos y comunidades.',
         'when-you-didnt-choose':'Qué puedes hacer cuando la IA influye en una decisión sobre ti, como pedir hablar con una persona o actuar con tus vecinos.'},
   prayline=('Ora', 'Oraciones para la era de la IA, de muchas tradiciones'),
   home_card=('Inicio','Humanos y fieles','Vuelve al principio, con los caminos, las guías y la lista.'),
   more=('Para profundizar','Más para explorar','Cada una tiene su propia página para guardarla o mandársela a alguien.'),
   keep=('Sigue explorando','¿A dónde vas ahora?'), open='Abrir',
   prev=('Lista','Nuestros hábitos forman a la persona en que nos convertimos. Veinte hábitos cotidianos llevan a la práctica las convicciones de este sitio. Abre la lista completa para marcarlos y llevar la cuenta.','Abrir la lista completa','hábitos')),
}
ID2PAGE = {sid: pg for pg, sid in MOVED}
EXTRA = {'try': 'take-a-step', 'pray': 'library'}  # sections folded into another moved page
FIRST = set()  # extra sections that go above the page's own section

import json, subprocess
def check_data(lang):
    js = D + ('data-en.js' if lang == 'en' else 'data-es.js')
    out = subprocess.run(['node','-e',f"const s=require('fs').readFileSync('{js}','utf8');process.stdout.write(JSON.stringify(new Function(s+';return CHECK')()))"],capture_output=True,text=True,check=True).stdout
    return json.loads(out)
def preview(lang, c, h2, pre):
    k, p, btn, word = c['prev']
    groups = ''.join(f'<div class="ckp"><span class="n">{i+1}</span><h3>{g["h"]}</h3><ul>' + ''.join(f'<li>{it[0]}</li>' for it in g['items']) + '</ul></div>' for i, g in enumerate(check_data(lang)))
    return (f'<section class="sec" id="ckpreview" aria-labelledby="ckp-h">\n  <div class="wrap">\n'
            f'    <div class="sec-head"><div><span class="kicker">{k}</span><h2 id="ckp-h">{h2}</h2></div><p>{p}</p></div>\n'
            f'    <div class="ckpgrid">{groups}</div>\n'
            f'    <p class="ckpgo"><a class="btn coral" href="{pre}checklist.html">{btn} →</a></p>\n'
            f'    {__import__("act").fortune(lang)}\n  </div>\n</section>')


def section(s, sid):
    a = s.index(f'<section class="');
    m = re.search(r'<section class="[^"]*" id="%s"' % sid, s)
    a = m.start(); b = s.index('</section>', a) + len('</section>')
    return a, b

def card(href, kicker, title, desc, openl, cur=False):
    return (f'<a class="xcard" href="{href}"><span class="kicker">{kicker}</span>'
            f'<h3>{title}</h3><p>{desc}</p><span class="go">{openl} →</span></a>')

for lang, c in L.items():
    s = open(c['src']).read()
    heads = {}
    for pg, sid in MOVED:
        a, b = section(s, sid)
        sec = s[a:b]
        h2 = re.search(r'<h2[^>]*>(.*?)</h2>', sec).group(1)
        heads[pg] = (sec, h2)
    pre = c['pre']
    extra_secs = {}
    for sid, pg in EXTRA.items():
        a, b = section(s, sid)
        extra_secs.setdefault(pg, []).append(s[a:b])
    def cards(skip=None, home=False):
        out = []
        if home:
            k, t, d = c['home_card']; out.append(card(c['home'], k, t, d, c['open']))
        SIX = ['everyday-life', 'what-would-you-do', 'practices', 'conversations', 'checklist', 'questions']
        picks = [g for g in SIX if g != skip][:6 - len(out)]
        for pg in picks:
            out.append(card(pre + pg + '.html', c['names'][pg], heads[pg][1], c['desc'][pg], c['open']))
        return '<div class="xgrid">' + ''.join(out) + '</div>'
    def xsection(kicker, h2, p, inner, cls):
        ptag = f'<p>{p}</p>' if p else ''
        return (f'<section class="sec {cls}" aria-labelledby="x-h">\n  <div class="wrap">\n'
                f'    <div class="sec-head"><div><span class="kicker">{kicker}</span><h2 id="x-h">{h2}</h2></div>{ptag}</div>\n'
                f'    {inner}\n  </div>\n</section>')
    def links(t, page):
        # moved sections become their own pages
        for pg, sid in MOVED:
            t = t.replace(f'href="#{sid}"', f'href="{pre}{pg}.html"')
        for sid, pg in EXTRA.items():
            t = t.replace(f'href="#{sid}"', f'href="{pre}{pg}.html#{sid}"')
        if page:  # subpage: everything else points back to the home page
            t = re.sub(r'href="#(?!top")([a-z-]+)"', lambda m: f'href="{c["home"]}#{m.group(1)}"', t)
        return t
    # ---- home page
    home = s
    for pg, sid in MOVED:
        a, b = section(home, sid)
        if sid == 'practice':
            ck_h2 = re.sub(r'<[^>]+>', '', heads['checklist'][1])
            home = home[:a] + preview(lang, c, ck_h2, pre) + home[b:]
        else:
            home = home[:a].rstrip() + '\n' + home[b:].lstrip('\n')
    for sid in EXTRA:
        a, b = section(home, sid)
        if sid == 'pray':
            pk, pt = c['prayline']
            home = home[:a] + (f'<section class="sec prayline" id="praylink" aria-label="{pk}">\n  <div class="wrap"><a class="praygo" href="#pray"><span class="kicker">{pk}</span><span class="pt">{pt} →</span></a></div>\n</section>') + home[b:]
        else:
            home = home[:a].rstrip() + '\n' + home[b:].lstrip('\n')
    k, h, p = c['more']
    a, b = re.search(r'<section class="[^"]*" id="praylink"', home).start(), None
    b = home.index('</section>', a) + len('</section>')
    hh = home.find('aria-labelledby="hold-h"', b)
    if hh != -1 and home[b:hh].count('<section') == 1:
        b = home.index('</section>', hh) + len('</section>')
    home = home[:b] + '\n\n' + xsection(k, h, p, cards(skip='traditions'), 'mist') + home[b:]
    home = re.sub(r'<section class="sec prayline" id="praylink".*?</section>\n*', '', home, count=1, flags=re.S)
    # ---- reorder and merge home sections (Dec 29, 2026)
    mi2 = home.index('<main'); mi2 = home.index('>', mi2) + 1; me2 = home.index('</main>')
    body2 = home[mi2:me2]
    secs = re.findall(r'<section.*?</section>', body2, flags=re.S)
    def key(t):
        m = re.search(r'id="([^"]+)"', t[:200]) or re.search(r'aria-labelledby="([^"]+)"', t[:200])
        return m.group(1) if m else t[:40]
    by = {key(t): t for t in secs}
    v = by.pop('voices-h'); vin = re.search(r'<div class="voices">.*?\n    </div>', v, flags=re.S).group(0)
    sh = by['shape']; hd = sh.index('</div>', sh.index('<div class="sec-head">')); hd = sh.index('</div>', hd + 6) + 6
    by['shape'] = sh[:hd] + '\n    ' + vin.replace('class="voices"', 'class="voices shvoices"') + sh[hd:]
    order = ['h1', 'bring', 'worries', 'helps', 'start', 'weekly', 'hold-h', 'guides', 'ckpreview', 'shape', 'act', 'x-h', 'about', 'involved']
    assert set(order) == set(by), (set(by) ^ set(order))
    out2 = []
    for i, k2 in enumerate(order):
        t = by[k2]
        if 0 < i:
            want = 'mist' if i % 2 == 0 else ''
            t = re.sub(r'<section class="sec( mist)?"', '<section class="sec' + (' mist' if want else '') + '"', t, count=1)
        out2.append(t)
    home = home[:mi2] + '\n' + '\n\n'.join(out2) + '\n' + home[me2:]
    home = links(home, None)
    home = re.sub(r'(<nav class="menu"[^>]*>.*?)<a href="[^"]*take-a-step\.html#try">[^<]*</a>(.*?</nav>)', r'\1\2', home, count=1, flags=re.S)
    open(D + c['home'], 'w').write(home)
    # ---- subpages
    mi = s.index('<main id="top">') + len('<main id="top">')
    me = s.index('</main>')
    head, tail = s[:mi], s[me:]
    for pg, sid in MOVED:
        sec = heads[pg][0].replace('class="sec mist"', 'class="sec"')
        k, h = c['keep']
        for sid_x, ex in zip([k2 for k2, v in EXTRA.items() if v == pg], extra_secs.get(pg, [])):
            sec = (ex + '\n\n' + sec) if sid_x in FIRST else (sec + '\n\n' + ex)
        body = '\n\n' + sec + '\n\n' + xsection(k, h, '', cards(skip=pg, home=True), 'mist') + '\n\n'
        t = head + body + tail
        # language switch goes to the matching page in the other language
        t = t.replace(f'href="{c["other_lang_href"]}"', f'href="{c["other_pre"]}{pg}.html"')
        t = links(t, pg)
        t = t.replace('<a class="logo" href="#top"', f'<a class="logo" href="{c["home"]}"', 1)
        t = re.sub(r'<title>(.*?)</title>', lambda m: f'<title>{c["names"][pg]} · {m.group(1)}</title>', t, count=1)
        t = t.replace(f'<a href="{pre}{pg}.html">', f'<a href="{pre}{pg}.html" aria-current="page">', 1)
        t = re.sub(r'(<nav class="menu"[^>]*>.*?)<a href="[^"]*take-a-step\.html#try">[^<]*</a>(.*?</nav>)', r'\1\2', t, count=1, flags=re.S)
        open(D + pre + pg + '.html', 'w').write(t)
    print(lang, 'ok')
