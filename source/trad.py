BIC_EN = '<a href="https://bahai-library.com/pdf/b/bic_reflections_values_digital.pdf" target="_blank" rel="noopener">digital technology and a just society</a>'
BIC_ES = '<a href="https://bahai-library.com/pdf/b/bic_reflections_values_digital.pdf" target="_blank" rel="noopener">la tecnología digital y una sociedad justa</a>'
# "What faith traditions say" page: data, section markup and hooks. Every source checked Dec 21, 2026.
import json, re

# [title, who, date, type key, url, start_here, desc_en, desc_es]
ITEMS = {
 'catholic': [
  ["Magnifica Humanitas: On Safeguarding the Human Person in the Time of Artificial Intelligence", "Pope Leo XIV", "May 2026", "teaching",
   "https://www.vatican.va/content/leo-xiv/en/encyclicals/documents/20260515-magnifica-humanitas.html", 1,
   "The pope’s letter on human dignity, work, truth, justice and peace, and on the power of the companies that build AI.",
   "La carta del papa sobre la dignidad humana, el trabajo, la verdad, la justicia y la paz, y sobre el poder de las empresas que crean la IA."],
  ["Antiqua et Nova: Note on the Relationship Between Artificial Intelligence and Human Intelligence", "Dicastery for the Doctrine of the Faith and Dicastery for Culture and Education", "January 2025", "teaching",
   "https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_ddf_doc_20250128_antiqua-et-nova_en.html", 1,
   "How human intelligence differs from a machine’s, and why bodies, relationships and moral responsibility matter.",
   "En qué se diferencia la inteligencia humana de la de una máquina, y por qué importan el cuerpo, las relaciones y la responsabilidad moral."],
 ],
 'presbyterian': [
  ["The Algorithm and the Almighty: Navigating Artificial Intelligence through a Reformed Lens", "Presbyterian Church (U.S.A.), 227th General Assembly", "2026", "policy",
   "https://www.pcusa.org/sites/default/files/2026-08/1091-PLW.ACSWP-Social%20Witness%20Policy%20Design%20and%20Distribution-Artificial%20Intelligence%20AI.pdf", 1,
   "A social witness policy on environmental justice, consent and corporate accountability, with limits on AI in preaching, counseling and spiritual direction.",
   "Una política de testimonio social sobre justicia ambiental, consentimiento y responsabilidad de las empresas, con límites al uso de la IA en la predicación, la consejería y la dirección espiritual."],
 ],
 'baptist': [
  ["Artificial Intelligence (resolution)", "National Association of Evangelicals", "October 2026", "resolution",
   "https://www.nae.org/artificial-intelligence/", 0,
   "Says every person bears God’s image and AI does not, so AI must never be treated as a person. Calls for honest design, human oversight and protection for children, families and workers.",
   "Dice que cada persona lleva la imagen de Dios y la IA no, así que la IA nunca debe tratarse como persona. Pide un diseño honesto, supervisión humana y protección para los niños, las familias y los trabajadores."],
  ["On Artificial Intelligence and Emerging Technologies", "Southern Baptist Convention", "June 2023", "resolution",
   "https://www.sbc.net/resource-library/resolutions/on-artificial-intelligence-and-emerging-technologies/", 0,
   "Affirms that every person bears God’s image and is a moral agent, and calls for responsible, open development of AI.",
   "Afirma que cada persona lleva la imagen de Dios y es un agente moral, y pide un desarrollo de la IA responsable y transparente."],
  ["Artificial Intelligence: An Evangelical Statement of Principles", "Ethics & Religious Liberty Commission", "April 2019", "principles",
   "https://erlc.com/policy-content/artificial-intelligence-an-evangelical-statement-of-principles/", 0,
   "Twelve articles on identity, sexuality, work, privacy, medicine and security.",
   "Doce artículos sobre identidad, sexualidad, trabajo, privacidad, medicina y seguridad."],
  ["Brentwood Statement on Artificial Intelligence and Christian Ministry", "Lifeway Christian Resources", "June 2026", "statement",
   "https://brentwoodstatement.lifeway.com/", 0,
   "Pastoral relationships and how ministries can decide when AI belongs in their work.",
   "Las relaciones pastorales y cómo los ministerios pueden decidir cuándo cabe la IA en su trabajo."],
  ["Artificial Intelligence Policy", "Missouri Baptist Convention", "July 2026", "policy",
   "https://mobaptist.org/ai-policy/", 0,
   "Staff and vendors may use AI in limited, helping roles, such as brainstorming and editing. The work the convention publishes should be made by people.",
   "El personal y los proveedores pueden usar la IA solo como ayuda, por ejemplo para generar ideas o corregir. Lo que publica la convención debe ser obra de personas."],
 ],
 'methodist': [
  ["AI Guidelines for the Tennessee-Western Kentucky Conference", "The United Methodist Church, Tennessee-Western Kentucky Conference", "May 2026", "guidelines",
   "https://twkumc.org/wp-content/uploads/2026/05/TWK-AI-Guidelines_May-2026.pdf", 0,
   "Principles for clergy, laity, staff and volunteers, including a caution against letting AI stand in for pastoral care.",
   "Principios para clero, laicos, personal y voluntarios, incluida la advertencia de no dejar que la IA reemplace el cuidado pastoral."],
 ],
 'adventist': [
  ["Ethical Principles for the Use of Artificial Intelligence", "Seventh-day Adventist Church, South American Division", "November 2023", "statement",
   "https://institucional.adventistas.org/en/documentos/ethical-principles-for-the-use-of-artificial-intelligence/", 0,
   "Our relationships with God, with others and with ourselves, and keeping human wisdom and empathy at the center.",
   "Nuestras relaciones con Dios, con los demás y con nosotros mismos, y la sabiduría y la empatía humanas en el centro."],
 ],
 'orthodox': [
  ["The Church Faced with the Ecological Crisis Today: Science, Ethics, Common Action", "Ecumenical Patriarch Bartholomew", "September 2025", "address",
   "https://ec-patr.org/en/13/09/16/44/public-lecture-of-his-all-holiness-ecumenical-patriarch-bartholomew-the-church-faced-with-the-ecological-crisis-today-science-ethics-common-action-university-of-latvia-riga-september-12-2025-2/", 0,
   "A lecture in Riga that calls for rules on AI grounded in ethics, not only economics, because of its energy and mineral costs.",
   "Una conferencia en Riga que pide reglas para la IA basadas en la ética y no solo en la economía, por su costo en energía y minerales."],
 ],
 'ecumenical': [
  ["Humanity in the Digital Age: Ethical Guidelines for the Responsible Use of Artificial Intelligence", "Christian churches and church bodies of Switzerland", "October 2026", "joint",
   "https://menschlichkeit-digital.ch/?lang=en", 1,
   "Ten guidelines on being physically present, formation, freedom, care for the environment and digital power.",
   "Diez orientaciones sobre la presencia física, la formación, la libertad, el cuidado del medio ambiente y el poder digital."],
  ["Can Machines Love?", "Bishop Heinrich Bedford-Strohm, World Council of Churches", "August 2026", "interview",
   "https://www.oikoumene.org/news/can-machines-love-wcc-central-committee-moderator-addresses-the-question", 0,
   "The moderator of the WCC central committee on AI ethics, who should govern AI, and whether it can take part in spiritual life.",
   "El moderador del comité central del CMI habla de ética, de quién debe gobernar la IA y de si puede participar en la vida espiritual."],
 ],
 'lutheran': [
  ["AI Theological Foundations Paper", "Evangelical Lutheran Church in America", "", "paper",
   "https://www.elca.org/how-we-serve/elca-in-society/ai", 1,
   "How the ELCA’s existing social teaching speaks to creativity, sin, care for creation, justice and discernment.",
   "Cómo la enseñanza social que ya tiene la ELCA se aplica a la creatividad, el pecado, el cuidado de la creación, la justicia y el discernimiento."],
  ["A Pastoral Letter on Humanity’s Worth, the Care of Creation, and Artificial Intelligence", "Bishop Suárez, Florida-Bahamas Synod, ELCA", "September 2026", "letter",
   "https://fbsynod.com/2026/09/22/a-pastoral-letter-on-humanitys-worth-the-care-of-creation-and-artificial-intelligence/", 0,
   "Shares the synod council’s request that the ELCA push for a pause on more powerful AI until safeguards are in place.",
   "Comparte la petición del consejo sinodal de que la ELCA abogue por una pausa en la IA más poderosa hasta que haya protecciones."],
  ["Artificial Intelligence Issue Paper", "ELCA Corporate Social Responsibility", "October 2025", "policy",
   "https://cdn.elca.org/cdn/wp-content/uploads/issue_paper_artificial_intelligence.pdf", 0,
   "Connects the church’s values to how it invests and how it votes as a shareholder in AI companies.",
   "Conecta los valores de la iglesia con cómo invierte y cómo vota como accionista en empresas de IA."],
  ["Report of the General Secretary", "Rev. Dr. Anne Burghardt, Lutheran World Federation", "June 2026", "report",
   "https://lutheranworld.org/sites/default/files/2026-06/Exhibit%2009%20Report%20of%20the%20General%20Secretary.pdf", 0,
   "Paragraph 19 covers AI, including freedom, shared responsibility, creativity and power held by a few.",
   "El párrafo 19 trata la IA, incluidas la libertad, la responsabilidad compartida, la creatividad y el poder en pocas manos."],
 ],
 'lds': [
  ["Faith, Respect, and Moral Compass in an Age of Artificial Intelligence", "Elder Gerrit W. Gong, The Church of Jesus Christ of Latter-day Saints", "October 2025", "address",
   "https://newsroom.churchofjesuschrist.org/article/elder-gong-faith-respect--moral-compass-artificial-intelligence", 0,
   "A talk at the Rome Summit on Ethics and AI about divine identity, human intelligence, belonging and moral choices.",
   "Una charla en la Cumbre de Roma sobre Ética e IA acerca de la identidad divina, la inteligencia humana, la pertenencia y las decisiones morales."],
 ],
 'jewish': [
  ["Halakhic Responses to Artificial Intelligence and Autonomous Machines", "Rabbi Daniel Nevins, Rabbinical Assembly Committee on Jewish Law and Standards (Conservative)", "June 2019", "ruling",
   "https://www.rabbinicalassembly.org/sites/default/files/nevins_ai_moral_machines_and_halakha-final_1.pdf", 1,
   "Moral responsibility, machines that act on their own, religious obligations and what makes a person.",
   "La responsabilidad moral, las máquinas que actúan por su cuenta, las obligaciones religiosas y lo que hace a una persona."],
  ["Artificial Intelligence and Authorship", "Central Conference of American Rabbis (Reform)", "5784 (2023 to 2024)", "ruling",
   "https://www.ccarnet.org/ccar-responsa/5784-2-artificial-intelligence-and-authorship/", 0,
   "Whether AI-written poetry belongs in communal prayer, and what authorship and credit require of clergy.",
   "Si la poesía escrita por IA cabe en la oración comunitaria, y qué exigen la autoría y el reconocimiento al clero."],
  ["Can Artificial Intelligence Be Relied Upon for Halakhic and Ethical Questions?", "Rabbi Yuval Cherlow, Tzohar (Orthodox)", "March 2025", "guidance",
   "https://ethics.tzohar.org.il/en/qa/can-artificial-intelligence-be-relied-upon-for-halakhic-and-ethical-questions/", 0,
   "AI can be a study partner, but it can’t replace a person’s religious judgment or the human connection of learning together.",
   "La IA puede ser compañera de estudio, pero no reemplaza el juicio religioso de una persona ni el vínculo humano de aprender juntos."],
 ],
 'muslim': [
  ["Resolution 258: Artificial Intelligence: Its Rulings, Guidelines, and Ethics", "International Islamic Fiqh Academy", "November 2025", "ruling",
   "https://iifa-aifi.org/en/56025.html", 1,
   "Preventing harm, lawful uses, keeping religious teaching intact, privacy and transparency.",
   "Evitar el daño, los usos lícitos, preservar la enseñanza religiosa, la privacidad y la transparencia."],
  ["Toward an Islamic Ethics and Fiqh of Artificial Intelligence", "Yaqeen Institute for Islamic Research", "June 2026", "paper",
   "https://yaqeeninstitute.org.my/read/paper/toward-an-islamic-ethics-and-fiqh-of-artificial-intelligence", 0,
   "Religious authority, accountability, bias, environmental costs and what institutions owe the public.",
   "La autoridad religiosa, la rendición de cuentas, los sesgos, el costo ambiental y lo que las instituciones deben al público."],
 ],
 'buddhist': [
  ["A Buddhist Appeal on Artificial Intelligence", "European Buddhist Union and partner organizations", "2026", "joint",
   "https://europeanbuddhistunion.com/ai-statement/", 1,
   "Contemplative traditions on freedom of attention, human agency and easing suffering.",
   "Las tradiciones contemplativas sobre la libertad de atención, la capacidad de decidir y el alivio del sufrimiento."],
  ["A Buddhist Teacher’s Position Statement on Artificial Intelligence", "Lama Pema Düddul", "November 2026", "personal",
   "https://pemaduddul.org/statement-on-ai/", 0,
   "Compassion, vulnerable people, creativity, spiritual life, inequality and protecting the environment.",
   "La compasión, las personas vulnerables, la creatividad, la vida espiritual, la desigualdad y la protección del medio ambiente."],
 ],
 'interfaith': [
 ["Against Personhood for AI: Coalition Statement on the Nature and Purpose of Artificial Intelligence", "Faith Family Technology Network, with Catholic, evangelical, Muslim, Jewish and Buddhist signers", "December 2026", "joint",
   "https://stopaipersonhood.org/", 0,
   "Says people make AI systems, and they should never be treated as legal or moral persons. People must stay accountable when AI causes harm.",
   "Dice que las personas fabrican los sistemas de IA, y que nunca deben tratarse como personas legales o morales. Las personas deben responder cuando la IA causa daño."],
  ["AI Ethics: An Abrahamic Commitment to the Rome Call", "Jewish, Catholic and Muslim leaders", "January 2023", "joint",
   "https://www.romecall.org/wp-content/uploads/2023/01/AI-Joint-Declaration-5-Jan1-1.pdf", 0,
   "Human dignity, responsibility, protecting vulnerable people and what developers owe everyone else.",
   "La dignidad humana, la responsabilidad, la protección de las personas vulnerables y lo que los desarrolladores deben a los demás."],
  ["AI Ethics for Peace", "Rome Call, Religions for Peace Japan and partners, Hiroshima", "July 2024", "gathering",
   "https://www.romecall.org/ai-ethics-for-peace-hiroshima-july-10th-2024/", 0,
   "Buddhist, Hindu, Zoroastrian, Bahá’í and other leaders joined Christians, Jews and Muslims in a shared commitment on AI ethics.",
   "Líderes budistas, hindúes, zoroastrianos, bahá’ís y de otras tradiciones se unieron a cristianos, judíos y musulmanes en un compromiso común sobre la ética de la IA."],
  ["Guiding Intelligence, Safeguarding Humanity: A Faith-AI Covenant", "Multifaith working group, reported by the World Council of Churches", "June 2026", "draft",
   "https://www.oikoumene.org/news/wcc-shares-insights-at-faith-ai-covenant-roundtable", 0,
   "A draft framework for faith groups, tech companies and civil society. The final version hasn’t been published.",
   "Un borrador de marco para grupos de fe, empresas de tecnología y sociedad civil. La versión final aún no se ha publicado."],
 ],
}
GROUPS = {  # order shown on the page
 'catholic': ("Roman Catholic", "Católica romana"),
 'presbyterian': ("Presbyterian", "Presbiteriana"),
 'baptist': ("Baptist and evangelical", "Bautista y evangélica"),
 'methodist': ("Methodist", "Metodista"),
 'lutheran': ("Lutheran", "Luterana"),
 'adventist': ("Seventh-day Adventist", "Adventista del Séptimo Día"),
 'orthodox': ("Eastern Orthodox", "Ortodoxa oriental"),
 'ecumenical': ("Ecumenical Christian", "Cristiana ecuménica"),
 'lds': ("Latter-day Saints", "Santos de los Últimos Días"),
 'jewish': ("Jewish", "Judía"),
 'muslim': ("Muslim", "Musulmana"),
 'buddhist': ("Buddhist", "Budista"),
 'interfaith': ("Interfaith", "Interreligiosa"),
}
TYPES = {
 'teaching': ("Official church teaching", "Enseñanza oficial"),
 'policy': ("Church policy", "Política de la iglesia"),
 'resolution': ("Resolution", "Resolución"),
 'principles': ("Statement of principles", "Declaración de principios"),
 'statement': ("Statement", "Declaración"),
 'guidelines': ("Guidelines", "Orientaciones"),
 'joint': ("Joint statement", "Declaración conjunta"),
 'interview': ("Interview", "Entrevista"),
 'paper': ("Study paper", "Documento de estudio"),
 'letter': ("Pastoral letter", "Carta pastoral"),
 'report': ("Report", "Informe"),
 'address': ("Talk or lecture", "Charla o conferencia"),
 'ruling': ("Religious law ruling", "Dictamen de ley religiosa"),
 'guidance': ("Religious guidance", "Orientación religiosa"),
 'personal': ("One teacher’s view", "Opinión de un maestro"),
 'gathering': ("Multifaith commitment", "Compromiso interreligioso"),
 'draft': ("Draft, not final", "Borrador, no definitivo"),
}
AGREE = [
 ("Human dignity", "Is a person’s worth separate from what they produce?", "Dignidad humana", "¿El valor de una persona es independiente de lo que produce?"),
 ("Being present", "What requires one person to be there with another?", "Estar presentes", "¿Qué exige que una persona esté junto a otra?"),
 ("Human decisions", "Which choices must stay in human hands?", "Decisiones humanas", "¿Qué decisiones deben quedar en manos humanas?"),
 ("Spiritual authority", "What religious duties can’t be handed to a machine?", "Autoridad espiritual", "¿Qué deberes religiosos no se pueden pasar a una máquina?"),
 ("Truth and trust", "How do we stay honest and open about using AI?", "Verdad y confianza", "¿Cómo seguimos siendo honestos y transparentes al usar la IA?"),
 ("Freedom of attention", "How do we protect our inner lives from manipulation?", "Libertad de atención", "¿Cómo protegemos nuestra vida interior de la manipulación?"),
 ("Protecting the vulnerable", "Who is most likely to be harmed?", "Proteger a los vulnerables", "¿Quién tiene más probabilidades de salir perjudicado?"),
 ("Economic justice", "Who benefits, and who pays the costs?", "Justicia económica", "¿Quién se beneficia y quién paga el costo?"),
 ("Care for creation", "What do we owe the natural world?", "Cuidado de la creación", "¿Qué le debemos a la naturaleza?"),
 ("Limits on power", "When should faith communities push back?", "Límites al poder", "¿Cuándo deben las comunidades de fe ponerle freno?"),
]

MONTHS_ES={'January':'enero de','February':'febrero de','March':'marzo de','April':'abril de','May':'mayo de','June':'junio de','July':'julio de','August':'agosto de','September':'septiembre de','October':'octubre de','November':'noviembre de','December':'diciembre de'}
def es_date(d):
    for k,v in MONTHS_ES.items():
        if d.startswith(k+' '): return v+d[len(k):]
    return d.replace(' to ',' a ')

PERSON = [  # statements that take up what makes a person
 'https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_ddf_doc_20250128_antiqua-et-nova_en.html',
 'https://www.vatican.va/content/leo-xiv/en/encyclicals/documents/20260515-magnifica-humanitas.html',
 'https://www.rabbinicalassembly.org/sites/default/files/nevins_ai_moral_machines_and_halakha-final_1.pdf',
 'https://www.sbc.net/resource-library/resolutions/on-artificial-intelligence-and-emerging-technologies/',
 'https://erlc.com/policy-content/artificial-intelligence-an-evangelical-statement-of-principles/',
 'https://stopaipersonhood.org/',
 'https://www.nae.org/artificial-intelligence/',
 'https://newsroom.churchofjesuschrist.org/article/elder-gong-faith-respect--moral-compass-artificial-intelligence',
 'https://www.oikoumene.org/news/can-machines-love-wcc-central-committee-moderator-addresses-the-question',
]

def data_js(lang):
    i = 0 if lang == 'en' else 1
    groups = [{"id": g, "name": GROUPS[g][i],
               "items": [[t, who, (d if i == 0 else es_date(d)), TYPES[k][i], u, s, (de if i == 0 else ds)] for t, who, d, k, u, s, de, ds in ITEMS[g]]}
              for g in GROUPS]
    ui = {"all": ["All", "Todas"][i], "start": ["Start here", "Para empezar"][i],
          "open": ["Read it", "Leer"][i], "starTip": ["A good place to start", "Un buen lugar para empezar"][i],
          "person": ["What makes a person", "Qué es una persona"][i]}
    return ("\n/* TRAD-START */\nconst TRAD=" + json.dumps({"groups": groups, "ui": ui, "p": PERSON}, ensure_ascii=False) + ";\n/* TRAD-END */\n")

def section(lang):
    en = lang == 'en'
    n = sum(len(v) for v in ITEMS.values())
    agree = ''.join(f'<li><b>{a[0] if en else a[2]}</b><span>{a[1] if en else a[3]}</span></li>' for a in AGREE)
    head = (f'<div class="sec-head"><div><span class="kicker">{"Across traditions" if en else "Entre tradiciones"}</span>'
            f'<h2 id="tr-h">{"What faith traditions say about AI" if en else "Qué dicen las tradiciones de fe sobre la IA"}</h2></div>'
            f'<p>{("Christian, Jewish, Muslim, Buddhist and interfaith groups have all published guidance on AI. I label each document by type, so you can tell a faith body’s official teaching from one leader’s reflection." if en else "Grupos cristianos, judíos, musulmanes, budistas e interreligiosos han publicado orientaciones sobre la IA. Indico el tipo de cada documento, para distinguir la enseñanza oficial de una comunidad de fe de la reflexión de un líder.")}</p></div>')
    agree_block = (f'<div class="agree"><h3>{"Questions many traditions are asking" if en else "Preguntas que muchas tradiciones se hacen"}</h3>'
                   f'<p>{("Read side by side, these documents keep returning to the same ten questions. They make good starting points for a small group." if en else "Leídos juntos, estos documentos vuelven una y otra vez a las mismas diez preguntas. Sirven bien para empezar una conversación en grupo.")}</p>'
                   f'<ol class="agree-list">{agree}</ol>'
                   f'<p class="imago">{("Many Jewish and Christian documents root human dignity in Genesis 1:27, which says people are made in the image of God. Muslim teaching speaks of every person as honored by God (Quran 17:70)." if en else "Muchos documentos judíos y cristianos basan la dignidad humana en Génesis 1:27, que dice que las personas fueron creadas a imagen de Dios. La enseñanza musulmana habla de cada persona como honrada por Dios (Corán 17:70).")}</p></div>')
    tools = (f'<div class="ttools"><h3>{(f"{n} statements, by tradition" if en else f"{n} documentos, por tradición")}</h3>'
             f'<p class="tnote">{("A star marks eight good places to start. Most documents are in English." if en else "Una estrella marca ocho buenos lugares para empezar. La mayoría de los documentos están en inglés.")}</p>'
             f'<div class="chips" id="tchips"></div></div><div id="tgroups"></div>')
    gaps = (f'<p class="tgap">{("I haven’t found standalone statements yet from Hindu, Sikh or Jain bodies. The Hiroshima gathering above is a start. The Bahá’í International Community has written about " + BIC_EN + ". If you know of others, " if en else "Todavía no he encontrado documentos propios de organizaciones hindúes, sijs o jainas. El encuentro de Hiroshima es un comienzo. La Comunidad Internacional Bahá’í ha escrito sobre " + BIC_ES + " (en inglés). Si conoces otros, ")}'
            f'<a href="#involved">{"please suggest them" if en else "sugiérelos"}</a>.</p>'
            + ('<p class="tgap">For articles, talks and a podcast sorted by tradition, see <a href="https://aiandfaith.org/" target="_blank" rel="noopener">AI and Faith</a>, a global interfaith network of faith leaders, scholars and technologists.</p>' if en else '<p class="tgap">Para artículos, charlas y un pódcast organizados por tradición, visita <a href="https://aiandfaith.org/" target="_blank" rel="noopener">AI and Faith</a> (en inglés), una red interreligiosa mundial de líderes de fe, académicos y tecnólogos.</p>') +
            f'<p class="src">{("Links checked December 21, 2026. Descriptions are my own summaries, not quotations." if en else "Enlaces revisados el 21 de diciembre de 2026. Las descripciones son resúmenes míos, no citas.")}</p>')
    return (f'<section class="sec" id="traditions" aria-labelledby="tr-h">\n  <div class="wrap">\n    {head}\n    {agree_block}\n    {numbers(lang)}\n    {tools}\n    {gaps}\n  </div>\n</section>\n\n')

JS = r"""
  // Faith traditions
  const tg=$('tgroups');
  if(tg&&typeof TRAD!=='undefined'){
    const U=TRAD.ui,tc=$('tchips');let tsel='*';
    const card=([t,who,d,type,u,s,desc])=>`<a class="tcard${s?' star':''}" href="${esc(u)}" target="_blank" rel="noopener"><span class="ttype">${esc(type)}</span>${s?`<span class="tstar" title="${esc(U.starTip)}" aria-label="${esc(U.starTip)}">★</span>`:''}<b>${esc(t)}</b><span class="twho">${esc(who)}${d?' · '+esc(d):''}</span><span class="tdesc">${esc(desc)}</span><em>${esc(U.open)} →</em></a>`;
    tg.innerHTML=TRAD.groups.map(g=>`<div class="tgroup" data-g="${g.id}"><h4>${esc(g.name)} <small>${g.items.length}</small></h4><div class="tcards">${g.items.map(card).join('')}</div></div>`).join('');
    const total=TRAD.groups.reduce((n,g)=>n+g.items.length,0),stars=TRAD.groups.reduce((n,g)=>n+g.items.filter(i=>i[5]).length,0);
    const P=new Set(TRAD.p||[]),pc=TRAD.groups.reduce((n,g)=>n+g.items.filter(i=>P.has(i[4])).length,0);
    tc.innerHTML=[['*',U.all,total],['star','★ '+U.start,stars],...(pc?[['person',U.person,pc]]:[]),...TRAD.groups.map(g=>[g.id,g.name,g.items.length])].map(([k,l,n],i)=>`<button type="button" data-k="${k}" aria-pressed="${i===0}">${esc(l)} <sup>${n}</sup></button>`).join('');
    const apply=()=>tg.querySelectorAll('.tgroup').forEach(g=>{let n=0;g.querySelectorAll('.tcard').forEach(c=>{const hit=tsel==='*'||tsel===g.dataset.g||(tsel==='star'&&c.classList.contains('star'))||(tsel==='person'&&P.has(c.getAttribute('href')));c.hidden=!hit;n+=hit});g.hidden=!n});
    tc.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;tsel=b.dataset.k;tc.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));apply()});
  }
"""

CSS = r"""
/* Faith traditions */
.agree{background:var(--mist);border-radius:var(--r);padding:clamp(24px,3.5vw,40px);margin-bottom:clamp(40px,5vw,64px)}
.agree h3,.ttools h3{font:400 clamp(28px,3vw,38px)/1.1 var(--serif);margin-bottom:8px}
.agree>p{color:var(--soft);max-width:62ch}
.agree-list{list-style:none;counter-reset:a;padding:0;margin:20px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 40px}
.agree-list li{counter-increment:a;display:grid;grid-template-columns:34px minmax(0,1fr);column-gap:8px;padding:12px 0;border-top:1px solid var(--line)}
.agree-list li::before{content:counter(a);grid-row:span 2;font:400 26px/1 var(--serif);color:var(--coral)}
.agree-list b{font-size:16px}
.agree-list span{color:var(--soft);font-size:16px}
.ttools .tnote{color:var(--soft);margin-bottom:14px}
.tgroup{margin-top:34px}
.tgroup h4{font:700 15px/1 var(--sans);letter-spacing:.02em;text-transform:uppercase;color:var(--soft);padding-bottom:12px;border-bottom:1px solid var(--line);margin:0 0 16px}
.tgroup h4 small{font-weight:600;color:var(--coral);margin-left:4px}
.tcards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.tcard{position:relative;display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;color:var(--ink);text-decoration:none;transition:transform .15s,box-shadow .15s}
.tcard:hover{transform:translateY(-2px);box-shadow:0 12px 26px -18px rgba(22,36,59,.45)}
.tcard:focus-visible{outline:3px solid var(--blue);outline-offset:3px}
.tcard .ttype{align-self:flex-start;font:600 12px/1 var(--sans);letter-spacing:.02em;color:var(--blue);background:var(--mist);padding:6px 9px;border-radius:999px}
.tcard .tstar{position:absolute;top:14px;right:16px;color:var(--coral-fill);font-size:18px}
.tcard b{font:400 21px/1.2 var(--serif);margin-top:4px}
.tcard .twho{font-size:14px;color:var(--soft)}
.tcard .tdesc{font-size:15.5px;line-height:1.5}
.tcard em{margin-top:auto;padding-top:6px;font-style:normal;font-weight:700;font-size:14px;color:var(--coral)}
.tgap{margin-top:36px;padding:18px 20px;border-left:3px solid var(--coral-fill);background:var(--card);border-radius:0 12px 12px 0;max-width:72ch}
#traditions .src{margin-top:14px}
@media(max-width:1000px){.tcards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:700px){.tcards,.agree-list{grid-template-columns:minmax(0,1fr)}}
"""

PRRI_ROWS = [("Non-Christian religions","Religiones no cristianas",20),("Black Protestants","Protestantes negros",14),("All U.S. adults","Todos los adultos en EE. UU.",10),
 ("White mainline Protestants","Protestantes blancos tradicionales",9),("White evangelical Protestants","Protestantes evangélicos blancos",8),("Hispanic Catholics","Católicos hispanos",8),
 ("Religiously unaffiliated","Sin afiliación religiosa",7),("White Catholics","Católicos blancos",6)]
OAI_ROWS = [("Islam","Islam",45),("Christianity","Cristianismo",34),("Hinduism","Hinduismo",4),("Judaism","Judaísmo",2),("Buddhism","Budismo",1)]
PRRI_URL='https://prri.org/spotlight/faith-in-age-of-ai-religous-americans/'
RJ_URL='https://religionjournalism.org/chatgpt-receives-70-million-religion-related-requests-weekly-openai-finds/'

def numbers(lang):
    en = lang == 'en'; i = 0 if en else 1
    def bars(rows, mx, hl=None):
        return '<ul class="bars">' + ''.join(
            f'<li{" class=\"hl\"" if r[0]==hl else ""}><span class="bl">{r[i]}</span><span class="bt"><i style="width:{r[2]/mx*100:.1f}%"></i></span><b>{r[2]}%</b></li>' for r in rows) + '</ul>'
    A = lambda u,t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
    c1 = (f'<div class="numcard"><h4>{"Daily use of AI for religious purposes, U.S." if en else "Uso diario de la IA con fines religiosos, EE. UU."}</h4>'
          f'<p>{"Bible study, prayer, spiritual guidance or other religious uses, at least once a day." if en else "Estudio bíblico, oración, guía espiritual u otros usos religiosos, al menos una vez al día."}</p>'
          + bars(PRRI_ROWS, 25, "All U.S. adults") +
          f'<p class="src">{A(PRRI_URL,"PRRI")}, {"5,539 U.S. adults, August to September 2026. The survey groups all non-Christian religions together, so it doesn’t give separate figures for Muslims, Jews, Buddhists or Hindus." if en else "5,539 adultos en EE. UU., agosto a septiembre de 2026. La encuesta agrupa todas las religiones no cristianas, así que no da cifras separadas para musulmanes, judíos, budistas o hindúes."}</p></div>')
    c2 = (f'<div class="numcard"><h4>{"What people ask ChatGPT about, by tradition" if en else "Sobre qué tradición le preguntan a ChatGPT"}</h4>'
          f'<p>{"Share of the more than 70 million faith-related requests ChatGPT receives each week, worldwide." if en else "Porcentaje de las más de 70 millones de preguntas sobre fe que recibe ChatGPT cada semana, en todo el mundo."}</p>'
          + bars(OAI_ROWS, 50) +
          f'<p class="src">{"These are shares of questions, not of people. One person can ask many questions, and people ask about traditions other than their own. " if en else "Son porcentajes de preguntas, no de personas. Una persona puede hacer muchas preguntas, y la gente pregunta por tradiciones que no son la suya. "}'
          f'{A(RJ_URL,"OpenAI analysis, September 2025 to September 2026, as reported by Religion Journalism" if en else "Análisis de OpenAI, septiembre de 2025 a septiembre de 2026, según Religion Journalism")}.</p></div>')
    return (f'<div class="numbers"><h3>{"What the numbers show" if en else "Lo que muestran las cifras"}</h3>'
            f'<p class="nintro">{"People of every tradition are already bringing faith questions to AI. In the U.S., people of non-Christian faiths are the most likely to use it for religious purposes every day." if en else "Personas de todas las tradiciones ya llevan sus preguntas de fe a la IA. En EE. UU., las personas de religiones no cristianas son las que más la usan cada día con fines religiosos."}</p>'
            f'<div class="numgrid">{c1}{c2}</div></div>')

NUM_CSS = r"""
/* Traditions: numbers */
.numbers{margin-bottom:clamp(40px,5vw,64px)}
.numbers h3{font:400 clamp(28px,3vw,38px)/1.1 var(--serif);margin-bottom:8px}
.numbers .nintro{color:var(--soft);max-width:64ch}
.numgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:20px}
.numcard{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:24px 26px}
.numcard h4{font:700 18px/1.3 var(--sans);margin:0 0 6px}
.numcard>p{color:var(--soft);font-size:15.5px}
.bars{list-style:none;padding:0;margin:14px 0 16px}
.bars li{display:grid;grid-template-columns:minmax(0,11.5em) minmax(0,1fr) 3em;align-items:center;gap:12px;padding:6px 0;font-size:15.5px}
.bars .bt{height:12px;background:var(--mist);border-radius:99px;overflow:hidden}
.bars .bt i{display:block;height:100%;background:var(--blue);border-radius:99px}
.bars li.hl .bt i{background:var(--coral-fill)}
.bars li.hl .bl{font-weight:700}
.bars b{text-align:right;font-variant-numeric:tabular-nums}
.numcard .src{font-size:14px;margin:0}
@media(max-width:900px){.numgrid{grid-template-columns:minmax(0,1fr)}.bars li{grid-template-columns:minmax(0,9.5em) minmax(0,1fr) 3em}}
"""
