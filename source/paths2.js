const fs=require('fs');
const NEW={en:{
faith:{id:"faith",next:["Talk it over with someone you trust","take-a-step.html#talk"],label:"Living my faith every day",who:"For people of faith in daily life",intro:"You don’t have to lead anything to have a stake in this. These steps help you bring what you believe into the way you use AI, or choose not to.",steps:[
["Look at AI in everyday life","Short reads on friendship, work, parenting, grief and caregiving, with questions for each.","everyday-life.html"],
["Try a practice for being human","Simple habits like a walk without your phone or a handwritten note, rooted in faith traditions.","practices.html"],
["See what faith traditions say","Guidance on AI from Catholic, Protestant, Jewish, Muslim, Buddhist and interfaith groups, side by side.","traditions.html"],
["Pray about it","Prayers from many traditions for living with technology.","#pray"],
["Work through the checklist","Eighteen everyday habits. Pick one to start this week.","checklist.html"]]},
curious:{id:"curious",next:["Explore AI in everyday life","everyday-life.html"],label:"Exploring what it means to be human",who:"For the curious, the doubting and the unsure",intro:"You don’t need to belong to a congregation or be sure what you believe to explore these questions. If you care about the people in your life and the world our children will inherit, you belong here.",steps:[
["Start with what you value","A short exercise on what you want AI to be for, and what you want to keep doing yourself.","take-a-step.html"],
["Ask yourself, “What would you do?”","Ten short stories about real choices, with no single right answer.","what-would-you-do.html"],
["Try a practice for being human","Ways to pay attention, rest and connect that ask for no particular belief.","practices.html"],
["Read about life’s bigger questions","A few hand-picked books and podcasts on meaning, belonging and being human.","library.html#pick-bigger"],
["Talk it over with someone","A friend, a neighbor or anyone you trust. You don’t need a pastor for this.","take-a-step.html#talk"]]},
lead:{label:"Leading a community",who:"For clergy, staff, boards and volunteers"}},
es:{
faith:{id:"faith",next:["Conversa con alguien de confianza","es-take-a-step.html#talk"],label:"Vivir mi fe cada día",who:"Para personas de fe en la vida diaria",intro:"No tienes que dirigir nada para que esto te importe. Estos pasos te ayudan a llevar lo que crees a la forma en que usas la IA, o a decidir no usarla.",steps:[
["Mira la IA en la vida diaria","Lecturas breves sobre la amistad, el trabajo, la crianza, el duelo y el cuidado de otros, con preguntas para cada una.","es-everyday-life.html"],
["Prueba una práctica para ser humanos","Hábitos sencillos, como caminar sin el teléfono o escribir una nota a mano, con raíces en las tradiciones de fe.","es-practices.html"],
["Mira qué dicen las tradiciones de fe","Orientaciones sobre la IA de grupos católicos, protestantes, judíos, musulmanes, budistas e interreligiosos, lado a lado.","es-traditions.html"],
["Ora por esto","Oraciones de muchas tradiciones para vivir con la tecnología.","#pray"],
["Repasa la lista","Dieciocho hábitos cotidianos. Elige uno para empezar esta semana.","es-checklist.html"]]},
curious:{id:"curious",next:["Explora la IA en la vida diaria","es-everyday-life.html"],label:"Explorar qué significa ser humanos",who:"Para los curiosos, los que dudan y los que no están seguros",intro:"No necesitas pertenecer a una congregación ni estar seguro de lo que crees para explorar estas preguntas. Si te importan las personas de tu vida y el mundo que heredarán nuestros hijos, este lugar también es para ti.",steps:[
["Empieza por lo que valoras","Un ejercicio breve sobre para qué quieres la IA y qué quieres seguir haciendo tú.","es-take-a-step.html"],
["Pregúntate: “¿Qué harías tú?”","Diez historias breves sobre decisiones reales, sin una sola respuesta correcta.","es-what-would-you-do.html"],
["Prueba una práctica para ser humanos","Formas de prestar atención, descansar y conectar que no piden ninguna creencia en particular.","es-practices.html"],
["Lee sobre las grandes preguntas de la vida","Algunos libros y pódcasts elegidos sobre el sentido, la pertenencia y lo que significa ser humanos.","es-library.html#pick-bigger"],
["Conversa con alguien","Un amigo, un vecino o cualquier persona de confianza. No necesitas un pastor para esto.","es-take-a-step.html#talk"]]},
lead:{label:"Guiar una comunidad",who:"Para clérigos, personal, juntas y voluntarios"}}};
for(const l of ['en','es']){
 const f=`data-${l}.js`;let s=fs.readFileSync(f,'utf8');
 const a=s.indexOf('var PATHS=['),b=s.indexOf('\n];',a)+3;
 const P=eval(s.slice(a+10,b-1));
 const by=Object.fromEntries(P.map(p=>[p.id,p]));
 Object.assign(by.leaders,NEW[l].lead);
 const order=[NEW[l].faith,NEW[l].curious,by.parents,by.worried,by.new,by.optout,by.leaders];
 s=s.slice(0,a)+'var PATHS=[\n'+order.map(p=>JSON.stringify(p)).join(',\n')+'\n];'+s.slice(b);
 fs.writeFileSync(f,s);
 new Function(s.replace(/^\s*(const|let) /gm,'var ')+';return PATHS')();console.log(l,order.map(p=>p.id).join(','));
}
