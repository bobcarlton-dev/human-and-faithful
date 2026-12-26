FILES=['human-and-faithful/index.src.html','human-and-faithful/data-en.js','human-and-faithful/data-es.js','mk_es.py','es.old.html','act.py','split.py','seo.py','life.py','hold.py','trad.py','prayerlib.py','prayers4.py','conv.py','guides2.py','edits.py']
def fix(pairs):
    T={}
    for f in FILES:
        try: T[f]=open('/home/claude/'+f).read()
        except FileNotFoundError: pass
    for o,n in pairs:
        hit=[f for f in T if o in T[f]]
        print(('OK  ' if hit else 'MISS')+f' {len(hit)} '+o[:60])
        for f in hit: T[f]=T[f].replace(o,n)
    for f,s in T.items(): open('/home/claude/'+f,'w').write(s)
