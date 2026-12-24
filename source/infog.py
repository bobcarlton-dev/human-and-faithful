PANELS_EN = [
 ("AI companions are here", "Many people, especially young people, now turn to AI for conversation, advice and emotional support. It can feel helpful and real. It can also blur what is human and what is not."),
 ("A growing call for limits", "Concerns about speed, power and safety have moved from the margins to the mainstream. Researchers, workers, parents, faith leaders and many everyday people are calling for a pause, stronger testing and clear rules."),
 ("Faith communities are in the mix", "Congregations are not on the sidelines. They are using AI for teaching, planning and care, and they are also joining others who are pushing for more openness, real guardrails and human accountability from AI companies."),
 ("A bigger human conversation", "AI is forcing harder questions about what it means to be human. We are talking more about dignity, mental health, kids, work, care for creation and how technology can either build belonging or deepen isolation."),
 ("Belonging gets more attention", "People are looking for real community, not just better tools. Faith communities are creating spaces for honest conversation, support and shared life, especially for people who feel alone or left out by rapid change."),
 ("A choice for our communities", "The question now is not if we use AI. It is how we use it and for what kind of world. We can go along with a system that moves fast and puts more power in fewer hands. Or we can work together across our communities to shape a more human and more connected future."),
]
PANELS_ES = [
 ("Los compañeros de IA ya están aquí", "Mucha gente, sobre todo los jóvenes, recurre ahora a la IA para conversar, pedir consejo y buscar apoyo emocional. Puede sentirse útil y real. También puede borrar la línea entre lo humano y lo que no lo es."),
 ("Crece el llamado a poner límites", "La preocupación por la velocidad, el poder y la seguridad pasó de los márgenes a la corriente principal. Investigadores, trabajadores, padres, líderes de fe y mucha gente común piden una pausa, pruebas más rigurosas y reglas claras."),
 ("Las comunidades de fe también participan", "Las congregaciones no se quedan al margen. Usan la IA para enseñar, planificar y cuidar, y además se unen a otros que exigen a las empresas de IA más transparencia, protecciones reales y responsabilidad humana."),
 ("Una conversación más humana y más amplia", "La IA nos obliga a hacernos preguntas más difíciles sobre lo que significa ser humanos. Hablamos más de la dignidad, la salud mental, los niños, el trabajo, el cuidado de la creación y de cómo la tecnología puede crear pertenencia o aumentar el aislamiento."),
 ("La pertenencia recibe más atención", "La gente busca comunidad de verdad, no solo mejores herramientas. Las comunidades de fe están abriendo espacios para conversar con honestidad, apoyarse y compartir la vida, sobre todo para quienes se sienten solos o excluidos por el cambio rápido."),
 ("Una decisión para nuestras comunidades", "La pregunta ya no es si usamos la IA, sino cómo la usamos y para qué tipo de mundo. Podemos dejarnos llevar por un sistema que avanza rápido y concentra el poder en pocas manos. O podemos trabajar juntos, en todas nuestras comunidades, para construir un futuro más humano y más conectado."),
]
IMG = 'images/where-we-are-with-ai.jpg'

def block(lang):
    en = lang == 'en'
    P = PANELS_EN if en else PANELS_ES
    alt = ("Infographic: Bob Carlton’s Where We Are with AI: Faith, Being Human and Belonging. Six panels; the full text is below."
           if en else "Infografía de Bob Carlton, Where We Are with AI: Faith, Being Human and Belonging. Seis paneles; el texto completo está abajo.")
    kicker = "Where we are" if en else "Dónde estamos"
    h = "Where we are with AI" if en else "Dónde estamos con la IA"
    intro = ("A one-page summary by Bob of how AI will likely touch faith, being human and belonging in 2027. Tap the image to see it full size."
             if en else "Un resumen de una página, hecho por Bob, sobre cómo la IA probablemente tocará la fe, lo humano y la pertenencia en 2027. La imagen está en inglés; tócala para verla en tamaño completo.")
    summ = "Read the infographic as text" if en else "Lee la infografía como texto, en español"
    items = ''.join(f'<div><h4>{t}</h4><p>{d}</p></div>' for t, d in P)
    return (f'\n  <div class="wrap infog">\n'
            f'    <div class="infog-head"><span class="kicker">{kicker}</span><h3>{h}</h3><p>{intro}</p></div>\n'
            f'    <figure><a href="{IMG}" target="_blank" rel="noopener"><img src="{IMG}" alt="{alt}" width="1670" height="941" loading="lazy"></a></figure>\n'
            f'    <details class="infog-text"><summary>{summ}</summary><div class="infog-grid">{items}</div></details>\n'
            f'  </div>\n')

ANCHOR = 'bobcarlton.me</a></p>\n    </div>\n  </div>\n'

if __name__ == '__main__':
    D = '/home/claude/'
    s = open(D + 'human-and-faithful/index.src.html').read()
    if 'class="wrap infog"' not in s:
        assert ANCHOR in s
        s = s.replace(ANCHOR, ANCHOR + block('en'), 1)
        open(D + 'human-and-faithful/index.src.html', 'w').write(s)
    m = open(D + 'mk_es.py').read()
    hook = "\n# infographic block\nimport sys; sys.path.insert(0,'/home/claude'); import infog\ns=s.replace(infog.block('en'),infog.block('es'))\n"
    if '# infographic block' not in m:
        i = m.index("open('/home/claude/es.full.html','w')")
        m = m[:i] + hook + m[i:]
        open(D + 'mk_es.py', 'w').write(m)
    print('ok')
