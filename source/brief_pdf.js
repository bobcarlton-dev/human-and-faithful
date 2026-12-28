// node brief_pdf.js 2026-12 : brief-print-YYYY-MM.html -> human-and-faithful/files/Human-and-Faithful-AI-Brief-YYYY-MM.pdf
const {chromium}=require('playwright');(async()=>{const id=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056}});
await p.goto('file:///home/claude/brief-print-'+id+'.html');await p.evaluate(()=>document.fonts.ready);
const over=await p.evaluate(()=>[...document.querySelectorAll('.page')].map(pg=>pg.scrollHeight-pg.clientHeight));console.log('overflow px per page:',over.join(','));
await p.screenshot({path:'/tmp/bp.png',fullPage:true});
await p.pdf({path:'/home/claude/human-and-faithful/files/Human-and-Faithful-AI-Brief-'+id+'.pdf',width:'8.5in',height:'11in',printBackground:true,preferCSSPageSize:true});await b.close();})();
