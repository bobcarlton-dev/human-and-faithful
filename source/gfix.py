import glob
FILES=['human-and-faithful/index.src.html','human-and-faithful/data-en.js','human-and-faithful/data-es.js','mk_es.py','es.old.html','act.py','split.py','seo.py','life.py','stats.py']
def fix(pairs):
    T={f:open('/home/claude/'+f).read() for f in FILES}
    for o,n in pairs:
        hit=[f for f in FILES if o in T[f]]
        if not hit: print('NOT FOUND:',o[:70]); continue
        for f in hit: T[f]=T[f].replace(o,n)
    for f in FILES: open('/home/claude/'+f,'w').write(T[f])
