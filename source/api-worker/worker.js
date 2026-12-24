// Human and Faithful: serves the site and stores resource suggestions and email signups in D1.
const json=(body,status=200)=>new Response(JSON.stringify(body),{status,headers:{'Content-Type':'application/json'}});
const clean=(v,max)=>typeof v==='string'?v.trim().slice(0,max):'';
const okEmail=e=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);

export default {
  async fetch(request, env) {
    const url=new URL(request.url);
    if(url.pathname.startsWith('/api/')){
      if(request.method!=='POST')return json({error:'Method not allowed'},405);
      if(!(request.headers.get('Content-Type')||'').includes('application/json'))return json({error:'Bad request'},400);
      let d;try{d=await request.json()}catch(e){return json({error:'Bad request'},400)}
      if(d.website)return json({ok:true});            // spam trap
      const lang=d.lang==='es'?'es':'en',now=new Date().toISOString();
      if(url.pathname==='/api/subscribe'){
        const email=clean(d.email,254).toLowerCase();
        if(!okEmail(email))return json({error:'Invalid email'},400);
        await env.DB.prepare('INSERT INTO subscribers (email,name,lang,created_at) VALUES (?,?,?,?) ON CONFLICT(email) DO NOTHING')
          .bind(email,clean(d.name,80),lang,now).run();
        return json({ok:true});
      }
      if(url.pathname==='/api/suggest'){
        const title=clean(d.title,200);
        if(!title)return json({error:'Title required'},400);
        const email=clean(d.email,254);
        await env.DB.prepare('INSERT INTO suggestions (title,link,why,email,lang,created_at) VALUES (?,?,?,?,?,?)')
          .bind(title,clean(d.link,500),clean(d.why,2000),okEmail(email)?email:'',lang,now).run();
        return json({ok:true});
      }
      return json({error:'Not found'},404);
    }
    return env.ASSETS.fetch(request);
  }
};
