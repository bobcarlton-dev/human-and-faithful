# Post-build: SEO/social tags, canonical + hreflang, one h1 per subpage. Run after split.py.
import re,html
D='/home/claude/human-and-faithful/'
BASE='https://humanandfaithful.ai/'
PAIRS={'index':'es','checklist':'es-checklist','questions':'es-questions','traditions':'es-traditions','glossary':'es-glossary','library':'es-library','take-a-step':'es-take-a-step'}
DESC={
 'index':"A free collection of resources, guides, practices, prayers and trusted reading for people of faith on being human and faithful in an age of AI. Curated by Bob Carlton.",
 'checklist':"Eighteen everyday habits for staying human and faithful with AI, covering ethics, fairness, access and privacy, for one person, a family or a faith community.",
 'questions':"Plain answers to common questions people of faith ask about AI, from prayer and privacy to sermons and AI companions.",
 'traditions':"What faith traditions say about AI: 29 statements from Catholic, Protestant, Orthodox, Latter-day Saint, Jewish, Muslim, Buddhist and interfaith groups, side by side.",
 'glossary':"A plain-language glossary of AI terms for people of faith, families and congregations.",
 'take-a-step':"Start here: three small steps for people of faith. Decide what AI is for, work out task by task when it belongs, talk it over with someone you trust, and try AI safely for yourself.",
 'library':"Trusted videos, books, websites, newsletters, podcasts and people on AI, faith and being human.",
 'es':"Una colección gratuita de recursos, guías, prácticas, oraciones y lecturas de confianza para personas de fe sobre cómo ser humanos y fieles en la era de la IA. Curada por Bob Carlton.",
 'es-checklist':"Dieciocho hábitos cotidianos para seguir siendo humanos y fieles con la IA, sobre ética, justicia, acceso y privacidad, para una persona, una familia o una comunidad de fe.",
 'es-questions':"Respuestas sencillas a preguntas comunes que las personas de fe se hacen sobre la IA, desde la oración y la privacidad hasta los sermones y los compañeros de IA.",
 'es-traditions':"Qué dicen las tradiciones de fe sobre la IA: 29 documentos de grupos católicos, protestantes, ortodoxos, Santos de los Últimos Días, judíos, musulmanes, budistas e interreligiosos.",
 'es-glossary':"Un glosario sencillo de términos de IA para personas de fe, familias y congregaciones.",
 'es-take-a-step':"Empieza aquí: tres pasos pequeños para personas de fe. Decide para qué es la IA, averigua tarea por tarea cuándo conviene usarla conversa con alguien de confianza y prueba la IA con seguridad.",
 'es-library':"Videos, libros, sitios web, boletines, pódcasts y personas de confianza sobre la IA, la fe y lo que significa ser humanos.",
}
def url(n): return BASE if n=='index' else BASE+n
def run():
    rev={v:k for k,v in PAIRS.items()}
    for name,d in DESC.items():
        p=D+name+'.html'; s=open(p).read()
        s=re.sub(r'\n?<!-- seo -->.*?<!-- /seo -->','',s,flags=re.S)
        es=name.startswith('es'); en_name=rev.get(name,name); es_name=PAIRS.get(name,name)
        title=re.search(r'<title>(.*?)</title>',s).group(1)
        e=lambda x:html.escape(x,quote=True)
        tags=f'''<!-- seo -->
<meta name="description" content="{e(d)}">
<link rel="canonical" href="{url(name)}">
<link rel="alternate" hreflang="en" href="{url(en_name)}">
<link rel="alternate" hreflang="es" href="{url(es_name)}">
<link rel="alternate" hreflang="x-default" href="{url(en_name)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{'Humanos y fieles' if es else 'Human and Faithful'}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(d)}">
<meta property="og:url" content="{url(name)}">
<meta property="og:image" content="{BASE}images/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{'es_ES' if es else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<!-- /seo -->'''
        s=s.replace('</title>','</title>\n'+tags,1)
        if name not in ('index','es') and '<h1' not in s:
            s=re.sub(r'<h2( id="[^"]*")>(.*?)</h2>',r'<h1\1>\2</h1>',s,count=1)
        open(p,'w').write(s)
    c=open(D+'site.css').read()
    if '.sec-head h1' not in c: c+='.sec-head h1{font-size:clamp(38px,5.2vw,64px)}\n'; open(D+'site.css','w').write(c)

def extras():
    open(D+'robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: '+BASE+'sitemap.xml\n')
    urls=''.join(f'  <url><loc>{url(n)}</loc></url>\n' for n in DESC)
    open(D+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'</urlset>\n')
    fav=re.search(r'<link rel="icon"[^>]*>',open(D+'index.html').read()).group(0)
    open(D+'404.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found · Human and Faithful</title>{fav}<link rel="stylesheet" href="/site.css"><meta name="robots" content="noindex"></head>
<body><main id="top"><section class="sec"><div class="wrap"><div class="sec-head"><div><span class="kicker">Page not found</span><h1>We couldn’t find that page</h1></div><p>It may have moved. Start again from the home page, or try one of these: <a href="/library.html">Resources</a>, <a href="/questions.html">Common questions</a>, <a href="/traditions.html">Faith traditions</a>. <span lang="es">¿Buscas la versión en español? <a href="/es.html">Humanos y fieles</a>.</span></p></div><p><a class="btn" href="/">Go to the home page</a></p></div></section></main></body></html>''')

if __name__=='__main__': run(); extras(); print('seo ok')
