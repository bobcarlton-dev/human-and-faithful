"""Make the share image for each Sacred Algorithm issue (EN and ES).
Run after adding an issue to sacred.py, then run sacred.py again so the pages point to it."""
import json, os, subprocess, html, sacred
D = '/home/claude/human-and-faithful/'
jobs = []
for iss in sacred.ISSUES:
    for lang in ('en', 'es'):
        u = sacred.UI[lang]
        no = u['no']
        out = D + f'images/{u["pre"]}sa-{iss["slug"]}-og.jpg'
        page = f'''<html><body style="margin:0"><div style="width:1200px;height:630px;position:relative;font-family:Georgia,serif;overflow:hidden">
<img src="file://{D}{iss['img']}" style="width:1200px;height:630px;object-fit:cover;position:absolute">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,20,30,.82) 0%,rgba(20,20,30,.55) 55%,rgba(20,20,30,.1) 100%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:64px;background:#f2a48c;display:flex;align-items:center;padding:0 56px;font:700 26px/1 Helvetica,Arial,sans-serif;color:#2a1a14">{html.escape(u['name'])}<span style="font-weight:400;margin-left:18px">{no} {iss['n']}</span></div>
<div style="position:absolute;left:56px;top:140px;width:740px;color:#fff;font-size:{58 if lang=='en' else 52}px;line-height:1.12">{html.escape(iss[lang]['title'])}</div>
<div style="position:absolute;left:56px;bottom:44px;color:#f2d6cc;font:400 26px Helvetica,Arial,sans-serif">humanandfaithful.ai</div></div></body></html>'''
        hp = f'/tmp/og-{iss["slug"]}-{lang}.html'; open(hp, 'w').write(page); jobs.append([hp, out])
js = '''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [h,o] of %s){await p.goto('file://'+h);await p.waitForTimeout(200);await p.screenshot({path:o,type:'jpeg',quality:86});}await b.close()})();''' % json.dumps(jobs)
open('/tmp/sa_og.js', 'w').write(js)
env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g']).decode().strip())
subprocess.run(['node', '/tmp/sa_og.js'], check=True, env=env)
for _, o in jobs: print('made', os.path.basename(o), os.path.getsize(o))
