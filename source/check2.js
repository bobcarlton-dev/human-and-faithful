const fs=require('fs');
const P={en:[
{h:"Understand it",items:[
["Learn the basic words","Read five glossary terms this week, starting with chatbot, hallucination and training data. Then explain one to someone else."],
["Follow one trusted source","Pick one newsletter or podcast from Resources and give it ten minutes a week."],
["Learn about AI, whether or not you use it","Watch one short video on how AI works. You don’t have to use AI to understand what it’s doing around you."]]},
{h:"A helper, not a stand-in",items:[
["Decide what stays human","Write down three things you will always do yourself, like visiting the sick, praying with someone or writing a condolence note."],
["Look for what’s missing","After an answer, ask whose voices are missing and whether it left faith out or favored one tradition. Then ask how your own tradition would answer."],
["Use AI backstage, be present frontstage","Let AI help with research, scheduling and paperwork so you have more time with people. Make sure no one thinks they’re talking with you when AI is in the middle."]]},
{h:"Protect your information",items:[
["Keep private stories out of AI","Private stories are not prompts. When someone trusts you with their health, family or faith, keep their words out. Never type in names, health details or children’s information."],
["Turn off training on your chats","Open your chatbot’s settings, find the data or privacy controls and turn off the option that lets the company train on your chats. This helps, but it doesn’t make your chats private, and settings differ by company. Keep sensitive details out either way."],
["Protect your information wherever you use AI","At work, at school or at the doctor’s office, ask what happens to what you type and who can see it. If you aren’t sure, leave it out."]]},
{h:"Stay close to people",items:[
["Keep a human option","When you share something made with AI’s help, give people a way to reach you in person or by phone."],
["Help someone else use it well","If you set up AI for a parent or friend, check that it works for them, with large text, read-aloud or their own language."],
["Learn something together","Spend 20 minutes with a friend, grandchild or neighbor learning something new, about AI or about anything at all."]]},
{h:"Be honest and creative",items:[
["Start with your own ideas","Write your first thoughts before you ask AI. Use it when you’re stuck, and keep the final words yours."],
["Read every word, then say AI helped","Check facts, names and quotes, and rewrite what doesn’t sound like you. If you share it, add a short note, like “Drafted with help from AI.”"],
["Be honest with young people","Tell kids and teens how you use AI yourself. Rules feel unfair when adults secretly use the same tools they ban."]]},
{h:"Set your own boundaries",items:[
["Decide on your own boundaries","Write down where you will and won’t use AI. Then ask your workplace, school or faith community what their rules are."],
["Start a conversation with someone you trust","Ask a friend or family member how AI shows up in their life, and tell them how it shows up in yours."],
["Make regular time for rest","Pick a regular time, like one evening a week, to set screens aside for rest, reflection and the people you love."]]}],
es:[
{h:"Entiéndela",items:[
["Aprende las palabras básicas","Lee cinco términos del glosario esta semana, empezando por chatbot, alucinación y datos de entrenamiento. Luego explícale uno a otra persona."],
["Sigue una fuente confiable","Elige un boletín o pódcast de Recursos y dedícale diez minutos a la semana."],
["Aprende sobre la IA, la uses o no","Mira un video breve sobre cómo funciona la IA. No necesitas usarla para entender lo que hace a tu alrededor."]]},
{h:"Ayuda, no reemplazo",items:[
["Decide qué sigue siendo humano","Anota tres cosas que siempre harás tú, como visitar a un enfermo, orar con alguien o escribir una nota de pésame."],
["Busca lo que falta","Después de una respuesta, pregúntate qué voces faltan y si dejó fuera la fe o favoreció una tradición. Luego pregúntate cómo respondería tu propia tradición."],
["Usa la IA tras bambalinas y está presente al frente","Deja que la IA ayude con la investigación, la agenda y el papeleo para tener más tiempo con la gente. Asegúrate de que nadie crea que habla contigo cuando la IA está de por medio."]]},
{h:"Protege tu información",items:[
["Deja las historias privadas fuera de la IA","Las historias privadas no son instrucciones para una máquina. Cuando alguien te confía algo sobre su salud, su familia o su fe, no escribas sus palabras en la IA. Nunca incluyas nombres, datos de salud ni información de niños."],
["Desactiva el entrenamiento con tus chats","Abre la configuración de tu chatbot, busca los controles de datos o privacidad y desactiva la opción que permite a la empresa entrenar con tus chats. Esto ayuda, pero no hace privados tus chats, y la configuración cambia según la empresa. De todos modos, no incluyas datos delicados."],
["Protege tu información dondequiera que uses la IA","En el trabajo, en la escuela o en el consultorio médico, pregunta qué pasa con lo que escribes y quién puede verlo. Si no estás seguro, no lo incluyas."]]},
{h:"Mantente cerca de la gente",items:[
["Ofrece una opción humana","Cuando compartas algo hecho con ayuda de la IA, da a la gente una forma de comunicarse contigo en persona o por teléfono."],
["Ayuda a otros a usarla bien","Si le configuras la IA a tu mamá, tu papá o un amigo, revisa que le funcione, con letra grande, lectura en voz alta o en su propio idioma."],
["Aprendan algo juntos","Pasa 20 minutos con un amigo, un nieto o un vecino aprendiendo algo nuevo, sobre la IA o sobre cualquier otra cosa."]]},
{h:"Sé honesto y creativo",items:[
["Empieza con tus propias ideas","Escribe tus primeras ideas antes de preguntarle a la IA. Úsala cuando te atasques y deja que las palabras finales sean tuyas."],
["Lee cada palabra y di que te ayudó la IA","Revisa datos, nombres y citas, y reescribe lo que no suene a ti. Si lo compartes, agrega una nota breve, como “Redactado con ayuda de IA”."],
["Sé honesto con los jóvenes","Cuéntales a niños y adolescentes cómo usas tú la IA. Las reglas parecen injustas cuando los adultos usan a escondidas las mismas herramientas que prohíben."]]},
{h:"Pon tus propios límites",items:[
["Decide tus propios límites","Anota dónde usarás la IA y dónde no. Luego pregunta cuáles son las reglas de tu trabajo, tu escuela o tu comunidad de fe."],
["Conversa con alguien de confianza","Pregúntale a un amigo o familiar cómo aparece la IA en su vida, y cuéntale cómo aparece en la tuya."],
["Haz tiempo regular para descansar","Elige un momento fijo, como una noche a la semana, para dejar las pantallas a un lado y dedicarlo al descanso, la reflexión y las personas que quieres."]]}]};
const L={en:{h:"For people who lead a group or congregation",note:"An optional list for clergy, staff, boards and volunteers.",items:[
["Write or update your AI policy","Find out what your denomination or network says about AI. If there’s no policy, draft a one-page version with a few others."],
["Use approved accounts for ministry","Choose the accounts and tools your community will use for its work, and tell people which ones they are."],
["Explain how your group uses AI","If your group or congregation uses AI, explain how at a meeting or in a newsletter."],
["Put AI on the agenda","Set aside ten minutes in a meeting for questions and worries about AI. Every three months, ask what’s helping and what needs to change."],
["Check tools for accessibility","Before you choose a tool, try it with a screen reader, captions or read-aloud, and in the languages your community speaks."],
["Teach one person this month","Sit with someone newer to AI for 20 minutes. Ask them to teach you something too."],
["Keep a technology Sabbath together","Choose a regular time when your community sets screens aside for rest, prayer and people."]]},
es:{h:"Para quienes guían un grupo o una congregación",note:"Una lista opcional para clérigos, personal, juntas y voluntarios.",items:[
["Escribe o actualiza la política de IA","Averigua qué dice sobre la IA tu denominación o tu red. Si no hay política, redacten entre varios un borrador de una página."],
["Usa cuentas aprobadas para el ministerio","Elijan las cuentas y herramientas que usará la comunidad para su trabajo, y díganle a la gente cuáles son."],
["Explica cómo usa la IA tu grupo","Si tu grupo o tu congregación usa la IA, explica cómo en una reunión o en un boletín."],
["Pon la IA en la agenda","Reserva diez minutos en una reunión para preguntas y preocupaciones sobre la IA. Cada tres meses, pregunten qué ayuda y qué hay que cambiar."],
["Revisa la accesibilidad","Antes de elegir una herramienta, pruébala con lector de pantalla, subtítulos o lectura en voz alta, y en los idiomas de tu comunidad."],
["Enséñale a una persona este mes","Siéntate 20 minutos con alguien que sabe menos de IA. Pídele que también te enseñe algo."],
["Guarden juntos un sabbat de la tecnología","Elijan un momento fijo en que la comunidad deje las pantallas a un lado para el descanso, la oración y las personas."]]}};
for(const l of ['en','es']){const f=`/home/claude/human-and-faithful/data-${l}.js`;let s=fs.readFileSync(f,'utf8');
 const a=s.search(/\n(var|const|let) CHECK\s*=/);const start=s.indexOf('=',a)+1;
 // find end: matching bracket
 let i=s.indexOf('[',start),d=0,j=i;for(;j<s.length;j++){const c=s[j];if(c==='"'){j++;while(s[j]!=='"'){if(s[j]==='\\')j++;j++}continue}if(c==='[')d++;else if(c===']'){d--;if(d===0)break}}
 let end=j+1;if(s[end]===';')end++;
 s=s.slice(0,i)+JSON.stringify(P[l])+';\nvar CHECK_LEAD='+JSON.stringify(L[l])+';'+s.slice(end).replace(/^;/,'');
 fs.writeFileSync(f,s);const r=new Function(s.replace(/^\s*(const|let) /gm,'var ')+';return [CHECK,CHECK_LEAD]')();console.log(l,r[0].length,r[0].reduce((n,g)=>n+g.items.length,0),r[1].items.length)}
