import sys
SRC='/home/claude/human-and-faithful/index.src.html'; MK='/home/claude/mk_es.py'
def pair(eo,en,so,sn):
    s=open(SRC).read(); m=open(MK).read()
    assert s.count(eo)==1, ('src',eo[:60],s.count(eo))
    assert m.count(eo)==1, ('mk-en',eo[:60],m.count(eo))
    assert m.count(so)==1, ('mk-es',so[:60],m.count(so))
    open(SRC,'w').write(s.replace(eo,en)); open(MK,'w').write(m.replace(eo,en).replace(so,sn))
