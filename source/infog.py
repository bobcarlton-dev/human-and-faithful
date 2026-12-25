PANELS_EN = [
 ("AI companions are here", "Many people, especially young people, now turn to AI for conversation, advice and emotional support. It can feel helpful and real. It can also blur the line between what is human and what is not."),
 ("A growing call for limits", "Worries about speed, power and safety have moved from the edges to the mainstream. Researchers, workers, parents, faith leaders and everyday people are asking for stronger testing, clear rules and time to get this right."),
 ("Faith communities are in the mix", "Congregations already use AI for teaching, planning and care. Many are also joining others who want more openness, real guardrails and human accountability from AI companies."),
 ("A bigger human conversation", "AI is raising harder questions about what it means to be human. People are talking more about dignity, mental health, kids, work, care for creation and whether technology builds belonging or deepens isolation."),
 ("Belonging gets more attention", "People are looking for real community. Faith communities are making room for honest conversation, support and shared life, especially for people who feel alone or left behind by fast change."),
 ("A choice for our communities", "Most of us will use AI in some way. The bigger questions are how we use it and what kind of world it helps build. We can go along with a system that moves fast and puts more power in fewer hands, or we can work together to shape a more human, more connected future."),
]
PANELS_ES = [
 ("Los compañeros de IA ya están aquí", "Mucha gente, sobre todo los jóvenes, recurre ahora a la IA para conversar, pedir consejo y buscar apoyo emocional. Puede sentirse útil y real. También puede borrar la línea entre lo humano y lo que no lo es."),
 ("Crece el llamado a poner límites", "La preocupación por la velocidad, el poder y la seguridad pasó de los márgenes al centro. Investigadores, trabajadores, padres, líderes de fe y personas comunes piden pruebas más rigurosas, reglas claras y tiempo para hacer las cosas bien."),
 ("Las comunidades de fe también participan", "Las congregaciones ya usan la IA para enseñar, planificar y cuidar. Muchas también se unen a otros que piden a las empresas de IA más transparencia, límites reales y responsabilidad humana."),
 ("Una conversación más humana y más amplia", "La IA plantea preguntas más difíciles sobre lo que significa ser humanos. Se habla más de la dignidad, la salud mental, los niños, el trabajo, el cuidado de la creación y si la tecnología crea pertenencia o profundiza el aislamiento."),
 ("La pertenencia recibe más atención", "La gente busca comunidad de verdad. Las comunidades de fe están abriendo espacio para conversar con honestidad, apoyarse y compartir la vida, sobre todo con quienes se sienten solos o rezagados por los cambios rápidos."),
 ("Una decisión para nuestras comunidades", "La mayoría usaremos la IA de alguna manera. Las preguntas de fondo son cómo la usamos y qué tipo de mundo ayuda a construir. Podemos dejarnos llevar por un sistema que avanza rápido y concentra el poder en pocas manos, o podemos trabajar juntos para dar forma a un futuro más humano y más conectado."),
]

def block(lang):
    en = lang == 'en'
    P = PANELS_EN if en else PANELS_ES
    kicker = "Where we are" if en else "Dónde estamos"
    h = "Where we are with AI" if en else "Dónde estamos con la IA"
    intro = ("Bob’s short read on how AI is likely to touch faith, being human and belonging in 2027."
             if en else "Una lectura breve de Bob sobre cómo la IA probablemente tocará la fe, lo humano y la pertenencia en 2027.")
    items = ''.join(f'<li><span class="n">{i:02d}</span><h4>{t}</h4><p>{d}</p></li>' for i,(t, d) in enumerate(P,1))
    return (f'\n  <div class="wrap infog">\n'
            f'    <div class="infog-head"><span class="kicker">{kicker}</span><h3>{h}</h3><p>{intro}</p></div>\n'
            f'    <ol class="wwa">{items}</ol>\n'
            f'  </div>\n')
