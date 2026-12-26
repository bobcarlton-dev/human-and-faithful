# re-insert life.block('en') into index.src.html
import sys; sys.path.insert(0,'/home/claude'); import importlib, life
p='/home/claude/human-and-faithful/index.src.html'; s=open(p).read()
a=s.index('<section class="sec" id="everyday"'); b=s.index('</section>', s.index('<section class="sec" id="together"'))+len('</section>')
s=s[:a]+life.block('en')+s[b:]; open(p,'w').write(s); print('life synced')
