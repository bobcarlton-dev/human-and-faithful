# Everyday life, What would you do?, Practices, Conversation guides. block(lang) -> four sections.
import html
E = lambda x: x  # copy is hand-written HTML-safe text

SIT = {
'en': dict(k='Everyday life', h='AI in everyday life', p='Short reads for the moments when AI shows up in your own life. Each one ends with questions and one thing to try.',
  faith='From faith traditions', ask='Questions to sit with', tryit='Try this', dl='What would you do?',
  items=[
  ('friendship','Friendship and loneliness',
   ['AI companions are always awake and never tired of you. For someone who feels alone, that can be a real comfort. Some people say a chatbot helped them through a hard night, and that’s worth hearing. If you’ve grown attached to one, there’s no shame in it. Notice what it gives you and what it can’t.', 'A <a href="https://hai.stanford.edu/news/ai-companions-may-worsen-loneliness-for-vulnerable-users-stanford-study-finds">Stanford study</a> of more than 1,100 people who use companion chatbots found that heavy use went with lower well-being for people with few friends offline. People who found their use meaningful did better. The researchers say they are still learning why.',
    'A friend asks things of you, though. They forget your birthday and then make it up to you. They need you back. Those small costs are part of what makes a friendship real, and a program built to please you can’t share them.',
    'Psychologists who study attachment say the people we lean on shape how safe we feel reaching toward others. So it’s worth asking whether time with a chatbot leaves you more ready to call a friend, or less.'],
   'The Bible’s first story about people says it is not good for a person to be alone (Genesis 2:18). Many traditions treat friendship as a gift and as a duty we owe one another.',
   ['Who do you talk to when something goes wrong?','Is there a friend you’ve been meaning to call?'],
   'Text one person today just to ask how they’re doing.', [('latenight','The late-night conversation'),('reply','The reply you didn’t send')]),
  ('parenting','Parents and grandparents',
   ['Kids meet AI in homework apps, games and their friends’ phones. You don’t have to know more about it than they do. They need an adult who stays curious and keeps the conversation going.',
    'Many families haven’t started this talk yet. In a <a href="https://www.pewresearch.org/internet/2026/02/24/what-parents-say-about-their-teens-ai-use/">Pew Research Center survey</a>, about 4 in 10 parents of teens said they had never talked with their teen about chatbots. Teens also use them more than parents think. Nearly two in three teens said they use chatbots, while about half of parents thought their teen did.',
    'A screen can’t notice that a child is quiet at dinner, or tell the story of the day they were born. Those jobs belong to the people who love them.', 'Children become capable by doing hard things themselves, like writing a messy first draft, working out a problem with a friend or getting lost and finding the way back. AI can now do many of those things for them, so it’s worth protecting a few on purpose.',
    'Some apps are built to keep kids scrolling, and courts have started to say so. In March a jury in Santa Fe found that Meta harmed children’s <a href="https://www.npr.org/2026/03/24/g-s1-115019/new-mexico-meta-children-mental-health">mental health and safety</a>. Meta disagrees and plans to appeal. In August, Meta agreed to pay up to $18 billion to settle a case brought by states. It also agreed to add limits, such as a <a href="https://www.scientificamerican.com/article/meta-to-pay-18-billion-and-make-sweeping-app-changes-to-settle-social-media-harms-lawsuit/">two-hour daily default</a> for users under 18. In December, Google agreed to let <a href="https://www.edweek.org/technology/schools-win-google-lets-districts-disable-ai-without-losing-search/2026/12">schools turn off AI</a> in its search tool.'],
   'Many traditions give parents and grandparents the work of passing on faith and character. Jewish tradition tells parents to teach their children “when you sit at home and when you walk along the road” (Deuteronomy 6:7).',
   ['What does your child or grandchild need from you that no app can give?','Do you know which AI tools they use, and what for?','Have you asked their school which AI tools students use, and whether parents can turn them off?','What limits do you keep for yourself?'],
   'Ask a child to show you an AI tool they like. Let them be the teacher.', [('homework','The ten-minute essay'),('fake','The fake photo')]),
  ('work','Work, purpose and economic dignity',
   ['AI is changing many kinds of work. For a lot of people that brings worry about money, and a quieter worry about whether their skills will still count.',
    'Your work matters. Your worth was there before your first job, and it will still be there after your last one.', 'Economic dignity means people can earn a fair living, have a say in how AI changes their jobs, and keep their sense of worth when a job changes or ends. Many faith traditions speak to this. The Sabbath puts limits on work, and Catholic social teaching defends the dignity of workers.', 'In the 1850s, rabbis argued over machine-made matzah. One worried about the poor bakers who would lose their work, and another said the machines would make matzah cheaper for everyone. Rabbi Jason Weiner <a href="https://traditiononline.org/ai-automation-unemployment/">uses that debate</a> to think about AI and jobs today.', 'Some work produces something, like a report or a meal. Some work also forms us, like learning a craft or caring for someone over years. AI can speed up the first kind. The second kind only happens when we do it ourselves.'],
   'Jewish and Christian teaching sets aside a day of rest each week as a reminder that people are more than what they produce. Many traditions also honor work done with care as a way of serving others.',
   ['What part of your work would you miss most if a machine did it?','Who would you be if your job changed tomorrow?'],
   'Write down one thing you do at work that depends on knowing people well. Do more of it this week.', [('review','The performance reviews'),('coworker','The quiet shortcut')]),
  ('agents','When AI acts for you',
   ['AI agents take actions for you. They send emails, book appointments, pay bills and update files in your name. Used well, they take small chores off your plate and give you time back for people.',
    'Each task you hand over is still yours. If an agent sends the wrong message or pays the wrong bill, people will look to you, and they should. Before you let one act, decide what it may do alone and what it must ask you first.',
    'Agents also need access to do their work. That can mean your email, your calendar, your files or your money. Give each one only what its job needs, the way you’d give a house sitter only the key they need. Every few months, check what you’ve allowed and turn off what you no longer use.',
    'A thank-you, an apology or a word to someone who is grieving means more when it comes from you. Some messages are worth the extra time.'],
   'Several traditions describe people as stewards, responsible for what is placed in their care. Handing a task to a tool leaves the responsibility with you.',
   ['What have you let an AI tool do in your name this month?','Which tasks would you keep doing yourself, even if AI could save you time?'],
   'Open the settings for one AI tool you use and list what it can reach. Turn off anything it doesn’t need.', [('reply','The reply you didn’t send'),('review','The performance reviews')]),
  ('grief','Grief and remembering',
   ['When someone dies, AI can offer words for a card. It can even offer a chatbot that talks like the person you lost. Some of that can help. Some of it can keep grief from doing its slow work.',
    'Grief usually heals in company. People bring food and sit with you. They tell stories about the one who died. No tool can show up at the door with a casserole.'],
   'Many traditions surround mourners with people. Jewish families sit shiva for seven days and receive visitors at home. In many Muslim communities, neighbors bring meals to the family in the first days after a death.',
   ['Who could you sit with, or call, this week?','What would the person you lost want you to remember?','If you’re thinking about a digital recreation of someone, who could you talk it through with first?'],
   'Write down one story about someone you miss, and share it with a person who knew them.', [('condolence','The condolence note'),('voice','Grandma’s voice')]),
  ('caregiving','Caregiving and growing older',
   ['AI can remind someone to take their pills, call for help after a fall and read the mail out loud. For an older adult living alone, those tools can mean more years at home.',
    'They can also make it easier to visit less. A sensor can report that Dad got out of bed this morning. It can’t hear that he sounds lonely.',
    'Older adults have something to give here too. Many remember life before smartphones and can tell young people what was worth keeping. The <a href="conversations.html#g-grand">grandparents and grandchildren guide</a> can help start that talk.'],
   'Jews and Christians share the commandment to honor your father and mother (Exodus 20:12). The Quran asks children to treat aging parents with kindness and humility (17:23).',
   ['Where could technology ease the load for you or the person you care for?','Where does your presence matter most?'],
   'Pick one tool that saves you time, and spend that time with the person you care for.', [('checkin','The daily check-in')]),
  ('faith','Faith and spiritual questions',
   ['More people now bring questions about God, prayer and meaning to chatbots. AI can explain what a tradition teaches, find a passage or help you prepare for a class. It answers at any hour, and it never seems tired of you.',
    'It can’t know you, pray with you or walk with you through a hard season. It can also get a tradition wrong, or lean toward one view without saying so, as <a href="https://arxiv.org/abs/2605.22975">researchers have found</a>. Many people are wary here. In a <a href="https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/">Pew Research Center survey</a>, 73% of Americans said AI should play no role in advising people about their faith in God.',
    'Use AI the way you’d use a study guide. Take the deeper questions to people, like a pastor, rabbi, imam, teacher, spiritual director or trusted friend.', 'Some questions are brand new. Rabbi Shlomo Zuckier <a href="https://www.sourcesjournal.org/articles/using-artificial-intelligence-on-shabbat">asks whether AI agents may keep working for you on Shabbat</a>. He offers five ways to think it through, with no simple yes or no.'],
   'Many traditions teach that faith grows in community, in the Christian church, the Jewish minyan, the Buddhist sangha and among Muslims praying side by side. A chatbot can share information about a faith. It can’t share the life of one.',
   ['What faith question have I asked a chatbot lately, and why did I ask it there?','Who in my life could I ask instead, or as well?','How would I know if an answer bent my tradition?'],
   'Ask a chatbot one question about your faith. Then ask a person you trust the same question, and notice the difference.', [('prayer','The borrowed prayer'),('sermon','The Sunday sermon')]),
  ('fairness','Fairness and being judged by AI',
   ['AI now helps decide who gets a job interview, a loan or an apartment. When it learns from the past, it can repeat the past’s unfairness, and the people it judges often never find out.',
    'In 2018, Joy Buolamwini tested facial analysis tools from three big tech companies. They got the gender of light-skinned men wrong no more than 0.8% of the time. For darker-skinned women, the error rate reached <a href="https://news.mit.edu/2018/study-finds-gender-skin-type-bias-artificial-intelligence-systems-0212">34.7%</a>. That same year, Amazon dropped an AI hiring tool after it learned to mark down résumés that included the word “women’s,” as in “women’s chess club captain,” <a href="https://www.reuters.com/article/us-amazon-com-jobs-automation-insight/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women-idUSKCN1MK08G">Reuters reported</a>.',
    'You can ask questions when a machine helps decide something about you. Ask whether AI was used, ask to talk with a person and ask in writing if you can. The page on <a href="when-you-didnt-choose.html">when you didn’t choose the AI</a> has more.'],
   'The prophet Amos called for justice to “roll down like waters” (Amos 5:24). Many traditions teach that every person carries the same dignity, so a fair system has to work for the people at the edges too.',
   ['Has a decision about you ever felt unfair, with no one to explain it?','Whose faces and stories might be missing from the data?','Who in your community is most likely to be judged by a machine?'],
   'Next time you apply for something online, look for whether AI is used and how to reach a person.', [('review','The performance reviews')]),
  ('scams','Fakes and scams',
   ['AI makes it cheap to fake a voice, a face or a photo. Scammers can clone a loved one’s voice from a short clip and call with a fake emergency. They also use fake video calls, fake profiles and AI-written messages with no spelling mistakes to give them away. The <a href="https://www.ic3.gov/PSA/2024/PSA241203">FBI has warned</a> about all of these tricks.',
    'Your best defense is to slow down. Agree on a family code word that a caller has to know. If a call or message asks for money in a hurry, hang up and call back at a number you already have. Never send money, gift cards or cryptocurrency to someone you know only online or by phone.',
    'With photos and video, look for odd hands, eyes or teeth, shadows that don’t match and movement that seems off. Keep your accounts private, and limit how much of your voice and face you post. If you’ve been scammed, report it to the <a href="https://www.ic3.gov/">FBI’s Internet Crime Complaint Center</a>. Reporting it helps protect others.'],
   'Many traditions call us to protect people who are easy to take advantage of. Jesus told his followers to be “wise as serpents and innocent as doves” (Matthew 10:16). Caring for your neighbors includes warning them. A quick call to an older relative about these scams is a real act of love.',
   ['Does my family have a code word yet?','Who in my life is most likely to get one of these calls?','What would I do if a call sounded exactly like someone I love?'],
   'Tonight, agree on a family code word. Then call an older relative and tell them about voice-cloning scams.', []),
  ('datacenter','When a data center comes to your town',
   ['AI runs in data centers, huge buildings full of computers. They use a lot of electricity, and many use a lot of water. When one is planned near you, it can bring jobs and tax money. It can also bring noise, higher power bills and worries about water.',
    'In 2026 more neighbors started asking hard questions. Local pushback blocked or delayed at least 120 projects in the first half of the year, says <a href="https://datacenterwatch.org/q1-2026">Data Center Watch</a>. In a <a href="https://www.pewresearch.org/short-reads/2026/09/22/americans-views-of-data-centers-have-turned-more-negative/">Pew Research Center survey</a> last summer, about half of Americans said data centers are mostly bad for the environment, energy bills and life nearby. Only 4% said they are mostly good. People were more split on jobs and taxes.',
    'You have more say than you might think. In November, voters passed nearly all of the dozens of <a href="https://stateline.org/2026/11/04/voters-across-the-country-reject-data-centers">local ballot measures</a> to limit data centers. Most of them got on the ballot because neighbors gathered signatures.'],
   'The Bible says the earth belongs to God (Psalm 24:1) and places people in the garden “to work it and take care of it” (Genesis 2:15). Many traditions teach that land and water are held in trust for our neighbors and for those who come after us.',
   ['Who in your town would gain from a data center, and who would pay the cost?','Where does your town’s water come from?','Who makes the decision, and when is the next public meeting?'],
   'Find your city or county’s next planning meeting. Go with a neighbor, or read the notes together afterward.', []),
  ]),
'es': dict(k='Vida diaria', h='La IA en la vida diaria', p='Lecturas breves para los momentos en que la IA aparece en tu propia vida. Cada una termina con preguntas y algo para probar.',
  faith='Desde las tradiciones de fe', ask='Preguntas para pensar', tryit='Prueba esto', dl='¿Qué harías tú?',
  items=[
  ('friendship','La amistad y la soledad',
   ['Los compañeros de IA siempre están despiertos y nunca se cansan de ti. Para alguien que se siente solo, eso puede ser un verdadero consuelo. Hay personas que dicen que un chatbot las ayudó a pasar una noche difícil, y vale la pena escucharlas. Si te has encariñado con uno, no hay vergüenza en eso. Fíjate en lo que te da y en lo que no puede darte.', 'Un <a href="https://hai.stanford.edu/news/ai-companions-may-worsen-loneliness-for-vulnerable-users-stanford-study-finds">estudio de Stanford</a> (en inglés) con más de 1,100 personas que usan chatbots de compañía encontró que el uso intenso iba de la mano con menos bienestar en quienes tienen pocos amigos fuera de internet. A quienes su uso les parecía significativo les iba mejor. Los investigadores dicen que todavía están estudiando por qué.',
    'Un amigo, en cambio, te pide cosas. Se olvida de tu cumpleaños y luego te lo compensa. Te necesita a ti también. Esos pequeños costos son parte de lo que hace real una amistad, y un programa hecho para complacerte no puede compartirlos.',
    'Los psicólogos que estudian el apego dicen que las personas en quienes nos apoyamos influyen en lo seguros que nos sentimos al acercarnos a otros. Por eso vale la pena preguntarse si el tiempo con un chatbot te deja más dispuesto a llamar a un amigo, o menos.'],
   'La primera historia de la Biblia sobre las personas dice que no es bueno que el ser humano esté solo (Génesis 2:18). Muchas tradiciones ven la amistad como un regalo y como un deber que tenemos unos con otros.',
   ['¿Con quién hablas cuando algo sale mal?','¿Hay algún amigo al que llevas tiempo queriendo llamar?'],
   'Mándale hoy un mensaje a alguien solo para preguntarle cómo está.', [('latenight','La conversación de medianoche'),('reply','La respuesta que no enviaste')]),
  ('parenting','Padres y abuelos',
   ['Los niños se encuentran con la IA en aplicaciones de tareas, en juegos y en los teléfonos de sus amigos. No necesitas saber más que ellos. Necesitan un adulto que siga con curiosidad y mantenga viva la conversación.',
    'Muchas familias aún no han empezado esta conversación. En una <a href="https://www.pewresearch.org/internet/2026/02/24/what-parents-say-about-their-teens-ai-use/">encuesta del Pew Research Center</a> (en inglés), cerca de 4 de cada 10 padres de adolescentes dijeron que nunca habían hablado con sus hijos adolescentes sobre los chatbots. Además, los adolescentes los usan más de lo que creen sus padres. Casi dos de cada tres adolescentes dijeron que usan chatbots, mientras que cerca de la mitad de los padres creía que su hijo los usaba.',
    'Una pantalla no puede notar que un niño está callado en la cena, ni contarle la historia del día en que nació. Eso les toca a las personas que lo quieren.', 'Los niños se vuelven capaces haciendo cosas difíciles por sí mismos, como escribir un primer borrador desordenado, resolver un problema con un amigo o perderse y encontrar el camino de vuelta. Ahora la IA puede hacer muchas de esas cosas por ellos, así que vale la pena proteger algunas a propósito.',
    'Algunas aplicaciones están hechas para que los niños sigan deslizando la pantalla, y los tribunales empiezan a decirlo. En marzo, un jurado en Santa Fe concluyó que Meta dañó la <a href="https://www.npr.org/2026/03/24/g-s1-115019/new-mexico-meta-children-mental-health">salud mental y la seguridad</a> de los niños. Meta no está de acuerdo y planea apelar. En agosto, Meta aceptó pagar hasta 18,000 millones de dólares para cerrar una demanda de varios estados. También aceptó añadir límites, como un <a href="https://www.scientificamerican.com/article/meta-to-pay-18-billion-and-make-sweeping-app-changes-to-settle-social-media-harms-lawsuit/">máximo diario de dos horas</a> por defecto para menores de 18 años. En diciembre, Google aceptó que las <a href="https://www.edweek.org/technology/schools-win-google-lets-districts-disable-ai-without-losing-search/2026/12">escuelas puedan apagar la IA</a> en su buscador.'],
   'Muchas tradiciones dan a padres y abuelos la tarea de transmitir la fe y el carácter. La tradición judía pide a los padres que enseñen a sus hijos «estando en tu casa, y andando por el camino» (Deuteronomio 6:7).',
   ['¿Qué necesita de ti tu hijo o tu nieto que ninguna aplicación le puede dar?','¿Sabes qué herramientas de IA usa y para qué?','¿Le has preguntado a su escuela qué herramientas de IA usan los alumnos, y si los padres pueden apagarlas?','¿Qué límites te pones a ti mismo?'],
   'Pídele a un niño que te muestre una herramienta de IA que le guste. Deja que él sea el maestro.', [('homework','El ensayo de diez minutos'),('fake','La foto falsa')]),
  ('work','El trabajo, el propósito y la dignidad económica',
   ['La IA está cambiando muchos tipos de trabajo. Para mucha gente eso trae preocupación por el dinero, y otra más callada sobre si sus habilidades seguirán contando.',
    'Tu trabajo importa. Tu valor ya estaba antes de tu primer empleo, y seguirá ahí después del último.', 'La dignidad económica significa que las personas puedan ganarse la vida con justicia, opinar sobre cómo la IA cambia su trabajo y conservar su sentido de valor cuando un empleo cambia o termina. Muchas tradiciones de fe hablan de esto. El Shabat pone límites al trabajo, y la doctrina social católica defiende la dignidad de los trabajadores.', 'En la década de 1850, varios rabinos discutieron sobre la matzá hecha a máquina. Uno temía por los panaderos pobres que perderían su trabajo, y otro dijo que las máquinas abaratarían la matzá para todos. El rabino Jason Weiner <a href="https://traditiononline.org/ai-automation-unemployment/">usa ese debate</a> (en inglés) para pensar en la IA y el empleo hoy.', 'Hay trabajo que produce algo, como un informe o una comida. Hay trabajo que también nos forma, como aprender un oficio o cuidar a alguien durante años. La IA puede acelerar el primero. El segundo solo ocurre cuando lo hacemos nosotros mismos.'],
   'La enseñanza judía y cristiana aparta un día de descanso cada semana para recordar que las personas valen más que lo que producen. Muchas tradiciones también honran el trabajo bien hecho como una forma de servir a los demás.',
   ['¿Qué parte de tu trabajo extrañarías más si la hiciera una máquina?','¿Quién serías si tu trabajo cambiara mañana?'],
   'Anota una cosa que haces en el trabajo que depende de conocer bien a las personas. Hazla más esta semana.', [('review','Las evaluaciones de desempeño'),('coworker','El atajo silencioso')]),
  ('agents','Cuando la IA actúa por ti',
   ['Los agentes de IA realizan acciones por ti. Envían correos, agendan citas, pagan facturas y actualizan archivos en tu nombre. Bien usados, te quitan pequeñas tareas y te devuelven tiempo para las personas.',
    'Cada tarea que entregas sigue siendo tuya. Si un agente envía el mensaje equivocado o paga la factura equivocada, la gente te buscará a ti, y es justo. Antes de dejar que uno actúe, decide qué puede hacer por su cuenta y qué debe preguntarte primero.',
    'Los agentes también necesitan acceso para hacer su trabajo. Eso puede incluir tu correo, tu calendario, tus archivos o tu dinero. Dale a cada uno solo lo que su tarea necesita, como le darías a quien cuida tu casa solo la llave que le hace falta. Cada pocos meses, revisa lo que has permitido y desactiva lo que ya no usas.',
    'Un agradecimiento, una disculpa o unas palabras para alguien que está de duelo valen más cuando vienen de ti. Algunos mensajes merecen el tiempo extra.'],
   'Varias tradiciones describen a las personas como administradoras, responsables de lo que se les confía. Entregarle una tarea a una herramienta no te quita la responsabilidad.',
   ['¿Qué has dejado que una herramienta de IA haga en tu nombre este mes?','¿Qué tareas seguirías haciendo tú, aunque la IA pudiera ahorrarte tiempo?'],
   'Abre la configuración de una herramienta de IA que uses y anota a qué puede acceder. Desactiva lo que no necesita.', [('reply','La respuesta que no enviaste'),('review','Las evaluaciones de desempeño')]),
  ('grief','El duelo y la memoria',
   ['Cuando alguien muere, la IA puede ofrecer palabras para una tarjeta. Hasta puede ofrecer un chatbot que habla como la persona que perdiste. Algo de eso puede ayudar. Algo puede impedir que el duelo haga su lento trabajo.',
    'El duelo suele sanar en compañía. La gente trae comida y se sienta contigo. Cuenta historias de quien murió. Ninguna herramienta puede llegar a tu puerta con un guiso.'],
   'Muchas tradiciones rodean de personas a quienes están de luto. Las familias judías guardan la shivá durante siete días y reciben visitas en casa. En muchas comunidades musulmanas, los vecinos llevan comida a la familia en los primeros días después de una muerte.',
   ['¿Con quién podrías sentarte, o a quién podrías llamar, esta semana?','¿Qué querría la persona que perdiste que recordaras?','Si estás pensando en recrear digitalmente a alguien, ¿con quién podrías conversarlo primero?'],
   'Escribe una historia de alguien a quien extrañas y compártela con una persona que lo conoció.', [('condolence','La nota de pésame'),('voice','La voz de la abuela')]),
  ('caregiving','Cuidar a otros y envejecer',
   ['La IA puede recordarle a alguien que tome sus pastillas, pedir ayuda después de una caída y leer el correo en voz alta. Para una persona mayor que vive sola, esas herramientas pueden significar más años en casa.',
    'También pueden hacer más fácil visitar menos. Un sensor puede avisar que papá se levantó esta mañana. No puede oír que suena solo.',
    'Las personas mayores también tienen algo que dar. Muchas recuerdan la vida antes de los teléfonos inteligentes y pueden contarles a los jóvenes qué valía la pena conservar. La <a href="es-conversations.html#g-grand">guía para abuelos y nietos</a> puede ayudar a empezar esa conversación.'],
   'Judíos y cristianos comparten el mandamiento de honrar a tu padre y a tu madre (Éxodo 20:12). El Corán pide a los hijos tratar a sus padres ancianos con bondad y humildad (17:23).',
   ['¿Dónde podría la tecnología aliviar la carga para ti o para la persona que cuidas?','¿Dónde importa más tu presencia?'],
   'Elige una herramienta que te ahorre tiempo, y dedica ese tiempo a la persona que cuidas.', [('checkin','La llamada de cada mañana')]),
  ('faith','La fe y las preguntas espirituales',
   ['Cada vez más personas llevan a los chatbots sus preguntas sobre Dios, la oración y el sentido de la vida. La IA puede explicar lo que enseña una tradición, encontrar un pasaje o ayudarte a preparar una clase. Responde a cualquier hora y nunca parece cansarse de ti.',
    'No puede conocerte, orar contigo ni acompañarte en una temporada difícil. También puede equivocarse sobre una tradición, o inclinarse hacia una postura sin decirlo, como han <a href="https://arxiv.org/abs/2605.22975">encontrado investigadores</a> (en inglés). Muchas personas desconfían aquí. En una <a href="https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/">encuesta del Pew Research Center</a> (en inglés), el 73% de los estadounidenses dijo que la IA no debería tener ningún papel en aconsejar a las personas sobre su fe en Dios.',
    'Usa la IA como usarías una guía de estudio. Lleva las preguntas más profundas a personas, como un pastor, un rabino, un imán, un maestro, un director espiritual o un amigo de confianza.', 'Algunas preguntas son del todo nuevas. El rabino Shlomo Zuckier <a href="https://www.sourcesjournal.org/articles/using-artificial-intelligence-on-shabbat">se pregunta si los agentes de IA pueden seguir trabajando por ti en Shabat</a> (en inglés). Ofrece cinco maneras de pensarlo, sin un sí o un no sencillo.'],
   'Muchas tradiciones enseñan que la fe crece en comunidad, en la iglesia cristiana, el minián judío, la sangha budista y entre los musulmanes que oran hombro con hombro. Un chatbot puede compartir información sobre una fe. No puede compartir la vida de una.',
   ['¿Qué pregunta de fe le he hecho a un chatbot últimamente, y por qué se la hice ahí?','¿A quién en mi vida podría preguntarle en su lugar, o además?','¿Cómo sabría si una respuesta torció mi tradición?'],
   'Hazle a un chatbot una pregunta sobre tu fe. Luego hazle la misma pregunta a una persona de confianza, y nota la diferencia.', [('prayer','La oración prestada'),('sermon','El sermón del domingo')]),
  ('fairness','La justicia y ser juzgado por la IA',
   ['La IA ya ayuda a decidir quién consigue una entrevista de trabajo, un préstamo o un apartamento. Cuando aprende del pasado, puede repetir sus injusticias, y muchas veces las personas a quienes juzga nunca se enteran.',
    'En 2018, Joy Buolamwini probó herramientas de análisis facial de tres grandes empresas de tecnología. Se equivocaban con el género de los hombres de piel clara como mucho el 0.8% de las veces. Con las mujeres de piel más oscura, el error llegó al <a href="https://news.mit.edu/2018/study-finds-gender-skin-type-bias-artificial-intelligence-systems-0212">34.7%</a> (en inglés). Ese mismo año, Amazon dejó de usar una herramienta de IA para contratar después de que aprendiera a bajarles la nota a los currículos que incluían la palabra “women’s” (de mujeres), según <a href="https://www.reuters.com/article/us-amazon-com-jobs-automation-insight/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women-idUSKCN1MK08G">Reuters</a> (en inglés).',
    'Puedes hacer preguntas cuando una máquina ayuda a decidir algo sobre ti. Pregunta si se usó IA, pide hablar con una persona y hazlo por escrito si puedes. La página sobre <a href="es-when-you-didnt-choose.html">cuando no elegiste la IA</a> tiene más.'],
   'El profeta Amós pidió que la justicia corriera “como las aguas” (Amós 5:24). Muchas tradiciones enseñan que toda persona tiene la misma dignidad, así que un sistema justo tiene que funcionar también para quienes están en los márgenes.',
   ['¿Alguna vez una decisión sobre ti te pareció injusta, sin nadie que te la explicara?','¿Qué rostros e historias podrían faltar en los datos?','¿Quién en tu comunidad tiene más probabilidades de ser juzgado por una máquina?'],
   'La próxima vez que solicites algo en internet, fíjate si se usa IA y cómo llegar a una persona.', [('review','Las evaluaciones de desempeño')]),
  ('scams','Falsificaciones y estafas',
   ['La IA hace que sea barato falsificar una voz, una cara o una foto. Los estafadores pueden clonar la voz de un ser querido a partir de un clip corto y llamar con una emergencia falsa. También usan videollamadas falsas, perfiles falsos y mensajes escritos con IA, sin errores de ortografía que los delaten. El <a href="https://www.ic3.gov/PSA/2024/PSA241203">FBI ha advertido</a> sobre todos estos trucos (en inglés).',
    'Tu mejor defensa es ir más despacio. Acuerden en familia una palabra clave que quien llama tenga que saber. Si una llamada o un mensaje pide dinero con prisa, cuelga y devuelve la llamada a un número que ya tengas. Nunca envíes dinero, tarjetas de regalo ni criptomonedas a alguien que solo conoces en línea o por teléfono.',
    'En fotos y videos, fíjate en manos, ojos o dientes extraños, sombras que no coinciden y movimientos que parecen raros. Mantén tus cuentas privadas y limita cuánto de tu voz y tu cara publicas. Si fuiste víctima de una estafa, repórtala al <a href="https://www.ic3.gov/">Centro de Denuncias de Delitos por Internet del FBI</a> (en inglés). Reportarla ayuda a proteger a otros.'],
   'Muchas tradiciones nos piden proteger a quienes son fáciles de engañar. Jesús pidió a sus seguidores que fueran «astutos como serpientes y sencillos como palomas» (Mateo 10:16). Cuidar a tus vecinos incluye advertirles. Una llamada rápida a un familiar mayor sobre estas estafas es un verdadero acto de amor.',
   ['¿Ya tiene mi familia una palabra clave?','¿Quién en mi vida es más probable que reciba una de estas llamadas?','¿Qué haría si una llamada sonara exactamente como alguien que quiero?'],
   'Esta noche, acuerden una palabra clave en familia. Luego llama a un familiar mayor y cuéntale sobre las estafas que clonan voces.', []),
  ('datacenter','Cuando llega un centro de datos a tu pueblo',
   ['La IA funciona en centros de datos, edificios enormes llenos de computadoras. Usan mucha electricidad, y muchos usan mucha agua. Cuando se planea uno cerca de ti, puede traer empleos y dinero de impuestos. También puede traer ruido, facturas de luz más altas y preocupación por el agua.',
    'En 2026 más vecinos empezaron a hacer preguntas difíciles. La oposición local frenó o retrasó al menos 120 proyectos en la primera mitad del año, según <a href="https://datacenterwatch.org/q1-2026">Data Center Watch</a>. En una <a href="https://www.pewresearch.org/short-reads/2026/09/22/americans-views-of-data-centers-have-turned-more-negative/">encuesta del Pew Research Center</a> del verano pasado, cerca de la mitad de los estadounidenses dijo que los centros de datos son sobre todo malos para el medio ambiente, las facturas de energía y la vida cerca de ellos. Solo el 4% dijo que son sobre todo buenos. Las opiniones estaban más divididas sobre los empleos y los impuestos.',
    'Tienes más voz de lo que crees. En noviembre, los votantes aprobaron casi todas las decenas de <a href="https://stateline.org/2026/11/04/voters-across-the-country-reject-data-centers">medidas locales</a> para limitar los centros de datos. La mayoría llegó a la boleta porque los vecinos reunieron firmas.'],
   'La Biblia dice que la tierra es de Dios (Salmo 24:1) y pone a las personas en el jardín «para que lo cultivaran y lo cuidaran» (Génesis 2:15). Muchas tradiciones enseñan que la tierra y el agua se reciben en confianza, para los vecinos y para quienes vendrán después.',
   ['¿Quién ganaría con un centro de datos en tu pueblo, y quién pagaría el costo?','¿De dónde viene el agua de tu pueblo?','¿Quién toma la decisión, y cuándo es la próxima reunión pública?'],
   'Busca la próxima reunión de planificación de tu ciudad o condado. Ve con un vecino, o lean juntos las notas después.', []),
  ]),
}

DIL = {
'en': dict(k='What would you do?', h='What would you do?', p='Short stories about real choices with AI. None of them has one right answer. Read one on your own, or bring it to dinner or a small group and see where the talk goes.', touch='What it touches',
  items=[
  ('condolence','The condolence note','A friend has lost her husband. You don’t know what to say, so you ask a chatbot to write a message. The words it gives you are lovely, better than anything you think you could write.',
   ['What does your friend need from you right now?','Would it matter to her that AI wrote it?','What could you give her that a chatbot can’t?'],'Care and presence'),
  ('reply','The reply you didn’t send','Your AI assistant handles your email while you’re away. It answers a friend who wrote to say her father is in the hospital. The reply is warm and kind, and she thanks you for it. You never saw her message.',
   ['Should you tell her an assistant wrote it?','What would you want to say to her now, in your own words?','Which messages should your assistant never answer for you?'],'Honesty and friendship'),
  ('sermon','The Sunday sermon','You learn that your pastor often uses AI to help write sermons. Some of those sermons meant a lot to you.',
   ['Does knowing this change how you hear them?','What would you want your pastor to tell the congregation?'],'Trust and honesty'),
  ('latenight','The late-night conversation','Your adult daughter talks with an AI companion every night. She says it listens better than most people do.',
   ['What might she be getting from those talks?','How could you listen to her without judging?','Is there more room you could make for her in your week?'],'Loneliness and belonging'),
  ('homework','The ten-minute essay','Your 12-year-old finishes a history essay in ten minutes with help from AI. It comes back with an A.',
   ['What did they learn, and what did they skip?','How could you bring it up without making them feel caught?','What does their school say about AI?'],'Honesty and growing up'),
  ('review','The performance reviews','Your manager asks you to use AI to write yearly reviews for the six people on your team. It would save you two full days.',
   ['What would your team want to know about how their reviews were written?','Which parts would you write yourself?'],'Fairness and respect'),
  ('coworker','The quiet shortcut','A coworker you like uses AI to do much of her job. Her work is good, and she hasn’t told your boss.',
   ['Is this your business?','What would you want someone to do if it were you?','Does it change how you see your own work?'],'Honesty and loyalty'),
  ('voice','Grandma’s voice','An app offers to recreate your late grandmother’s voice from old videos so she can read bedtime stories to your kids.',
   ['What would your kids gain, and what might confuse them?','What would your grandmother have thought?','What other ways could you keep her voice alive in your family?'],'Memory and grief'),
  ('checkin','The daily check-in','Your father lives alone, two states away. A smart speaker could call him each morning and alert you if he doesn’t answer. He says he’d rather hear from you.',
   ['What is he really asking for?','How could the tool and your calls work together?'],'Care and dignity'),
  ('apology','The apology','You hurt a close friend. AI drafts an apology that says exactly the right things, in words you never would have found.',
   ['Would the apology still be yours?','What would your friend want to hear in your own voice?'],'Love and honesty'),
  ('prayer','The borrowed prayer','You can’t find the words to pray, so you ask a chatbot to write a prayer for you. It moves you.',
   ['Is a prayer you didn’t write still your prayer?','How is this different from praying with a prayer book?','Who could you pray with?'],'Faith and honesty'),
  ('fake','The fake photo','Your daughter comes home upset. A classmate used an AI app to make a fake photo of her, and it’s going around a group chat. It looks real. She begs you not to tell anyone, because she thinks that will make it worse.',['What does she need from you first?','Who else needs to know, and who should tell them?','How can you protect her without taking away her say?'],'Trust and protection'),
  ]),
'es': dict(k='¿Qué harías tú?', h='¿Qué harías tú?', p='Historias breves sobre decisiones reales con la IA. Ninguna tiene una sola respuesta correcta. Lee una por tu cuenta, o llévala a la cena o a un grupo pequeño y mira a dónde va la conversación.', touch='Lo que está en juego',
  items=[
  ('condolence','La nota de pésame','Una amiga perdió a su esposo. No sabes qué decirle, así que le pides a un chatbot que escriba un mensaje. Las palabras que te da son hermosas, mejores que cualquier cosa que crees que podrías escribir.',
   ['¿Qué necesita tu amiga de ti en este momento?','¿Le importaría saber que lo escribió la IA?','¿Qué le podrías dar tú que un chatbot no puede?'],'El cuidado y la presencia'),
  ('reply','La respuesta que no enviaste','Tu asistente de IA maneja tu correo mientras estás fuera. Le responde a una amiga que te escribió para contarte que su padre está en el hospital. La respuesta es cálida y amable, y ella te lo agradece. Tú nunca viste su mensaje.',
   ['¿Deberías decirle que la escribió un asistente?','¿Qué te gustaría decirle ahora, con tus propias palabras?','¿Qué mensajes no debería responder nunca tu asistente por ti?'],'Honestidad y amistad'),
  ('sermon','El sermón del domingo','Te enteras de que tu pastor usa la IA a menudo para escribir sus sermones. Algunos de esos sermones significaron mucho para ti.',
   ['¿Saberlo cambia cómo los escuchas?','¿Qué te gustaría que tu pastor le dijera a la congregación?'],'La confianza y la honestidad'),
  ('latenight','La conversación de medianoche','Tu hija adulta habla todas las noches con un compañero de IA. Dice que la escucha mejor que la mayoría de la gente.',
   ['¿Qué podría estar encontrando en esas conversaciones?','¿Cómo podrías escucharla sin juzgarla?','¿Podrías hacerle más espacio en tu semana?'],'La soledad y la pertenencia'),
  ('homework','El ensayo de diez minutos','Tu hijo de 12 años termina un ensayo de historia en diez minutos con ayuda de la IA. Le ponen la nota más alta.',
   ['¿Qué aprendió y qué se saltó?','¿Cómo podrías hablarlo sin que se sienta descubierto?','¿Qué dice su escuela sobre la IA?'],'La honestidad y el crecer'),
  ('review','Las evaluaciones de desempeño','Tu jefa te pide que uses la IA para escribir las evaluaciones anuales de las seis personas de tu equipo. Te ahorraría dos días completos.',
   ['¿Qué querría saber tu equipo sobre cómo se escribieron sus evaluaciones?','¿Qué partes escribirías tú?'],'La justicia y el respeto'),
  ('coworker','El atajo silencioso','Una compañera de trabajo que te cae bien usa la IA para hacer gran parte de su trabajo. Lo hace bien, y no se lo ha dicho a tu jefe.',
   ['¿Es asunto tuyo?','¿Qué querrías que alguien hiciera si fueras tú?','¿Cambia cómo ves tu propio trabajo?'],'La honestidad y la lealtad'),
  ('voice','La voz de la abuela','Una aplicación ofrece recrear la voz de tu abuela, que ya murió, a partir de videos viejos para que les lea cuentos a tus hijos antes de dormir.',
   ['¿Qué ganarían tus hijos y qué los podría confundir?','¿Qué habría pensado tu abuela?','¿De qué otras formas podrías mantener viva su voz en tu familia?'],'La memoria y el duelo'),
  ('checkin','La llamada de cada mañana','Tu papá vive solo, lejos de ti. Un altavoz inteligente podría llamarlo cada mañana y avisarte si no contesta. Él dice que prefiere saber de ti.',
   ['¿Qué te está pidiendo en realidad?','¿Cómo podrían trabajar juntas la herramienta y tus llamadas?'],'El cuidado y la dignidad'),
  ('apology','La disculpa','Lastimaste a un amigo cercano. La IA te redacta una disculpa que dice exactamente lo correcto, con palabras que tú nunca habrías encontrado.',
   ['¿Seguiría siendo tuya la disculpa?','¿Qué querría escuchar tu amigo con tu propia voz?'],'El amor y la honestidad'),
  ('prayer','La oración prestada','No encuentras las palabras para orar, así que le pides a un chatbot que escriba una oración para ti. Te conmueve.',
   ['¿Una oración que no escribiste sigue siendo tu oración?','¿En qué se diferencia de orar con un libro de oraciones?','¿Con quién podrías orar?'],'La fe y la honestidad'),
  ('fake','La foto falsa','Tu hija llega a casa alterada. Un compañero de clase usó una aplicación de IA para hacer una foto falsa de ella, y está circulando en un chat de grupo. Parece real. Ella te ruega que no se lo digas a nadie, porque cree que eso lo empeorará.',['¿Qué necesita ella de ti primero?','¿Quién más necesita saberlo, y quién debería decírselo?','¿Cómo puedes protegerla sin quitarle la palabra?'],'Confianza y protección'),
  ]),
}

PRA = {
'en': dict(think='<b>Think first.</b> Wisdom lives in people. It comes from years of living, from hands that have held a newborn or a dying friend, and from habits practiced until they become part of us. AI has read about these things. It hasn’t lived them. So before you ask AI anything that matters, jot down what you already think and what you actually want. Then use its answer to check or stretch your thinking, and make the final call yourself.', k='Practices', h='Practices for being human', p='Our habits shape who we become. These are small things anyone can do, whatever you believe. Many of them add a little friction on purpose, because the slow and effortful parts of life are often where we grow. Some people now call this friction-maxxing, and <a href="https://www.bbc.com/future/article/20260227-can-friction-maxxing-fix-your-focus">BBC Future</a> looked at whether it can help people focus. Each one has deep roots in faith traditions. Pick one and try it this week.',
  note='These practices belong to living traditions. If you take one up, learn a little about where it comes from.',
  roots='Where it comes from',
  items=[
  ('Attention','Take a walk without your phone. Notice what you usually miss.','Walking prayer and walking meditation are old practices in Christian and Buddhist life.'),
  ('Presence','Share a meal with someone, with every screen out of sight.','Jewish families share a meal at the Shabbat table, Christians break bread together, and Muslims share iftar during Ramadan.'),
  ('Rest','Set aside a day, or even a few hours, each week away from screens.','The Jewish Sabbath sets apart one day in seven for rest, and many Christians keep a day of rest too.'),
  ('Silence','Sit for five minutes without looking for an answer or filling the quiet.','Quaker worship begins in shared silence. Christian centering prayer and Buddhist meditation also make room for quiet.'),
  ('Making','Make something with your hands. Bake, fix, sew, draw or build.','Many traditions see careful work as a way to take part in creation. The Shakers treated everyday work as a form of prayer.'),
  ('Memory','Ask an older person to tell you a story from their childhood.','At Passover, Jewish families retell the story of leaving Egypt so the next generation will know it (Exodus 13:8).'),
  ('Service','Do something for a neighbor without being asked.','Sikh gurdwaras serve a free meal, called langar, to anyone who comes. Jewish, Christian and Muslim teaching all call for care of the neighbor.'),
  ('Wonder','Spend time outdoors without taking a single picture.','The Psalms are full of people stopping to notice the sky, the sea and the hills (Psalm 19:1).'),
  ('Gratitude','Write someone a thank-you note by hand.','Jewish teaching encourages saying a hundred blessings a day. Muslims say “Alhamdulillah,” praise be to God, many times a day.'),
  ('Welcome','Share a meal with someone whose life is different from yours.','Abraham and Sarah welcoming three strangers is a story Jews, Christians and Muslims share (Genesis 18, Quran 51:24).'),
  ('Review','Before bed, look back on your day. Notice where AI helped and where it pulled you away from people. Once a month, also look at what your AI tools now do for you without asking, and take back anything you want to do yourself.','The Examen, taught by Saint Ignatius of Loyola, is a short nightly prayer for looking back on the day with gratitude and honesty.'),
  ('Study together','Read something hard with a partner, and talk it through without asking AI.','Jewish learning often happens in chavruta, two people reading a text side by side and questioning each other.'),
  ('Gathering','Go to a service, meeting or meal in person this week, and stay to talk afterward.','Many traditions treat gathering in person as part of faith itself. Muslims meet for Friday prayers, Buddhists practice together in a sangha, Jews pray in a minyan and Christians gather for worship.'),
  ('Notice','When something about AI or the news stirs you up, pause. Notice where you feel it in your body, like a tight jaw, a knot in your stomach or shallow breathing. Take three slow breaths before you decide what to do.','Many traditions treat the body as a teacher. A psalm calls us to be still, Buddhists pay close attention to the body, and Quakers worship in shared quiet.'),
  ('Imagine','Spend ten minutes picturing something you hope to make, fix or change, in as much detail as you can, before you search or ask AI. Good ideas often join things that already exist. The writer <a href="https://www.penguinrandomhouse.com/books/299687/where-good-ideas-come-from-by-steven-johnson/">Steven Johnson</a> points out that Gutenberg borrowed the screw press from winemaking to build his printing press.','In Ignatian prayer, people imagine themselves inside a Gospel story, using all five senses.'),
  ]),
'es': dict(think='<b>Piensa primero.</b> La sabiduría vive en las personas. Viene de años de vida, de manos que han sostenido a un recién nacido o a un amigo que muere, y de hábitos practicados hasta volverse parte de nosotros. La IA ha leído sobre estas cosas. No las ha vivido. Por eso, antes de preguntarle a la IA algo importante, anota lo que ya piensas y lo que de verdad quieres. Luego usa su respuesta para revisar o ampliar lo que piensas, y toma tú la decisión final.', k='Prácticas', h='Prácticas para ser humanos', p='Nuestros hábitos forman a la persona en que nos convertimos. Estas son cosas pequeñas que cualquiera puede hacer, crea lo que crea. Muchas añaden un poco de fricción a propósito, porque las partes lentas y costosas de la vida suelen ser donde crecemos. Algunas personas ahora lo llaman friction-maxxing, y <a href="https://www.bbc.com/future/article/20260227-can-friction-maxxing-fix-your-focus">BBC Future</a> (en inglés) analizó si puede ayudar a concentrarse. Cada una tiene raíces profundas en las tradiciones de fe. Elige una y pruébala esta semana.',
  note='Estas prácticas pertenecen a tradiciones vivas. Si adoptas una, aprende un poco sobre su origen.',
  roots='De dónde viene',
  items=[
  ('Atención','Sal a caminar sin el teléfono. Fíjate en lo que sueles pasar por alto.','La oración caminando y la meditación caminando son prácticas antiguas en la vida cristiana y budista.'),
  ('Presencia','Comparte una comida con alguien, con todas las pantallas fuera de la vista.','Las familias judías comparten la mesa del Shabat, los cristianos parten el pan juntos y los musulmanes comparten el iftar durante el Ramadán.'),
  ('Descanso','Aparta un día, o aunque sea unas horas, cada semana lejos de las pantallas.','El Shabat judío aparta un día de cada siete para descansar, y muchos cristianos también guardan un día de descanso.'),
  ('Silencio','Siéntate cinco minutos sin buscar una respuesta y sin llenar el silencio.','El culto cuáquero comienza en un silencio compartido. La oración centrante cristiana y la meditación budista también le hacen espacio a la quietud.'),
  ('Hacer con las manos','Haz algo con tus manos. Hornea, repara, cose, dibuja o construye.','Muchas tradiciones ven el trabajo cuidadoso como una forma de participar en la creación. Los shakers trataban el trabajo diario como una forma de oración.'),
  ('Memoria','Pídele a una persona mayor que te cuente una historia de su infancia.','En la Pascua judía, las familias vuelven a contar la salida de Egipto para que la próxima generación la conozca (Éxodo 13:8).'),
  ('Servicio','Haz algo por un vecino sin que te lo pida.','Los templos sijs, llamados gurdwaras, sirven una comida gratuita, el langar, a quien llegue. La enseñanza judía, cristiana y musulmana pide cuidar al prójimo.'),
  ('Asombro','Pasa un rato al aire libre sin tomar ni una foto.','Los Salmos están llenos de personas que se detienen a mirar el cielo, el mar y los montes (Salmo 19:1).'),
  ('Gratitud','Escríbele a alguien una nota de agradecimiento a mano.','La enseñanza judía anima a decir cien bendiciones al día. Los musulmanes dicen «Alhamdulillah», alabado sea Dios, muchas veces al día.'),
  ('Hospitalidad','Comparte una comida con alguien cuya vida es distinta de la tuya.','Abraham y Sara recibiendo a tres desconocidos es una historia que comparten judíos, cristianos y musulmanes (Génesis 18, Corán 51:24).'),
  ('Repaso','Antes de dormir, repasa tu día. Fíjate dónde te ayudó la IA y dónde te alejó de las personas. Una vez al mes, mira también qué hacen ahora tus herramientas de IA por ti sin preguntarte, y recupera lo que quieras hacer tú.','El examen, que enseñó san Ignacio de Loyola, es una breve oración nocturna para repasar el día con gratitud y honestidad.'),
  ('Estudiar juntos','Lee algo difícil con otra persona y conversen sobre ello sin preguntarle a la IA.','En la tradición judía se estudia a menudo en jevruta: dos personas leen un texto lado a lado y se hacen preguntas.'),
  ('Reunirse','Ve esta semana en persona a un servicio, una reunión o una comida, y quédate a conversar después.','Muchas tradiciones ven el reunirse en persona como parte de la fe. Los musulmanes se juntan para la oración del viernes, los budistas practican juntos en una sangha, los judíos rezan en un minián y los cristianos se reúnen para el culto.'),
  ('Notar','Cuando algo sobre la IA o las noticias te inquiete, haz una pausa. Fíjate en qué parte del cuerpo lo sientes, como la mandíbula tensa, un nudo en el estómago o la respiración corta. Respira lento tres veces antes de decidir qué hacer.','Muchas tradiciones ven el cuerpo como maestro. Un salmo nos llama a estar quietos, los budistas prestan mucha atención al cuerpo y los cuáqueros celebran su culto en silencio compartido.'),
  ('Imaginar','Dedica diez minutos a imaginar algo que quieres hacer, arreglar o cambiar, con todo el detalle que puedas, antes de buscar o de preguntarle a la IA. Las buenas ideas suelen unir cosas que ya existen. El escritor <a href="https://www.penguinrandomhouse.com/books/299687/where-good-ideas-come-from-by-steven-johnson/">Steven Johnson</a> (en inglés) cuenta que Gutenberg tomó la prensa de tornillo que se usaba para hacer vino y con ella creó la imprenta.','En la oración ignaciana, las personas se imaginan dentro de una historia del Evangelio, con los cinco sentidos.'),
  ]),
}

CONV = {
'en': dict(k='Talk together', h='Conversation guides', p='Guides you can use at a kitchen table or in a library. Print one and bring it along. No preparation needed.', print='Download this guide to print',
  guides=[
  ('g-dinner','Twelve conversations for the dinner table','One question a night. Everyone gets a turn, and nobody has to have the right answer. Phones stay in another room.',
   [('',['What’s something you did this week that a machine couldn’t have done?','When did someone really listen to you lately?','If a robot could do one chore for you forever, which would you pick?','What’s a skill you hope you never stop practicing?','Have you ever been fooled by a fake photo or video? How did you find out?','Who would you call if you had a bad day?','Is it okay to have AI write a birthday card? Why or why not?','What makes a friend a friend?','What’s one thing our family should always do without screens?','If you could ask God, or the universe, one question about AI, what would it be?','What’s something an older person taught you that you still use?','What are you grateful for today?'])],
   'Let the youngest person answer first, and share your own answer too.'),
  ('g-grand','Grandparents and grandchildren','Grandparents remember life before smartphones, and grandchildren know today’s tools, so each one has something to teach. Plan an hour together, in person or on a video call.',
   [('The grandparent asks',['What do you use AI for?','Can you show me how it works?','What do you like about it, and what bugs you?']),
    ('The grandchild asks',['What did you do for fun when you were my age?','How did you find answers before the internet?','What’s something you made with your hands that you’re proud of?','What do you hope I never forget?'])],
   'Ask an AI tool a question about your family’s hometown. Then the grandparent says what it got wrong, or what it left out.'),
  ('g-mixed','Families who don’t share the same beliefs','Many families include people who pray and people who don’t, or people from different traditions. AI is a good topic to share, because everyone has a stake in it. Agree to listen more than you argue, and leave room for different reasons.',
   [('',['What do you want to protect about being human?','Where does your sense of right and wrong come from?','Is there anything you think AI should never do?','What would you want a grandchild to learn from you?','Where do our answers overlap?'])],
   'Write down the values you share and put the list where you’ll see it.'),
  ('g-youth','A youth group session on AI','A 45-minute plan for a youth group or class. Students do most of the talking. Leaders listen and ask follow-up questions.',
   [('Open, 10 minutes',['Where did you use AI this week?','What’s something you’d never want AI to do for you?']),
    ('Story, 20 minutes',['Read “The ten-minute essay” or “The late-night conversation” from What would you do? out loud.','In small groups, talk through its questions. What would you do, and why?']),
    ('Close, 15 minutes',['Each person names one thing they want to keep doing themselves.','Pray or sit in silence for two minutes, with phones put away.'])],
   'Ask two students to plan and lead the next session.'),
  ('g-youth2','A youth group session on prayer and phones','A second 45-minute plan, about attention and prayer. Students try a short practice together and talk about what pulls them away.',
   [('Open, 10 minutes',['How many times do you think you checked your phone today?','When do you feel most at peace?']),
    ('Practice, 15 minutes',['Everyone puts phones in a basket.','Sit in silence for three minutes, then read a short prayer or passage aloud together.','Talk about what it was like to sit without a screen.']),
    ('Close, 20 minutes',['Read “The borrowed prayer” from What would you do? and talk through its questions.','Each person picks one time this week to pray or sit quietly without a phone.'])],
   'Start the next session by asking how that quiet time went.'),
  ('g-leaders','A meeting guide for church leaders','For clergy, vestries, boards and staff. Use it at your next meeting to start the conversation and agree on a few limits.',
   [('Ask together',['Where is AI already used in our office, classes and communications?','What should never go into an AI tool, like pastoral care notes or prayer requests?','Who in our community is most likely to be hurt or left out?']),
    ('Decide together',['What should stay human here, such as preaching, pastoral care and praying with people?','Will we say when AI helped with something we publish?','Who will keep learning and report back to us?'])],
   'Next, work through the checklist with your board and share the Speak up together guide with your congregation.'),
  ]),
'es': dict(k='Conversar juntos', h='Guías para conversar', p='Guías para usar en la mesa de la cocina o en una biblioteca. Imprime una y llévala. No hace falta preparar nada.', print='Descargar esta guía para imprimir',
  guides=[
  ('g-dinner','Doce conversaciones para la mesa','Una pregunta por noche. Todos tienen su turno, y nadie tiene que dar la respuesta correcta. Los teléfonos se quedan en otro cuarto.',
   [('',['¿Qué hiciste esta semana que una máquina no habría podido hacer?','¿Cuándo fue la última vez que alguien te escuchó de verdad?','Si un robot pudiera hacer para siempre una tarea de la casa por ti, ¿cuál elegirías?','¿Qué habilidad esperas no dejar nunca de practicar?','¿Alguna vez te engañó una foto o un video falso? ¿Cómo te diste cuenta?','¿A quién llamarías si tuvieras un mal día?','¿Está bien que la IA escriba una tarjeta de cumpleaños? ¿Por qué sí o por qué no?','¿Qué hace que un amigo sea un amigo?','¿Qué cosa debería hacer siempre nuestra familia sin pantallas?','Si pudieras hacerle a Dios, o al universo, una pregunta sobre la IA, ¿cuál sería?','¿Qué te enseñó una persona mayor que todavía usas?','¿Por qué estás agradecido hoy?'])],
   'Deja que la persona más joven conteste primero, y comparte también tu respuesta.'),
  ('g-grand','Abuelos y nietos','Los abuelos recuerdan la vida antes de los teléfonos inteligentes, y los nietos conocen las herramientas de hoy, así que cada uno tiene algo que enseñar. Planeen una hora juntos, en persona o por videollamada.',
   [('El abuelo pregunta',['¿Para qué usas la IA?','¿Me enseñas cómo funciona?','¿Qué te gusta de ella y qué te molesta?']),
    ('El nieto pregunta',['¿Qué hacías para divertirte cuando tenías mi edad?','¿Cómo encontrabas respuestas antes de internet?','¿Qué hiciste con tus manos que te enorgullezca?','¿Qué esperas que yo nunca olvide?'])],
   'Háganle a una herramienta de IA una pregunta sobre el pueblo de su familia. Luego el abuelo dice en qué se equivocó o qué dejó fuera.'),
  ('g-mixed','Familias que no comparten las mismas creencias','Muchas familias incluyen a personas que oran y a personas que no, o a personas de distintas tradiciones. La IA es un buen tema para compartir, porque a todos nos afecta. Pónganse de acuerdo en escuchar más de lo que discuten, y dejen espacio para razones distintas.',
   [('',['¿Qué quieres proteger de lo que significa ser humano?','¿De dónde viene tu sentido del bien y del mal?','¿Hay algo que crees que la IA nunca debería hacer?','¿Qué querrías que un nieto aprendiera de ti?','¿En qué se parecen nuestras respuestas?'])],
   'Escriban los valores que comparten y pongan la lista donde la vean.'),
  ('g-youth','Una sesión sobre la IA para un grupo de jóvenes','Un plan de 45 minutos para un grupo de jóvenes o una clase. Los estudiantes hablan la mayor parte del tiempo. Los líderes escuchan y hacen preguntas de seguimiento.',
   [('Para empezar, 10 minutos',['¿Dónde usaste la IA esta semana?','¿Qué es algo que nunca querrías que la IA hiciera por ti?']),
    ('Una historia, 20 minutos',['Lean en voz alta “El ensayo de diez minutos” o “La conversación de medianoche” de ¿Qué harías tú?','En grupos pequeños, conversen sobre sus preguntas. ¿Qué harías tú, y por qué?']),
    ('Para cerrar, 15 minutos',['Cada persona nombra algo que quiere seguir haciendo por sí misma.','Oren o hagan silencio dos minutos, con los teléfonos guardados.'])],
   'Pídanles a dos estudiantes que planeen y dirijan la próxima sesión.'),
  ('g-youth2','Una sesión para jóvenes sobre la oración y el teléfono','Un segundo plan de 45 minutos, sobre la atención y la oración. Los estudiantes prueban juntos una práctica breve y conversan sobre lo que los distrae.',
   [('Para empezar, 10 minutos',['¿Cuántas veces crees que miraste el teléfono hoy?','¿Cuándo sientes más paz?']),
    ('Práctica, 15 minutos',['Todos ponen el teléfono en una canasta.','Hagan silencio tres minutos y luego lean juntos en voz alta una oración o un pasaje breve.','Conversen sobre cómo fue estar sin pantalla.']),
    ('Para cerrar, 20 minutos',['Lean “La oración prestada” de ¿Qué harías tú? y conversen sobre sus preguntas.','Cada persona elige un momento de esta semana para orar o estar en silencio sin el teléfono.'])],
   'Empiecen la próxima sesión preguntando cómo les fue ese rato de silencio.'),
  ('g-leaders','Una guía de reunión para líderes de iglesia','Para clérigos, juntas parroquiales, consejos y personal. Úsenla en su próxima reunión para empezar la conversación y acordar algunos límites.',
   [('Pregunten juntos',['¿Dónde se usa ya la IA en nuestra oficina, nuestras clases y nuestras comunicaciones?','¿Qué nunca debería entrar en una herramienta de IA, como notas de acompañamiento pastoral o peticiones de oración?','¿Quién en nuestra comunidad tiene más probabilidades de salir lastimado o quedar fuera?']),
    ('Decidan juntos',['¿Qué debe seguir siendo humano aquí, como la predicación, el acompañamiento pastoral y orar con las personas?','¿Diremos cuándo la IA ayudó con algo que publicamos?','¿Quién seguirá aprendiendo y nos contará lo que encuentre?'])],
   'Después, repasen la lista con su consejo y compartan la guía Alcemos la voz juntos (en inglés) con su congregación.'),
  ]),
}

# Practice photos (Unsplash, hotlinked as Unsplash asks). slug -> (photo id, photographer, username, photo page slug)
PPH = {
 'attention':('photo-1617543414010-212c4537604d','Yana','yana_bjorn','white-ceramic-teacup-on-white-ceramic-saucer-bhKdRjYJ1CA'),
 'presence':('photo-1640037984424-ac1a02cb742a','CURVD®','curvd','two-people-holding-cups-of-coffee-on-top-of-a-wooden-table-4HI77_VE1Nk'),
 'rest':('photo-1673901506717-8e1d76b746c7','Rachel Cromer','rachelmcromer','a-hammock-hanging-between-two-trees-in-a-park-rumqorJo2kA'),
 'silence':('photo-1769088508143-7f3f711877ee','Tomás Robertson','tomasrobertson','5RVD_tgylJg'),
 'making':('photo-1607556671927-78a6605e290b','Earl Wilcox','earl_plannerzone','iUbsw_VOkbM'),
 'memory':('photo-1453828423292-392a660a502f','Roman Kraft','iamromankraft','7sPg5OLfExc'),
 'service':('photo-1736240843906-f9e8b782112e','Symie Design','symie89','a-group-of-people-in-a-kitchen-preparing-food-RF-2okz8yVo'),
 'wonder':('photo-1519681393784-d120267933ba','Benjamin Voros','vorosbenisop','phIFdC6lA4E'),
 'gratitude':('photo-1641484565801-0a01629e63a3','Gustavo Sánchez','gustavo0351','bMuzlborr0M'),
 'welcome':('photo-1516496467564-9b9a60a06bbd','Luke van Zyl','lukevz','WbUcuJNkSAY'),
 'review':('photo-1608459729189-6355b04088bc','Cartoons Plural','asobarks','brown-wooden-handle-on-brown-wooden-table-RqHz-ZLgHbU'),
 'study':('photo-1585066437544-6ca9b0e5bf1f','Gunnar Ridderström','gunnarridder','srTwM4rqXcU'),
 'gathering':('local:images/practice-gathering.jpg','khezez','','https://www.pexels.com/photo/36799068/'),
 'imagine':('local:images/practice-imagine.jpg','','','https://www.pexels.com/photo/3769013/'),
 'notice':('pexels:8795388','Anastasia Shuraeva','','https://www.pexels.com/photo/person-s-hands-on-his-chest-8795388/'),
}
def pfig(slug, lang, w=720, h=405, cls='ph prph'):
    pid, name, user, page = PPH[slug]
    X = ' target="_blank" rel="noopener"'
    if pid.startswith('pexels:'):
        n = pid[7:]; lab = 'Foto' if lang == 'es' else 'Photo'
        return (f'<figure class="{cls}"><img src="https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&cs=tinysrgb&w={w}&h={h}&fit=crop" alt="" loading="lazy" width="{w}" height="{h}">'
                f'<figcaption>{lab}: {name} / <a href="{page}"{X}>Pexels</a></figcaption></figure>')
    if pid.startswith('local:'):
        lab = 'Foto' if lang == 'es' else 'Photo'
        if not name and not page:
            return f'<figure class="{cls}"><img src="{pid[6:]}" alt="" loading="lazy" width="{w}" height="{h}"></figure>'
        if not name:
            return (f'<figure class="{cls}"><img src="{pid[6:]}" alt="" loading="lazy" width="{w}" height="{h}">'
                    f'<figcaption>{lab}: <a href="{page}"{X}>Pexels</a></figcaption></figure>')
        return (f'<figure class="{cls}"><img src="{pid[6:]}" alt="" loading="lazy" width="{w}" height="{h}">'
                f'<figcaption>{lab}: {name} / <a href="{page}"{X}>Pexels</a></figcaption></figure>')
    who = f'<a href="https://unsplash.com/@{user}?utm_source=human_and_faithful&utm_medium=referral"{X}>{name}</a>' if user else name
    lab = 'Foto' if lang == 'es' else 'Photo'
    return (f'<figure class="{cls}"><img src="https://images.unsplash.com/{pid}?w={w}&h={h}&fit=crop&auto=format&q=70" alt="" loading="lazy" width="{w}" height="{h}">'
            f'<figcaption>{lab}: {who} / <a href="https://unsplash.com/photos/{page}?utm_source=human_and_faithful&utm_medium=referral"{X}>Unsplash</a></figcaption></figure>')

import guides_new as GN
for _l in ('en', 'es'):
    if not any(g[0] == 'g-keep' for g in CONV[_l]['guides']):
        CONV[_l]['guides'] += [(g, GN.G[g][_l]['title'], GN.G[g][_l]['intro'], [(None, GN.G[g][_l]['qs'])], GN.G[g][_l]['tryit']) for g in GN.ORDER]
CONV['en']['p'] = 'Thirty free guides for talking about AI with the people you love, work with and live near. Each one prints on two pages. No preparation needed.'
CONV['es']['p'] = 'Treinta guías gratuitas para conversar sobre la IA con las personas que quieres, con quienes trabajas y con tus vecinos. Cada una se imprime en dos páginas. No hace falta preparar nada.'
GFILES = {'g-dinner': 'dinner-table', 'g-grand': 'grandparents-and-grandchildren', 'g-mixed': 'families-with-different-beliefs',
          'g-youth': 'youth-group-session-on-ai', 'g-youth2': 'youth-group-session-on-prayer-and-phones', 'g-leaders': 'start-for-faith-leaders',
          'g-keep': 'things-we-will-keep-human', 'g-growing': 'growing-up-human', 'g-chatfriend': 'when-a-chatbot-becomes-a-friend',
          'g-workchange': 'who-am-i-if-my-work-changes', 'g-human': 'what-makes-us-human', 'g-real': 'whats-real-anymore',
          'g-agreement': 'our-family-ai-agreement', 'g-wisdom': 'what-wisdom-will-we-pass-on', 'g-sayno': 'the-freedom-to-say-no',
          'g-leading': 'leading-humans-in-an-age-of-ai',
          'g-kitchen': 'ai-at-the-kitchen-table', 'g-trust': 'what-should-we-trust', 'g-lonely': 'showing-up-for-someone-who-is-lonely',
          'g-figure': 'what-i-want-to-figure-out-for-myself', 'g-uncertain': 'making-peace-with-an-uncertain-future',
          'g-beginner': 'becoming-a-beginner-again', 'g-goodlife': 'what-does-a-good-life-look-like-now',
          'g-smallthings': 'faithfulness-in-the-small-things', 'g-mystery': 'making-room-for-mystery', 'g-handover': 'what-are-we-handing-over',
          'g-leftbehind': 'who-gets-left-behind', 'g-neighbors': 'neighbors-with-a-voice', 'g-savingtime': 'what-are-we-saving-time-for', 'g-differ': 'when-we-see-ai-differently'}
def GPDF(gid, lang): return f'files/{"es-" if lang == "es" else ""}guide-{GFILES[gid]}.pdf'
READ_GUIDES = {'parenting': ['g-agreement', 'g-growing', 'g-dinner'], 'friendship': ['g-chatfriend', 'g-lonely'], 'faith': ['g-mixed', 'g-human'], 'scams': ['g-trust', 'g-grand'], 'caregiving': ['g-lonely', 'g-wisdom'], 'work': ['g-workchange', 'g-leading'], 'fairness': ['g-sayno']}
STORY_GUIDE = {'fake': 'g-real', 'condolence': 'g-dinner', 'reply': 'g-handover', 'voice': 'g-grand', 'checkin': 'g-mixed', 'homework': 'g-youth', 'latenight': 'g-youth', 'prayer': 'g-youth2', 'sermon': 'g-leaders'}
GCHIP = {'en': {'g-dinner': 'Family dinner', 'g-grand': 'Grandparents and grandkids', 'g-mixed': 'Mixed beliefs', 'g-youth': 'Youth group on AI', 'g-youth2': 'Youth group on prayer', 'g-leaders': 'Church leaders'},
         'es': {'g-dinner': 'Cena en familia', 'g-grand': 'Abuelos y nietos', 'g-mixed': 'Creencias distintas', 'g-youth': 'Jóvenes y la IA', 'g-youth2': 'Jóvenes y la oración', 'g-leaders': 'Líderes de iglesia'}}
GUI = {'en': dict(talk='Talk about it', used='Used in', who='Who’s at the table?', guide=' guide'),
       'es': dict(talk='Conversen sobre esto', used='Se usa en', who='¿Quiénes están en la mesa?', guide='')}
def gname(gid, lang):
    return [g for g in CONV[lang]['guides'] if g[0] == gid][0][1]
SL = ['attention', 'presence', 'rest', 'silence', 'making', 'memory', 'service', 'wonder', 'gratitude', 'welcome', 'review', 'study', 'gathering', 'notice', 'imagine']
LPR = {'fairness':6,'friendship':9,'parenting':5,'work':10,'grief':5,'caregiving':6,'faith':12,'scams':6,'datacenter':7}
LPRL = {'en':'A practice for this','es':'Una práctica para esto'}

def ul(xs): return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'


# Pexels photos for the conversation guide groups (Jan 2027)
SETPH = {
 'home': ('conv-home.jpg', 'Annushka Ahuja', 'https://www.pexels.com/photo/family-laughing-during-breakfast-8054788/', '50% 26%'),
 'friends': ('conv-friends.jpg', 'Ron Lach', 'https://www.pexels.com/photo/people-sitting-on-the-living-room-talking-8275699/', '50% 55%'),
 'young': ('conv-young.jpg', 'mickael ange konan', 'https://www.pexels.com/photo/teen-students-socializing-on-school-lawn-34526426/', '50% 55%'),
 'transitions': ('conv-transitions.jpg', 'Gaspar Zaldo', 'https://www.pexels.com/photo/elderly-men-talking-to-each-other-8420415/', '50% 30%'),
 'work': ('conv-work.jpg', 'Tima Miroshnichenko', 'https://www.pexels.com/photo/people-laughing-while-in-a-meeting-6914348/', '50% 45%'),
 'community': ('conv-community.jpg', 'Kampus Production', 'https://www.pexels.com/photo/6838537/', '50% 18%'),
}
def setph(key, lang):
    f, who, url, pos = SETPH[key]
    cap = ('Foto' if lang == 'es' else 'Photo') + f': {who} / <a href="{url}" target="_blank" rel="noopener">Pexels</a>'
    return f'<figure class="gsetph"><img src="images/{f}" alt="" loading="lazy" width="1200" height="800" style="object-position:{pos}"><figcaption>{cap}</figcaption></figure>'

def block(lang):
    pre = '' if lang == 'en' else 'es-'
    S, D, P, C = SIT[lang], DIL[lang], PRA[lang], CONV[lang]
    out = []
    # everyday
    cards = ''
    for sid, h, read, faith, qs, tr, dls in S['items']:
        dlinks = ' '.join(f'<a href="{pre}what-would-you-do.html#d-{d}">{t} →</a>' for d, t in dls)
        cards += (f'<article class="life" id="l-{sid}"><h3>{h}</h3><div class="lmain">' + ''.join(f'<p>{x}</p>' for x in read) +
                  f'<p class="ltry"><span>{S["tryit"]}</span>{tr}</p>'
                  + (f'<p class="lpr"><span>{LPRL[lang]}</span> <a href="{pre}practices.html#p-{SL[LPR[sid]]}">{P["items"][LPR[sid]][0]} →</a></p>' if sid in LPR else '')
                  + (f'<p class="ldl"><span>{S["dl"]}</span> {dlinks}</p>' if dls else '')
                  + (f'<p class="lgd"><span>{GUI[lang]["talk"]}</span> ' + ' '.join(f'<a href="{pre}conversations.html#{g}">{gname(g, lang)} →</a>' for g in READ_GUIDES[sid]) + '</p>' if sid in READ_GUIDES else '')
                  + f'</div><div class="lside">'
                  f'<div class="lf"><h4>{S["faith"]}</h4><p>{faith}</p></div>'
                  f'<div class="lq"><h4>{S["ask"]}</h4>{ul(qs)}</div></div></article>')
    out.append(f'<section class="sec" id="everyday" aria-labelledby="ev-h">\n  <div class="wrap">\n'
               f'    <div class="sec-head"><div><span class="kicker">{S["k"]}</span><h2 id="ev-h">{S["h"]}</h2></div><p>{S["p"]}</p></div>\n'
               f'    <div class="lifes">{cards}</div>\n  </div>\n</section>')
    # dilemmas
    cards = ''.join(f'<article class="dil" id="d-{i}"><h3>{h}</h3><p class="story">{st}</p>{ul(qs)}<p class="touch"><span>{D["touch"]}</span> {t}</p>'
                    + (f'<p class="dgd"><span>{GUI[lang]["used"]}</span> <a href="{pre}conversations.html#{STORY_GUIDE[i]}">{gname(STORY_GUIDE[i], lang)} →</a></p>' if i in STORY_GUIDE else '')
                    + '</article>' for i, h, st, qs, t in D['items'])
    out.append(f'<section class="sec" id="dilemmas" aria-labelledby="dl-h">\n  <div class="wrap">\n'
               f'    <div class="sec-head"><div><span class="kicker">{D["k"]}</span><h2 id="dl-h">{D["h"]}</h2></div><p>{D["p"]}</p></div>\n'
               f'    <div class="dils">{cards}</div>\n  </div>\n</section>')
    # practices
    cards = ''.join(f'<li id="p-{SL[n-1]}">{pfig(SL[n-1],lang)}<span class="n">{n:02d}</span><h3>{h}</h3><p>{do}</p><p class="roots"><span>{P["roots"]}</span> {r}</p></li>'
                    for n, (h, do, r) in enumerate(P['items'], 1))
    out.append(f'<section class="sec" id="practices" aria-labelledby="pr-h">\n  <div class="wrap">\n'
               f'    <div class="sec-head"><div><span class="kicker">{P["k"]}</span><h2 id="pr-h">{P["h"]}</h2></div><p>{P["p"]}</p></div>\n'
               f'    <div class="prthink"><p>{P["think"]}</p></div>\n    <ol class="prs">{cards}</ol>\n    <p class="prnote">{P["note"]}</p>\n  </div>\n</section>')
    # conversations, grouped by setting
    import guides_extra
    U = GN.UI[lang]
    def prac_line(slug):
        i = SL.index(slug); ph, pdo, _ = PRA[lang]['items'][i]
        return f'<p class="gpr"><span>{U["practice"]}</span> <a href="{pre}practices.html#p-{slug}">{ph}</a>. {pdo}</p>'
    def card(g):
        gid, h, intro, groups, tip = g
        dl = f'<p class="gp"><a class="btn ghost" href="{GPDF(gid, lang)}" download>{C["print"]} (PDF)</a></p>'
        if gid in GN.G:
            d = GN.G[gid][lang]; slug = GN.G[gid]['practice']; when = d['when']
            inner = (f'<h4>{U["story"]}</h4><p class="gstory"><b>{d["story"][0]}.</b> {d["story"][1]}</p>'
                     f'<h4>{U["talk"]}</h4><ol class="g5">' + ''.join(f'<li>{q}</li>' for q in d['qs']) + '</ol>'
                     f'<h4>{U["tryit"]}</h4><p>{d["tryit"]}</p>{prac_line(slug)}<p class="gchoose1">{U["choose"]}</p>'
                     f'<h4>{U["deeper"]}</h4><p>{d["deeper"]}</p>'
                     + (f'<div class="gsafe"><b>{U["safe"]}</b> {d["safe"]}</div>' if d['safe'] else '')
                     + f'<h4>{U["res"]}</h4><ul class="gres">' + ''.join(f'<li><a href="{u if u.startswith("http") else (u if u.startswith("files/") else pre + u if not u.startswith("index.html") else ("" if lang=="en" else "es.html") + u[len("index.html"):] if lang=="es" else u)}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else ""}>{t}</a></li>' for t, u in d['res']) + '</ul>')
        else:
            slug = guides_extra.X[gid]['practice']; when = guides_extra.X[gid][lang]['when']
            inner = ''.join((f'<h4>{gh}</h4>' if gh else '') + ('<ol>' if not gh and len(qs) > 6 else '<ul>') + ''.join(f'<li>{q}</li>' for q in qs) + ('</ol>' if not gh and len(qs) > 6 else '</ul>') for gh, qs in groups) + f'<p class="gt">{tip}</p>' + prac_line(slug) + f'<p class="gchoose1">{U["choose"]}</p>'
        return (f'<article class="guide-c" id="{gid}"><h3>{h}</h3><p class="gmeta">{when}</p><p class="gi">{intro}</p>'
                f'<details class="gdet"><summary><span class="o">{U["open"]}</span><span class="c">{U["close"]}</span></summary>{inner}</details>{dl}'
                f'<p class="gfoot">humanandfaithful.ai</p></article>')
    allg = {g[0]: g for g in C['guides']}
    groups_html = ''
    for key, name, desc in GN.SETTINGS[lang]:
        gs = [allg[g] for g, s in GN.SETTING_OF.items() if s == key]
        groups_html += (f'<div class="gset" id="s-{key}">{setph(key, lang)}<div class="gseth"><h3>{name}</h3><p>{desc}</p></div><div class="guides-c">' + ''.join(card(g) for g in gs) + '</div></div>')
    out.append(f'<section class="sec" id="together" aria-labelledby="tg-h">\n  <div class="wrap">\n'
               f'    <div class="sec-head"><div><span class="kicker">{C["k"]}</span><h2 id="tg-h">{C["h"]}</h2></div><p>{C["p"]}</p></div>\n'
               f'    <nav class="gchoose" aria-label="{U["settings"]}"><span>{U["settings"]}</span>' + ''.join(f'<a href="{pre}conversations.html#s-{k}">{n}</a>' for k, n, _ in GN.SETTINGS[lang]) + '</nav>\n'
               f'    {groups_html}\n  </div>\n</section>')
    return '\n\n'.join(out)
