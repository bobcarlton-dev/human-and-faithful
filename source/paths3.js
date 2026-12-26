const fs=require('fs');
const C={en:{
 new:["I’m trying to understand AI","What AI is and where it already shows up."],
 worried:["I’m worried about someone I love","Loneliness and AI companions."],
 parents:["I’m raising children","Helping young people grow up with care and confidence."],
 future:["I’m worried about my future","Your work and your sense of purpose."],
 curious:["I’m exploring life’s bigger questions","What it means to be human, whatever you believe."],
 optout:["I want to set limits","Protecting your attention and your choice to say no."],
 faith:["I want to live my faith every day","Bringing what you believe into how you use AI."],
 leaders:["I lead a community","For clergy, staff, boards and volunteers."]},
es:{
 new:["Quiero entender la IA","Qué es la IA y dónde ya aparece."],
 worried:["Me preocupa alguien que quiero","La soledad y los compañeros de IA."],
 parents:["Estoy criando niños","Ayudar a los jóvenes a crecer con cuidado y confianza."],
 future:["Me preocupa mi futuro","Tu trabajo y tu sentido de propósito."],
 curious:["Exploro las grandes preguntas de la vida","Qué significa ser humanos, creas lo que creas."],
 optout:["Quiero poner límites","Proteger tu atención y tu decisión de decir que no."],
 faith:["Quiero vivir mi fe cada día","Llevar lo que crees a la forma en que usas la IA."],
 leaders:["Guío una comunidad","Para clérigos, personal, juntas y voluntarios."]}};
const FUT={en:{id:"future",next:["Talk it over with someone you trust","take-a-step.html#talk"],label:"Worried about my future",who:"Work and purpose",intro:"AI is changing many kinds of work. These steps help you think about your work, and your worth, with a clear head.",steps:[
["Read about work and purpose","A short read with questions and one thing to try.","everyday-life.html#l-work"],
["See which jobs are changing","Plain answers on where AI is changing work and what still needs people.","questions.html"],
["Talk through a real choice","A short story about AI at work, with questions to discuss.","what-would-you-do.html#d-review"],
["Try a practice for being human","Small habits that remind you your worth isn’t your output.","practices.html"],
["Pray about it","Prayers from many traditions for living with technology.","#pray"]]},
es:{id:"future",next:["Conversa con alguien de confianza","es-take-a-step.html#talk"],label:"Me preocupa mi futuro",who:"El trabajo y el propósito",intro:"La IA está cambiando muchos tipos de trabajo. Estos pasos te ayudan a pensar con calma en tu trabajo y en tu valor.",steps:[
["Lee sobre el trabajo y el propósito","Una lectura breve con preguntas y algo para probar.","es-everyday-life.html#l-work"],
["Mira qué trabajos están cambiando","Respuestas sencillas sobre dónde la IA cambia el trabajo y qué sigue necesitando personas.","es-questions.html"],
["Conversa sobre una decisión real","Una historia breve sobre la IA en el trabajo, con preguntas para conversar.","es-what-would-you-do.html#d-review"],
["Prueba una práctica para ser humanos","Hábitos pequeños que te recuerdan que tu valor no es lo que produces.","es-practices.html"],
["Ora por esto","Oraciones de muchas tradiciones para vivir con la tecnología.","#pray"]]}};
const ORDER=['new','worried','parents','future','curious','optout','faith','leaders'];
for(const l of ['en','es']){
 const f=`data-${l}.js`;let s=fs.readFileSync(f,'utf8');
 const a=s.indexOf('var PATHS=['),b=s.indexOf('\n];',a)+3;
 const P=eval(s.slice(a+10,b-1));const by=Object.fromEntries(P.map(p=>[p.id,p]));by.future=by.future||FUT[l];
 const out=ORDER.map(id=>Object.assign(by[id],{card:C[l][id][0],sub:C[l][id][1]}));
 s=s.slice(0,a)+'var PATHS=[\n'+out.map(p=>JSON.stringify(p)).join(',\n')+'\n];'+s.slice(b);
 fs.writeFileSync(f,s);new Function(s.replace(/^\s*(const|let) /gm,'var ')+';return PATHS')();console.log(l,out.map(p=>p.id).join(','));
}
