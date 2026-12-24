import re,sys,json,subprocess
def syl(w):
    w=re.sub(r'[^a-z]','',w.lower())
    if not w: return 0
    if len(w)<=3: return 1
    w=re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$','',w); w=re.sub(r'^y','',w)
    return max(1,len(re.findall(r'[aeiouy]{1,2}',w)))
class _T:
    def _c(self,t):
        sents=[x for x in re.split(r'(?<=[.?!:])\s+',t) if x.strip()] or [t]
        words=re.findall(r"[A-Za-z’']+",t) or ['a']
        return len(sents),len(words),sum(syl(w) for w in words)
    def flesch_kincaid_grade(self,t):
        s,w,y=self._c(t);return round(0.39*w/s+11.8*y/w-15.59,1)
    def flesch_reading_ease(self,t):
        s,w,y=self._c(t);return round(206.835-1.015*w/s-84.6*y/w,1)
textstat=_T()
from html.parser import HTMLParser
def page_text(path):
    s=open(path).read()
    s=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',s,flags=re.S)
    s=re.sub(r'<figure.*?</figure>',' ',s,flags=re.S)
    blocks=re.split(r'</(?:p|li|h1|h2|h3|dd|blockquote|legend|span|q|div)>',s)
    out=[]
    for b in blocks:
        t=re.sub(r'<[^>]+>',' ',b);t=re.sub(r'\s+',' ',t).strip()
        t=t.replace('&amp;','&')
        if len(t.split())>=8: out.append(t)
    return out
def data_text(path):
    js=subprocess.run(['node','-e',f"const fs=require('fs');eval(fs.readFileSync('{path}','utf8').replace(/^var /gm,'global.'));"
      "const o=[];G.forEach(g=>o.push(g[1]));Object.values(R).flat().forEach(r=>o.push(r[2]));PATHS.forEach(p=>{o.push(p.intro);p.steps.forEach(s=>o.push(s[1]))});"
      "Object.values(HELP).forEach(v=>typeof v==='string'&&o.push(v));console.log(JSON.stringify(o))"],capture_output=True,text=True).stdout
    return json.loads(js)
blocks=page_text(sys.argv[1])+data_text(sys.argv[2])
allt=' '.join(blocks)
print('Overall FK grade:',textstat.flesch_kincaid_grade(allt),' Flesch ease:',textstat.flesch_reading_ease(allt))
long=[]
for b in blocks:
    for snt in re.split(r'(?<=[.?!])\s+',b):
        w=len(snt.split())
        g=textstat.flesch_kincaid_grade(snt) if w>=6 else 0
        if w>22 or g>11: long.append((round(g,1),w,snt))
long.sort(reverse=True)
print(len(long),'hard sentences')
for g,w,s in long[:int(sys.argv[3]) if len(sys.argv)>3 else 60]: print(f'[{g} | {w}w] {s}')
