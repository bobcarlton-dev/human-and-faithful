// node guides_pdf.js : guide-print/*.html -> human-and-faithful/files/(es-)guide-*.pdf
const {chromium}=require('playwright');const fs=require('fs');
const map=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056}});
for(const [src,dst] of map){await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
const over=await p.evaluate(()=>[...document.querySelectorAll('.page')].map(pg=>pg.scrollHeight-pg.clientHeight));console.log(src.split('/').pop(),over.join(','));
await p.pdf({path:dst,width:'8.5in',height:'11in',printBackground:true,preferCSSPageSize:true});}
await b.close();})();
