FBI='https://www.ic3.gov/PSA/2024/PSA241203'
IC3='https://www.ic3.gov/'
en=f"""('scams','Fakes and scams',
   ['AI makes it cheap to fake a voice, a face or a photo. Scammers can clone a loved one’s voice from a short clip and call with a fake emergency. They also use fake video calls, fake profiles and AI-written messages with no spelling mistakes to give them away. The <a href="{FBI}">FBI has warned</a> about all of these tricks.',
    'Your best defense is to slow down. Agree on a family code word that a caller has to know. If a call or message asks for money in a hurry, hang up and call back at a number you already have. Never send money, gift cards or cryptocurrency to someone you know only online or by phone.',
    'With photos and video, look for odd hands, eyes or teeth, shadows that don’t match and movement that seems off. Keep your accounts private, and limit how much of your voice and face you post. If you’ve been scammed, report it to the <a href="{IC3}">FBI’s Internet Crime Complaint Center</a>. Reporting it helps protect others.'],
   'Jesus told his followers to be “wise as serpents and innocent as doves” (Matthew 10:16). Caring for your neighbors includes warning them. A quick call to an older relative about these scams is a real act of love.',
   ['Does my family have a code word yet?','Who in my life is most likely to get one of these calls?','What would I do if a call sounded exactly like someone I love?'],
   'Tonight, agree on a family code word. Then call an older relative and tell them about voice-cloning scams.', []),
  """
es=f"""('scams','Falsificaciones y estafas',
   ['La IA hace que sea barato falsificar una voz, una cara o una foto. Los estafadores pueden clonar la voz de un ser querido a partir de un clip corto y llamar con una emergencia falsa. También usan videollamadas falsas, perfiles falsos y mensajes escritos con IA, sin errores de ortografía que los delaten. El <a href="{FBI}">FBI ha advertido</a> sobre todos estos trucos (en inglés).',
    'Tu mejor defensa es ir más despacio. Acuerden en familia una palabra clave que quien llama tenga que saber. Si una llamada o un mensaje pide dinero con prisa, cuelga y devuelve la llamada a un número que ya tengas. Nunca envíes dinero, tarjetas de regalo ni criptomonedas a alguien que solo conoces en línea o por teléfono.',
    'En fotos y videos, fíjate en manos, ojos o dientes extraños, sombras que no coinciden y movimientos que parecen raros. Mantén tus cuentas privadas y limita cuánto de tu voz y tu cara publicas. Si fuiste víctima de una estafa, repórtala al <a href="{IC3}">Centro de Denuncias de Delitos por Internet del FBI</a> (en inglés). Reportarla ayuda a proteger a otros.'],
   'Jesús pidió a sus seguidores que fueran «astutos como serpientes y sencillos como palomas» (Mateo 10:16). Cuidar a tus vecinos incluye advertirles. Una llamada rápida a un familiar mayor sobre estas estafas es un verdadero acto de amor.',
   ['¿Ya tiene mi familia una palabra clave?','¿Quién en mi vida es más probable que reciba una de estas llamadas?','¿Qué haría si una llamada sonara exactamente como alguien que quiero?'],
   'Esta noche, acuerden una palabra clave en familia. Luego llama a un familiar mayor y cuéntale sobre las estafas que clonan voces.', []),
  """
p='/home/claude/life.py';s=open(p).read()
assert "('scams'" not in s
for tag,blk in [("('datacenter','When a data center comes to your town'",en),("('datacenter','Cuando llega un centro de datos a tu pueblo'",es)]:
    i=s.index(tag);s=s[:i]+blk+s[i:]
open(p,'w').write(s)
p='/home/claude/worries.py';w=open(p).read()
w=w.replace("'Can I trust what I see and hear?','questions.html'","'Can I trust what I see and hear?','everyday-life.html#l-scams'").replace("'¿Puedo confiar en lo que veo y oigo?','es-questions.html'","'¿Puedo confiar en lo que veo y oigo?','es-everyday-life.html#l-scams'")
open(p,'w').write(w)
import sys;sys.path.insert(0,'/home/claude');import worries
p='/home/claude/human-and-faithful/index.src.html';t=open(p).read()
a=t.index('<section class="sec" id="worries"');b=t.index('</section>',a)+len('</section>')
t=t[:a]+worries.block('en')+t[b:];open(p,'w').write(t)
