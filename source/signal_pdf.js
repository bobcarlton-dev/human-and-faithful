// node signal_pdf.js 2026-12  (needs local server on 8767 serving human-and-faithful)
const {chromium}=require('playwright');(async()=>{const id=process.argv[2];const b=await chromium.launch();const p=await b.newPage();
await p.route(/unsplash|googleapis/,r=>r.abort());await p.goto('http://localhost:8767/ai-brief-'+id+'.html');
await p.evaluate(()=>document.querySelectorAll('a').forEach(a=>{a.href=a.href.replace('http://localhost:8767','https://humanandfaithful.ai')}));
await p.pdf({path:'/home/claude/human-and-faithful/files/Human-and-Faithful-AI-Brief-'+id+'.pdf',format:'Letter',printBackground:true,margin:{top:'0.45in',bottom:'0.45in',left:'0.5in',right:'0.5in'}});await b.close();})();
