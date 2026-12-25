import json,re,html
B=json.load(open('/tmp/sr/blocks.json'))
ZW='\u200b'
def inline(t,keep_br=False):
    t=t.replace(ZW+' ','\x00').replace(ZW,'\x00')
    # merge adjacent link fragments with same url
    t=re.sub(r'\]\]\s*\[\[','\x01',t)
    def link(m):
        parts=m.group(1).split('\x01'); txt='';url=None;out=''
        for p in parts:
            if '|' in p:
                a,u=p.rsplit('|',1)
                if url and u!=url: out+=f'<a href="{html.escape(url)}">{txt}</a>'; txt=''
                url=u; txt+=a
            else: txt+=p
        return out+f'<a href="{html.escape(url)}">{txt}</a>' if url else txt
    t=re.sub(r'\[\[(.*?)\]\]',link,t)
    t=re.sub(r'\*\*\s*\*\*','',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'(?<![\w/])_(.+?)_(?![\w])',r'<i>\1</i>',t)
    t=t.replace('</b><b>','').replace('</i> <i>',' ').replace('</i><i>','')
    t=re.sub(r'\s+',' ',t).strip()
    t=t.replace('\x00','<br>' if keep_br else ' ')
    t=re.sub(r'(<br>\s*)+$','',t); t=re.sub(r' +',' ',t).replace(' <br>','<br>').replace('<br> ','<br>')
    return t
def kind(o):
    t=o['t']
    if o['sz']>=19: return 'h1'
    if o['p']==2 and o['sz']==13: return 'toc'
    if o['p']==2 and o['sz']==16: return 'tochead'
    if o['sz']>=14 or (o['sz']==16): return 'h2'
    if o['sz']==12 and o['c']==6710886: return 'h3'
    if o['c']==16777215: return 'th'
    if t.startswith('●'): return 'li'
    if re.match(r'^\d+\.'+ZW,t): return 'oli'
    if o['i'] and o['c']==4884200: return 'quote'
    if t.lstrip('*').startswith('TL;DR') or (o['c']==4884200 and not o['i']): return 'tldr'
    if o['x']>=78 and o['p']<50: return 'emph'
    if o['sz']==10.5 and o['c']==2106408 and o['p']<50: return 'box'
    return 'p'
items=[]
for o in B:
    if o['p'] in (35,): continue
    k=kind(o); items.append([k,o])
# merge paragraph continuations across pages
out=[]
for k,o in items:
    if out and k in('p','li','oli') and out[-1][0] in ('p','li','oli') and o['p']!=out[-1][1]['p']:
        prev=re.sub(r'[*_\]\s]+$','',out[-1][1]['t'])
        if prev and prev[-1] not in '.?!:”"’)' and not o['t'].startswith(('●',)) and not re.match(r'^\d+\.'+ZW,o['t']) and (o['t'][:1].islower() or o['t'][:1] in '“'):
            out[-1][1]=dict(out[-1][1]); out[-1][1]['t']+=' '+o['t']; continue
    out.append([k,o])
json.dump(out,open('/home/claude/guide/summit/items.json','w'),ensure_ascii=False)
# render
H=[]; open_list=None; chap=0; toc=[]
def close():
    global open_list
    if open_list: H.append('</%s>'%open_list); open_list=None
for k,o in out:
    worship=o['p']>=50
    t=inline(o['t'],keep_br=worship)
    if k in('li','oli'):
        t=re.sub(r'^●\s*','',t); t=re.sub(r'^\d+\.\s*','',t)
        tag='ul' if k=='li' else 'ol'
        if open_list!=tag: close(); H.append('<%s>'%tag); open_list=tag
        H.append('<li>%s</li>'%t); continue
    close()
    if k in('toc','tochead','th'): continue
    if k=='h1':
        chap+=1; plain=re.sub('<[^>]+>','',t)
        m=re.match(r'(Day \d+|Appendix \d+):\s*(.*)',plain)
        kick,title=(m.group(1),m.group(2)) if m else ('',plain)
        aid='c%d'%chap; toc.append((kick,title,aid))
        H.append(f'<section class="ch" id="{aid}"><div class="ck">{kick}</div><h1>{title}</h1></section>')
    elif k=='h2': H.append('<h2>%s</h2>'%t)
    elif k=='h3': H.append('<h3>%s</h3>'%t)
    elif k=='quote': H.append('<blockquote class="pull">%s</blockquote>'%re.sub(r'</?i>','',t))
    elif k=='emph': H.append('<p class="emph">%s</p>'%t)
    elif k=='tldr': H.append('<p class="tldr">%s</p>'%re.sub(r'^(<b>)?TL;DR[.:]?\s*(</b>)?\s*','<b>In brief.</b> ',t))
    elif k=='box': H.append('<p class="box">%s</p>'%t)
    else: H.append('<p%s>%s</p>'%(' class="w"' if worship else '',t))
close()
open('/home/claude/guide/summit/body.html','w').write('\n'.join(H))
json.dump(toc,open('/home/claude/guide/summit/toc.json','w'))
print(len(H),toc)
