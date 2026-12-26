DCW='https://datacenterwatch.org/q1-2026'
PEW='https://www.pewresearch.org/short-reads/2026/09/22/americans-views-of-data-centers-have-turned-more-negative/'
BAL='https://stateline.org/2026/11/04/voters-across-the-country-reject-data-centers'
en_dc=f"""  ('datacenter','When a data center comes to your town',
   ['AI runs in data centers, huge buildings full of computers. They use a lot of electricity, and many use a lot of water. When one is planned near you, it can bring jobs and tax money. It can also bring noise, higher power bills and worries about water.',
    'In 2026 more neighbors started asking hard questions. Local pushback blocked or delayed at least 120 projects in the first half of the year, says <a href="{DCW}">Data Center Watch</a>. In a <a href="{PEW}">Pew Research Center survey</a> last summer, about half of Americans said data centers are mostly bad for the environment, energy bills and life nearby. Only 4% said they are mostly good. People were more split on jobs and taxes.',
    'You have more say than you might think. In November, voters passed nearly all of the dozens of <a href="{BAL}">local ballot measures</a> to limit data centers. Most of them got on the ballot because neighbors gathered signatures.'],
   'The Bible says the earth belongs to God (Psalm 24:1) and places people in the garden “to work it and take care of it” (Genesis 2:15). Many traditions teach that land and water are held in trust for our neighbors and for those who come after us.',
   ['Who in your town would gain from a data center, and who would pay the cost?','Where does your town’s water come from?','Who makes the decision, and when is the next public meeting?'],
   'Find your city or county’s next planning meeting. Go with a neighbor, or read the notes together afterward.', []),
"""
es_dc=f"""  ('datacenter','Cuando llega un centro de datos a tu pueblo',
   ['La IA funciona en centros de datos, edificios enormes llenos de computadoras. Usan mucha electricidad, y muchos usan mucha agua. Cuando se planea uno cerca de ti, puede traer empleos y dinero de impuestos. También puede traer ruido, facturas de luz más altas y preocupación por el agua.',
    'En 2026 más vecinos empezaron a hacer preguntas difíciles. La oposición local frenó o retrasó al menos 120 proyectos en la primera mitad del año, según <a href="{DCW}">Data Center Watch</a>. En una <a href="{PEW}">encuesta del Pew Research Center</a> del verano pasado, cerca de la mitad de los estadounidenses dijo que los centros de datos son sobre todo malos para el medio ambiente, las facturas de energía y la vida cerca de ellos. Solo el 4% dijo que son sobre todo buenos. Las opiniones estaban más divididas sobre los empleos y los impuestos.',
    'Tienes más voz de lo que crees. En noviembre, los votantes aprobaron casi todas las decenas de <a href="{BAL}">medidas locales</a> para limitar los centros de datos. La mayoría llegó a la boleta porque los vecinos reunieron firmas.'],
   'La Biblia dice que la tierra es de Dios (Salmo 24:1) y pone a las personas en el jardín «para que lo cultivaran y lo cuidaran» (Génesis 2:15). Muchas tradiciones enseñan que la tierra y el agua se reciben en confianza, para los vecinos y para quienes vendrán después.',
   ['¿Quién ganaría con un centro de datos en tu pueblo, y quién pagaría el costo?','¿De dónde viene el agua de tu pueblo?','¿Quién toma la decisión, y cuándo es la próxima reunión pública?'],
   'Busca la próxima reunión de planificación de tu ciudad o condado. Ve con un vecino, o lean juntos las notas después.', []),
"""
p='/home/claude/life.py';s=open(p).read()
for tag,blk in [("('caregiving','Caregiving and growing older'",en_dc),("('caregiving','Cuidar a otros y envejecer'",es_dc)]:
    i=s.index(tag);j=s.index("\n  ]",i)+1
    s=s[:j]+blk+s[j:]
open(p,'w').write(s)
