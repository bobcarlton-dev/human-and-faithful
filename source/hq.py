def block(lang):
    en = lang == 'en'
    q = "“But I do believe that if humanity genuinely confronted this anti-human future and got clear that we didn’t want it, we would change course.”"
    if en:
        return ('<figure class="hero-quote"><img src="images/tristan-harris.jpg" alt="Tristan Harris" width="76" height="76">'
                '<div><p class="hq-k">Our collective capacity to choose a different future</p>'
                f'<blockquote>{q}</blockquote>'
                '<p class="hq-c">Tristan Harris, cofounder of the <a href="https://www.humanetech.com/" target="_blank" rel="noopener">Center for Humane Technology</a>.</p></div></figure>')
    return ('<figure class="hero-quote"><img src="images/tristan-harris.jpg" alt="Tristan Harris" width="76" height="76">'
            '<div><p class="hq-k">Nuestra capacidad colectiva de elegir otro futuro</p>'
            '<blockquote>«Pero sí creo que, si la humanidad enfrentara de verdad este futuro antihumano y tuviera claro que no lo queremos, cambiaríamos de rumbo».</blockquote>'
            f'<p class="hq-c">Tristan Harris, cofundador del <a href="https://www.humanetech.com/" target="_blank" rel="noopener">Center for Humane Technology</a>. Original en inglés: <span lang="en">{q}</span></p></div></figure>')
ANCHOR = 'fits you best.</p></div>'
CSS = """
/* Hero spotlight quote */
.hero-quote{display:grid;grid-template-columns:76px minmax(0,1fr);gap:18px;margin:30px 0 0;padding:22px 0 0;border-top:1px solid #ffffff2e}
.hero-quote img{width:76px;height:76px;border-radius:50%;object-fit:cover;filter:grayscale(.15)}
.hero-quote .hq-k{font:600 13px/1.3 var(--sans);letter-spacing:.04em;text-transform:uppercase;color:#f2a48c;margin:0 0 8px}
.hero-quote blockquote{margin:0 0 10px;font:400 clamp(21px,1.9vw,26px)/1.3 var(--serif);color:#fff}
.hero-quote .hq-c{font-size:14px;color:var(--on-navy-soft);margin:0}
.hero-quote .hq-c cite{font-style:italic}
.hero-quote .hq-c span{display:block;margin-top:6px;font-style:italic}
@media(max-width:600px){.hero-quote{grid-template-columns:56px minmax(0,1fr);gap:14px}.hero-quote img{width:56px;height:56px}}
"""
if __name__ == '__main__':
    D = '/home/claude/human-and-faithful/'
    s = open(D+'index.src.html').read()
    if 'hero-quote' not in s:
        assert s.count(ANCHOR) == 1
        s = s.replace(ANCHOR, 'fits you best.</p>' + block('en') + '</div>'); open(D+'index.src.html','w').write(s)
    c = open(D+'site.css').read()
    if 'Hero spotlight quote' not in c: open(D+'site.css','a').write(CSS)
    m = open('/home/claude/mk_es.py').read()
    if '# hero quote' not in m:
        i = m.index("open('/home/claude/es.full.html','w')")
        m = m[:i] + "\n# hero quote\nimport hq\ns=s.replace(hq.block('en'),hq.block('es'))\n" + m[i:]
        open('/home/claude/mk_es.py','w').write(m)
    print('ok')
