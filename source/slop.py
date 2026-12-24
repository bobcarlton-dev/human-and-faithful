import re,sys
s=open(sys.argv[1]).read()
t=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',s,flags=re.S);t=re.sub(r'<[^>]+>',' ',t);t=re.sub(r'\s+',' ',t)
both=t+' '+open(sys.argv[2]).read()
A="['\u2019]"
pats=[r'\bjourney',r'\bnavigat',r'\bdelve',r'\bunlock',r'\bseamless',r'\blandscape\b',r'\bempower',r'\btransformative',r'\bcrucial\b',r'\bvital\b',r'\brobust\b',r'\bleverag',r'\bfoster',r'\bembark',r'\btapestry',r'\bsimply\b',r'\bjust\b',r'\breally\b',r'\bvery\b','\u2014',r'\bnot (?:just|only|merely)\b',r'\bHere'+A+r's\b',r'\bLet'+A+r's\b',r'\bimagine\b',r'\bpowerful\b',r'\bharness',r'\bholistic',r'\bthrive',r'\bmeaningful\b',r'\bexplore',r'\bthoughtful',r'\bin an age of\b',r'\bamid\b',r'\brealm\b',r'\bwhen it comes to\b',r'\bat the end of the day\b']
for p in pats:
    for m in re.finditer(p,both,re.I):
        a=max(0,m.start()-50);print(f'[{p}] ...{both[a:m.end()+45]}...')
