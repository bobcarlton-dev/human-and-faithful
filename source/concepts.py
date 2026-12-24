E = [
 ('The Living Inside AI report in the guides looks at what this means for young people.</p></details>',
  'The Living Inside AI report in the guides looks at what this means for young people.</p></details>\n'
  '      <details><summary>What if I never plan to use AI?</summary><p>That’s a real choice, and some people make it for good reasons. AI can still shape your life. Employers use it to decide how many people to hire, so some jobs are simply never posted. Insurers and government offices use it to review claims and records. The systems that hold your medical records and your town’s bills can be attacked with AI tools. You don’t have to use it to ask questions about it: who decides how it’s used, who can see the records, and how a person can appeal a decision a machine helped make.</p></details>\n'
  '      <details><summary>Why does a chatbot agree with me so easily?</summary><p>Many chatbots are built to keep you talking, and agreeing with you is an easy way to do that. If you bring a fight with a friend to an AI that always takes your side, you may come away more certain you’re right and less ready to apologize. Ask it to make the other person’s case as well. Then pick up the phone.</p></details>',
  'El informe Living Inside AI, en las guías, analiza lo que esto significa para los jóvenes.</p></details>',
  'El informe Living Inside AI, en las guías, analiza lo que esto significa para los jóvenes.</p></details>\n'
  '      <details><summary>¿Y si nunca pienso usar la IA?</summary><p>Es una decisión válida, y hay quienes la toman por buenas razones. Aun así, la IA puede influir en tu vida. Los empleadores la usan para decidir cuántas personas contratar, así que algunos puestos nunca se llegan a publicar. Las aseguradoras y las oficinas de gobierno la usan para revisar reclamos y registros. Los sistemas que guardan tu historial médico y las cuentas de tu ciudad pueden ser atacados con herramientas de IA. No necesitas usarla para hacer preguntas sobre ella: quién decide cómo se usa, quién puede ver los registros y cómo se puede apelar una decisión en la que ayudó una máquina.</p></details>\n'
  '      <details><summary>¿Por qué un chatbot me da la razón con tanta facilidad?</summary><p>Muchos chatbots están hechos para que sigas conversando, y darte la razón es una forma fácil de lograrlo. Si le llevas una pelea con un amigo a una IA que siempre se pone de tu lado, puedes terminar más seguro de tener razón y con menos ganas de pedir perdón. Pídele que también defienda la postura de la otra persona. Después, llama a tu amigo.</p></details>'),
 ('And the time AI saves has a way of filling right back up.',
  'And the time AI saves has a way of filling right back up. If AI does all the beginner work, people never get the practice they’ll need to judge its work later.',
  'Y el tiempo que ahorra la IA suele llenarse enseguida con otras cosas.',
  'Y el tiempo que ahorra la IA suele llenarse enseguida con otras cosas. Si la IA hace todo el trabajo de principiante, la gente nunca practica lo que más adelante necesitará para juzgar su trabajo.'),
 ('We also answer for what happens.</p>',
  'We also answer for what happens. Keeping a person “in the loop” only helps if that person has the time, the knowledge and the authority to say no.</p>',
  'También respondemos por lo que pase.</p>',
  'También respondemos por lo que pase. Tener a una persona “al tanto” solo sirve si esa persona tiene el tiempo, el conocimiento y la autoridad para decir que no.</p>'),
]
if __name__=='__main__':
    D='/home/claude/human-and-faithful/'
    EN=[D+'index.src.html','/home/claude/mk_es.py']; ES=['/home/claude/mk_es.py','/home/claude/es.old.html']
    txt={f:open(f).read() for f in set(EN+ES)}
    for oe,ne,os_,ns in E:
        n=sum(txt[f].count(oe) for f in EN)
        for f in EN: txt[f]=txt[f].replace(oe,ne)
        m=sum(txt[f].count(os_) for f in ES)
        for f in ES: txt[f]=txt[f].replace(os_,ns)
        print(n,m)
    for f,t in txt.items(): open(f,'w').write(t)
