import re
def sub(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        if a not in s: print('MISS',p,a[:60]); continue
        s=s.replace(a,b)
    open(p,'w').write(s)
def drop(p,start):
    s=open(p).read();m=re.search(r',?\s*\[\s*"'+re.escape(start)+r'".*?\]',s,re.S)
    if not m: print('MISS drop',p,start);return
    s=s[:m.start()]+s[m.end():];open(p,'w').write(s)
for p in ['data-en.js','data-es.js']:
    drop(p,'The AGI Chronicles (Kevin Roose)')
drop('data-en.js','Magnifica Humanitas (Pope Leo XIV)')
drop('data-es.js','Magnifica Humanitas (papa León XIV)')
T=[('"How AI Works (in 14 Minutes)"','"How AI Works (15 min)"'),
('"The Hidden Biases Built Into Every AI System"','"The Hidden Biases Built Into Every AI System (77 min)"'),
('"AI and the City of God"','"AI and the City of God (64 min)"'),
('"Social Media Wanted Attention. AI Wants Our Attachment"','"Social Media Wanted Attention. AI Wants Our Attachment (75 min)"'),
('"Staying Human in the Age of AI"','"Staying Human in the Age of AI (40 min)"'),
('"AI, Consciousness and the Future of Humanity"','"AI, Consciousness and the Future of Humanity (67 min)"')]
sub('data-en.js',T+[
("Anthropic’s Chloe Lubinski explains in plain terms how chatbots work and why the people who build them need moral wisdom.","Chloe Lubinski of Anthropic explains in plain terms how chatbots work and why the people who build them need moral wisdom. June 2026."),
("about bias, surveillance and what happens to the data we share.\"","about bias, surveillance and what happens to the data we share. April 2026.\""),
("A December 2026 webinar from Virginia Theological Seminary. Peter Levenstrong, Rowan Williams and Bishop Andy Doyle look at AI through the eyes of St. Augustine. 64 minutes.","Peter Levenstrong, Rowan Williams and Bishop Andy Doyle look at AI through the eyes of St. Augustine in a Virginia Theological Seminary webinar. December 2026."),
("Author Andy Crouch talks with The Echoes Podcast, from the H. E. Butt Foundation, about staying human in an age of AI.","Andy Crouch talks with The Echoes Podcast, from the H. E. Butt Foundation, about staying human in an age of AI. March 2026."),
("Historian Yuval Noah Harari and Microsoft AI CEO Mustafa Suleyman debate whether AI will bring abundance or leave us unable to understand our own world, and why intelligence is not the same as consciousness. November 2026.","Yuval Noah Harari and Mustafa Suleyman, the CEO of Microsoft AI, debate whether AI will bring abundance and why intelligence is not the same as consciousness. November 2026."),
("loved in a world full of technology.\"","loved in a world full of technology. April 2022.\""),
("as machines take on more of our thinking.\"","as machines take on more of our thinking. June 2024.\""),
("change the way we care for one another.\"","change the way we care for one another. September 2026.\""),
("A 1985 classic on how media","A classic on how media"),
("a warning about feeds and chatbots.\"","a warning about feeds and chatbots. October 1985.\""),
("Written for parents.\"","Written for parents. July 2026.\""),
("using faith and AI. 2026.\"","using faith and AI. November 2026.\""),
("Our full listing of 28 statements on AI, side by side, from Catholic,","Our full listing of 28 statements on AI, side by side, including Pope Leo XIV’s Magnifica Humanitas. They come from Catholic,"),
])
sub('data-es.js',T+[
("explica con palabras sencillas cómo funcionan los chatbots y por qué quienes los crean necesitan sabiduría moral. En inglés.","explica con palabras sencillas cómo funcionan los chatbots y por qué quienes los crean necesitan sabiduría moral. Junio de 2026, en inglés."),
("lo que pasa con los datos que compartimos. En inglés.","lo que pasa con los datos que compartimos. Abril de 2026, en inglés."),
("Un seminario web de diciembre de 2026 del Seminario Teológico de Virginia. Peter Levenstrong, Rowan Williams y el obispo Andy Doyle miran la IA con los ojos de san Agustín. 64 minutos, en inglés.","Peter Levenstrong, Rowan Williams y el obispo Andy Doyle miran la IA con los ojos de san Agustín en un seminario web del Seminario Teológico de Virginia. Diciembre de 2026, en inglés."),
("El autor Andy Crouch conversa en The Echoes Podcast, de la Fundación H. E. Butt, sobre cómo seguir siendo humanos en la era de la IA. En inglés.","Andy Crouch conversa en The Echoes Podcast, de la Fundación H. E. Butt, sobre cómo seguir siendo humanos en la era de la IA. Marzo de 2026, en inglés."),
("El historiador Yuval Noah Harari y el director de Microsoft AI, Mustafa Suleyman, debaten si la IA traerá abundancia o nos dejará sin entender nuestro propio mundo, y por qué la inteligencia no es lo mismo que la conciencia.","Yuval Noah Harari y Mustafa Suleyman, director de Microsoft AI, debaten si la IA traerá abundancia y por qué la inteligencia no es lo mismo que la conciencia."),
("en un mundo lleno de tecnología.\"","en un mundo lleno de tecnología. Abril de 2022 (en inglés).\""),
("piensan cada vez más por nosotros.\"","piensan cada vez más por nosotros. Junio de 2024 (en inglés).\""),
("nos cuidamos unos a otros.\"","nos cuidamos unos a otros. Septiembre de 2026 (en inglés).\""),
("Un clásico de 1985 sobre","Un clásico sobre"),
("los feeds y los chatbots (en inglés).","los feeds y los chatbots. Octubre de 1985 (en inglés)."),
("Escrito para madres y padres (en inglés).","Escrito para madres y padres. Julio de 2026 (en inglés)."),
("la fe y la IA. 2026 (en inglés).","la fe y la IA. Noviembre de 2026 (en inglés)."),
("Nuestra lista completa de 28 documentos sobre la IA, uno al lado del otro, de grupos","Nuestra lista completa de 28 documentos sobre la IA, uno al lado del otro, incluida Magnifica Humanitas del papa León XIV. Vienen de grupos"),
])
