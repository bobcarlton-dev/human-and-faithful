ROAD='https://www.humanetech.com/ai-roadmap'
EN=('\n      <article class="guide">\n        <figure class="ph" data-img="guide-act"><span class="slot">Guide cover</span></figure>\n        <div class="tag">Guide · 6 pages</div>\n        <h3>Speak up together</h3>\n        <p>For one person, a household or a whole congregation. It includes a statement to adopt, questions to discuss, words to borrow, groups to join and a 30-day plan.</p>\n        <a class="dl" href="files/Speak-Up-Together-guide.pdf" target="_blank" rel="noopener">Download PDF</a>\n      </article>'
    '\n      <article class="guide">\n        <figure class="ph" data-img="guide-roadmap" data-alt="Cover of The AI Roadmap"><span class="slot">Cover</span></figure>\n        <div class="tag">Report · 36 pages · 2026 · Center for Humane Technology</div>\n        <h3>The AI Roadmap</h3>\n        <p>Seven principles for how AI should be built and governed, what is already moving in policy and research, and five first steps, with sources.</p>\n        <a class="dl ext" href="'+ROAD+'" target="_blank" rel="noopener">Read on their site</a>\n      </article>')
ES=('\n      <article class="guide">\n        <figure class="ph" data-img="guide-act"><span class="slot">Portada de la guía</span></figure>\n        <div class="tag">Guía · 6 páginas</div>\n        <h3>Alcemos la voz juntos</h3>\n        <p>Para una persona, una familia o toda una congregación. Incluye una declaración para adoptar, preguntas para conversar, textos para usar, grupos a los que sumarse y un plan de 30 días. En inglés.</p>\n        <a class="dl" href="files/Speak-Up-Together-guide.pdf" target="_blank" rel="noopener">Descargar PDF</a>\n      </article>'
    '\n      <article class="guide">\n        <figure class="ph" data-img="guide-roadmap" data-alt="Portada de The AI Roadmap"><span class="slot">Portada</span></figure>\n        <div class="tag">Informe · 36 páginas · 2026 · Center for Humane Technology</div>\n        <h3>The AI Roadmap</h3>\n        <p>Siete principios sobre cómo se debe construir y gobernar la IA, lo que ya avanza en políticas e investigación, y cinco primeros pasos, con fuentes. En inglés.</p>\n        <a class="dl ext" href="'+ROAD+'" target="_blank" rel="noopener">Leer en su sitio</a>\n      </article>')
ANCHOR='<a class="dl" href="files/Living-Inside-AI.pdf" target="_blank" rel="noopener">Download PDF</a>\n      </article>'
if __name__=='__main__':
    D='/home/claude/human-and-faithful/'
    s=open(D+'index.src.html').read()
    if 'guide-act' not in s:
        assert s.count(ANCHOR)==1; s=s.replace(ANCHOR,ANCHOR+EN)
    s=s.replace('<p>Short PDFs for one person or a small group, plus a longer research report.</p>','<p>Short PDFs for one person or a small group, plus longer reports.</p>')
    open(D+'index.src.html','w').write(s)
    m=open('/home/claude/mk_es.py').read()
    m=m.replace('<p>Short PDFs for one person or a small group, plus a longer research report.</p>','<p>Short PDFs for one person or a small group, plus longer reports.</p>')
    if '# guides2' not in m:
        k=m.index("open('/home/claude/es.full.html','w')")
        m=m[:k]+"\n# guides2\nimport guides2\ns=s.replace(guides2.EN,guides2.ES)\ns=s.replace('<p>Short PDFs for one person or a small group, plus longer reports.</p>','<p>PDF breves para una persona o un grupo pequeño, y algunos informes más largos. Por ahora están en inglés.</p>')\n"+m[k:]
    open('/home/claude/mk_es.py','w').write(m)
    c=open(D+'site.css').read()
    c=c.replace('.guides{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}','.guides{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 24px}')
    c=c.replace('.guide .ph{aspect-ratio:4/5;','.guide .ph{aspect-ratio:4/3;')
    if '.guide .dl.ext' not in c: c+='.guide .dl.ext::after{content:"↗"}\n.guide .ph[data-img=guide-roadmap] img{object-fit:contain;background:#fff}\n'
    open(D+'site.css','w').write(c)
    print('ok')
