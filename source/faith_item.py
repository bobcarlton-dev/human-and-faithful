PEW='https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/'
CEFE='https://arxiv.org/abs/2605.22975'
en=f"""  ('faith','Faith and spiritual questions',
   ['More people now bring questions about God, prayer and meaning to chatbots. AI can explain what a tradition teaches, find a passage or help you prepare for a class. It answers at any hour, and it never seems tired of you.',
    'It can’t know you, pray with you or walk with you through a hard season. It can also get a tradition wrong, or lean toward one view without saying so, as <a href="{CEFE}">researchers have found</a>. Many people are wary here. In a <a href="{PEW}">Pew Research Center survey</a>, 73% of Americans said AI should play no role in advising people about their faith in God.',
    'Use AI the way you’d use a study guide. Take the deeper questions to people, like a pastor, rabbi, imam, teacher, spiritual director or trusted friend.'],
   'Many traditions teach that faith grows in community, in the Christian church, the Jewish minyan, the Buddhist sangha and among Muslims praying side by side. A chatbot can share information about a faith. It can’t share the life of one.',
   ['What faith question have I asked a chatbot lately, and why did I ask it there?','Who in my life could I ask instead, or as well?','How would I know if an answer bent my tradition?'],
   'Ask a chatbot one question about your faith. Then ask a person you trust the same question, and notice the difference.', [('prayer','The borrowed prayer'),('sermon','The Sunday sermon')]),
"""
es=f"""  ('faith','La fe y las preguntas espirituales',
   ['Cada vez más personas llevan a los chatbots sus preguntas sobre Dios, la oración y el sentido de la vida. La IA puede explicar lo que enseña una tradición, encontrar un pasaje o ayudarte a preparar una clase. Responde a cualquier hora y nunca parece cansarse de ti.',
    'No puede conocerte, orar contigo ni acompañarte en una temporada difícil. También puede equivocarse sobre una tradición, o inclinarse hacia una postura sin decirlo, como han <a href="{CEFE}">encontrado investigadores</a> (en inglés). Muchas personas desconfían aquí. En una <a href="{PEW}">encuesta del Pew Research Center</a> (en inglés), el 73% de los estadounidenses dijo que la IA no debería tener ningún papel en aconsejar a las personas sobre su fe en Dios.',
    'Usa la IA como usarías una guía de estudio. Lleva las preguntas más profundas a personas, como un pastor, un rabino, un imán, un maestro, un director espiritual o un amigo de confianza.'],
   'Muchas tradiciones enseñan que la fe crece en comunidad, en la iglesia cristiana, el minián judío, la sangha budista y entre los musulmanes que oran hombro con hombro. Un chatbot puede compartir información sobre una fe. No puede compartir la vida de una.',
   ['¿Qué pregunta de fe le he hecho a un chatbot últimamente, y por qué se la hice ahí?','¿A quién en mi vida podría preguntarle en su lugar, o además?','¿Cómo sabría si una respuesta torció mi tradición?'],
   'Hazle a un chatbot una pregunta sobre tu fe. Luego hazle la misma pregunta a una persona de confianza, y nota la diferencia.', [('prayer','La oración prestada'),('sermon','El sermón del domingo')]),
"""
p='/home/claude/life.py';s=open(p).read()
for tag,blk in [("('datacenter','When a data center comes to your town'",en),("('datacenter','Cuando llega un centro de datos a tu pueblo'",es)]:
    i=s.index(tag);s=s[:i]+blk.lstrip(' ')+'  '+s[i:]
open(p,'w').write(s)
