{
  const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const $=id=>document.getElementById(id);
  const live=!/(^|\.)claude(usercontent)?\.(ai|com)$|anthropic/.test(location.hostname)&&location.protocol.startsWith('http');

  // Photos: a file named images/<slot>.jpg fills its slot when it exists.
  const PHOTOS={hero:["Dominic Kurniawan Suryaputra","https://unsplash.com/photos/v4hNGie4UIU","Unsplash"],look:["PNW Production","https://www.pexels.com/photo/trendy-black-woman-near-illuminated-window-7062155/"],ask:["Kampus Production","https://www.pexels.com/photo/7919588/"],pray:["Masjid Pogung Dalangan","https://unsplash.com/photos/LC5aQGEfz_I","Unsplash"],"guide-act":["Sweet Life","https://unsplash.com/photos/kwXB9BBdFdI","Unsplash"],choose:["Javier Allegue Barros","https://unsplash.com/photos/C7B-ExXpOIE","Unsplash"],hold:["Sugata Banerjee","https://www.pexels.com/photo/grandmother-and-child-celebrating-festival-of-lights-41306350/"],"guide-agents":["RDNE Stock project","https://www.pexels.com/photo/man-using-smartphone-6415575/"],"guide-bede":["hello aesthe","https://www.pexels.com/photo/old-books-on-a-shelf-28238205/"],"pray-wide":["cottonbro studio","https://www.pexels.com/photo/sunrays-through-a-window-7520343/"]};
  document.querySelectorAll('.ph[data-img]').forEach(f=>{const im=new Image();im.alt=f.dataset.alt||'';im.onload=()=>{f.querySelector('.slot')?.remove();f.prepend(im);const p=PHOTOS[f.dataset.img];if(p){const c=document.createElement('figcaption');c.innerHTML=`${esc(T.photoBy)} <a href="${esc(p[1])}" target="_blank" rel="noopener">${esc(p[0])} / ${esc(p[2]||'Pexels')}</a>`;f.append(c)}};im.src=`images/${f.dataset.img}.jpg?v=20261229`});

  const copy=async(text,out,ok)=>{try{await navigator.clipboard.writeText(text);out.textContent=ok||T.copied}catch(e){out.textContent=T.copyBlocked}};

  // Paths
  const PICON={"school": "<path d=\"M3 9l9-5 9 5-9 5-9-5z\"/><path d=\"M7 11.5V16c0 1.4 2.2 3 5 3s5-1.6 5-3v-4.5\"/>", "new": "<path d=\"M9 18h6M10 21h4\"/><path d=\"M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.4 1.1 2.2h5c0-.8.4-1.6 1.1-2.2A6 6 0 0 0 12 3z\"/>", "worried": "<path d=\"M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z\"/>", "parents": "<circle cx=\"9\" cy=\"7\" r=\"3\"/><path d=\"M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6\"/><circle cx=\"17.5\" cy=\"9.5\" r=\"2.2\"/><path d=\"M16 14.3c2.6.4 4.5 2.8 4.5 5.7\"/>", "future": "<rect x=\"3\" y=\"7\" width=\"18\" height=\"13\" rx=\"2\"/><path d=\"M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18\"/>", "curious": "<path d=\"M3 20h18M6.5 16.5a5.5 5.5 0 0 1 11 0M12 4v4M5.3 8.3l1.6 1.6M18.7 8.3l-1.6 1.6\"/>", "optout": "<path d=\"M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z\"/>", "faith": "<path d=\"M3 5h6a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H3zM21 5h-6a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h7z\"/>", "teen": "<path d=\"M4 5h16v11H9l-5 4z\"/><path d=\"M8 10h8M8 13h5\"/>", "midlife": "<path d=\"M3 18h18\"/><path d=\"M7 18a5 5 0 0 1 10 0\"/><path d=\"M12 5v3M5 9l2 2M19 9l-2 2\"/>", "work": "<rect x=\"4\" y=\"4\" width=\"16\" height=\"16\" rx=\"2\"/><path d=\"M8 15v-3M12 15V9M16 15v-5\"/>", "leaders": "<circle cx=\"12\" cy=\"7\" r=\"2.6\"/><circle cx=\"5.5\" cy=\"10\" r=\"2\"/><circle cx=\"18.5\" cy=\"10\" r=\"2\"/><path d=\"M7.5 20a4.5 4.5 0 0 1 9 0M2 19a3.5 3.5 0 0 1 4.5-3.4M22 19a3.5 3.5 0 0 0-4.5-3.4\"/>"};
  const pt=$('ptabs'),pp=$('ppanel');
  if(pt){
    pt.innerHTML=PATHS.map((p,i)=>`<button type="button" role="tab" class="pcard" id="pt-${p.id}" aria-selected="false" aria-controls="ppanel" data-i="${i}"><svg viewBox="0 0 24 24" aria-hidden="true">${PICON[p.id]||''}</svg><b>${esc(p.card||p.label)}</b>${p.sub?`<span>${esc(p.sub)}</span>`:''}</button>`).join('');
    const show=(i,scroll)=>{const p=PATHS[i];pp.hidden=false;pt.querySelectorAll('button').forEach((b,j)=>b.setAttribute('aria-selected',j===i));
      pp.innerHTML=`<p class="pintro">${esc(p.intro)}${p.src?` <a href="${esc(p.src[1])}" target="_blank" rel="noopener">${esc(p.src[0])}</a>`:''}</p>${p.next?`<p class="pnext"><a class="btn coral" href="${esc(p.next[1])}">${esc(p.next[0])} →</a></p>`:''}<ol>${p.steps.map(([t,d,h])=>`<li><a href="${esc(h)}"${h.startsWith('http')?' target="_blank" rel="noopener"':''}><b>${esc(t)}</b><span>${esc(d)}</span></a></li>`).join('')}</ol>`};
    pt.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;show(+b.dataset.i);if(innerWidth<760)pp.scrollIntoView({behavior:'smooth',block:'start'})});
    pt.addEventListener('keydown',e=>{if(!/Arrow(Left|Right)/.test(e.key))return;const bs=[...pt.querySelectorAll('button')],i=bs.indexOf(document.activeElement);if(i<0)return;const n=(i+(e.key==='ArrowRight'?1:-1)+bs.length)%bs.length;bs[n].focus();show(n)});
    pp.hidden=true;
  }

  // Should I use AI for this? One question at a time.
  const hq=$('hq'),hbar=$('hbar');
  if(hq){
    const ans=[];
    const render=()=>{
      const i=ans.length;hbar.style.width=(i/HELP.q.length*100)+'%';
      if(i<HELP.q.length){
        hq.innerHTML=`<div class="count">${esc(T.qOf(i+1,HELP.q.length))}</div><p class="qtext">${esc(HELP.q[i])}</p><div class="yn"><button class="btn" type="button" data-a="yes">${esc(T.yes)}</button><button class="btn ghost" type="button" data-a="no">${esc(T.no)}</button></div>${i?`<button class="back" type="button" data-a="back">← ${esc(T.back)}</button>`:''}`;
        return;
      }
      const notes=[];let v='go';
      if(ans[0]==='yes'){v='stop';notes.push(HELP.private)}
      if(ans[1]==='yes'){if(v!=='stop')v='self';notes.push(HELP.presence)}
      if(ans[2]==='yes'){if(v==='go')v='care';notes.push(HELP.skill)}
      if(ans[3]==='no'){if(v==='go')v='care';notes.push(HELP.check)}
      if(!notes.length)notes.push(HELP.ok);
      const task=$('htask').value.trim();
      hq.innerHTML=`<div class="verdict ${v}"><b>${esc(HELP.verdict[v])}</b>${task?`<p class="htask">${esc(T.forTask)} “${esc(task)}”</p>`:''}<ul>${notes.map(n=>`<li>${esc(n)}</li>`).join('')}</ul></div><div class="acts"><button class="btn ghost" type="button" data-a="again">${esc(T.again)}</button></div>`;
    };
    hq.addEventListener('click',e=>{const b=e.target.closest('button[data-a]');if(!b)return;const a=b.dataset.a;
      if(a==='back')ans.pop();else if(a==='again'){ans.length=0;$('htask').value=''}else ans.push(a);
      render();const f=hq.querySelector('button');if(f&&a!=='again')f.focus({preventScroll:true});});
    render();
  }

  // Prayers
  const ptr=document.querySelector('.ptab-row');
  if(ptr){const tabs=[...ptr.querySelectorAll('[role=tab]')];
    const sel=t=>tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;$(x.getAttribute('aria-controls')).hidden=!on});
    ptr.addEventListener('click',e=>{const t=e.target.closest('[role=tab]');if(t)sel(t)});
    ptr.addEventListener('keydown',e=>{if(!/Arrow(Left|Right)/.test(e.key))return;const i=tabs.indexOf(document.activeElement);if(i<0)return;const n=tabs[(i+(e.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length];n.focus();sel(n)});
    // Lead with a different tradition's prayer each week.
    const wkp=Math.floor((Date.now()-Date.UTC(2026,0,5))/(7*864e5));sel(tabs[((wkp%tabs.length)+tabs.length)%tabs.length]);}

  // Menu
  const mb=$('menuBtn'),mn=$('menu');
  if(mb){mb.addEventListener('click',()=>{const o=mn.classList.toggle('open');mb.setAttribute('aria-expanded',o)});
    mn.addEventListener('click',e=>{if(e.target.closest('a')){mn.classList.remove('open');mb.setAttribute('aria-expanded','false')}});}

  // Checklist
  const ck=$('ckgrid');
  if(ck&&typeof CHECK!=='undefined'){
    const KEY2='hf-check',total=CHECK.reduce((n,g)=>n+g.items.length,0);
    let saved={};try{saved=JSON.parse(localStorage.getItem(KEY2)||'{}')}catch(e){}
    ck.innerHTML=CHECK.map((g,i)=>`<fieldset class="ckgroup"><legend>${esc(g.h)}</legend>${g.items.map(([t,d],j)=>`<label class="ckitem" for="ck-${i}-${j}"><input type="checkbox" id="ck-${i}-${j}" ${saved[`${i}-${j}`]?'checked':''}><span><b>${esc(t)}</b>${esc(d)}</span></label>`).join('')}${g.pr?`<p class="ckpr">${document.documentElement.lang==='es'?'Una práctica que ayuda:':'A practice that helps:'} ${g.pr.map(([t,h])=>`<a href="${esc(h)}">${esc(t)} →</a>`).join(' · ')}</p>`:''}</fieldset>`).join('');
    const cl=$('cklead');if(cl&&typeof CHECK_LEAD!=='undefined'){cl.innerHTML=`<details class="cklead"><summary>${esc(CHECK_LEAD.h)}</summary><p>${esc(CHECK_LEAD.note)}</p><div class="ckleadgrid">${CHECK_LEAD.items.map(([t,d],j)=>`<label class="ckitem" for="ckL-${j}"><input type="checkbox" id="ckL-${j}" ${saved['L-'+j]?'checked':''}><span><b>${esc(t)}</b>${esc(d)}</span></label>`).join('')}</div></details>`;
      cl.addEventListener('change',()=>{const o={};document.querySelectorAll('#ckgrid input:checked').forEach(c=>o[c.id.slice(3)]=1);cl.querySelectorAll('input:checked').forEach(c=>o['L-'+c.id.slice(4)]=1);try{localStorage.setItem(KEY2,JSON.stringify(o))}catch(e){}})}
    const prog=()=>{const n=ck.querySelectorAll('input:checked').length;$('ckprog').textContent=T.checkProgress(n,total);const m=$('ckmeter');if(m)m.style.width=(n/total*100)+'%'};
    ck.addEventListener('change',()=>{const o={};ck.querySelectorAll('input:checked').forEach(c=>o[c.id.slice(3)]=1);if(cl)cl.querySelectorAll('input:checked').forEach(c=>o['L-'+c.id.slice(4)]=1);try{localStorage.setItem(KEY2,JSON.stringify(o))}catch(e){}prog()});
    $('ckcopy').addEventListener('click',()=>copy(T.checkTitle+'\n\n'+CHECK.map((g,i)=>g.h+'\n'+g.items.map(([t,d],j)=>`${$(`ck-${i}-${j}`).checked?'[x]':'[ ]'} ${t}: ${d}`).join('\n')).join('\n\n')+(typeof CHECK_LEAD!=='undefined'?'\n\n'+CHECK_LEAD.h+'\n'+CHECK_LEAD.items.map(([t,d],j)=>`${$('ckL-'+j)&&$('ckL-'+j).checked?'[x]':'[ ]'} ${t}: ${d}`).join('\n'):''),$('ckmsg'),T.checkCopied));
    $('ckclear').addEventListener('click',()=>{ck.querySelectorAll('input').forEach(c=>c.checked=false);if(cl)cl.querySelectorAll('input').forEach(c=>c.checked=false);try{localStorage.removeItem(KEY2)}catch(e){}prog();$('ckmsg').textContent=''});
    prog();
  }

  // Copy buttons for prompts
  document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>copy($(b.dataset.copy).textContent.trim(),b.nextElementSibling,T.promptCopied)));

  // Glossary
  if($('glist')){
  const gl=$('glist'),gq=$('gq'),gc=$('gcount'),az=$('az');
  gl.innerHTML=G.map(([t,d])=>`<details><summary>${esc(t)}</summary><p>${esc(d)}</p></details>`).join('');
  const first=t=>t.normalize('NFD')[0].toUpperCase();
  const letters=[...new Set(G.map(g=>first(g[0])))];
  az.innerHTML=[T.all,...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'].map((l,i)=>`<button type="button" data-l="${i?l:'*'}" aria-pressed="${!i}" ${i&&!letters.includes(l)?'disabled':''}>${l}</button>`).join('');
  let letter='*';
  const gfilter=()=>{const q=gq.value.trim().toLowerCase();let n=0;[...gl.children].forEach((el,i)=>{const hit=(!q||(G[i][0]+' '+G[i][1]).toLowerCase().includes(q))&&(letter==='*'||first(G[i][0])===letter);el.hidden=!hit;n+=hit;if(q&&hit)el.open=true});gc.textContent=T.termCount(n,G.length)};
  gq.addEventListener('input',gfilter);
  az.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;letter=b.dataset.l;az.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));gfilter()});
  const gall=$('gall');let allOpen=false;
  gall.addEventListener('click',()=>{allOpen=!allOpen;gl.querySelectorAll('details').forEach(d=>d.open=allOpen);gall.textContent=allOpen?T.closeAll:T.openAll});
  const hq=location.hash.match(/^#q=(.+)$/);if(hq){const term=decodeURIComponent(hq[1]);gq.value=term;gfilter();const i=G.findIndex(g=>g[0]===term);if(i>=0){const d=gl.children[i];d.open=true;setTimeout(()=>d.scrollIntoView({block:'center'}),80)}}
  gfilter();

  }
  // Library
  if($('rgroups')){
  const host=u=>{try{return new URL(u).hostname.replace(/^www\./,'')}catch(e){return''}};
  const vid=([t,who,d,id,url,lab])=>{
    const watch=id?`https://www.youtube.com/watch?v=${id}`:url;
    const frame=id&&live?`<iframe src="https://www.youtube-nocookie.com/embed/${id}" title="${esc(t)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>`
      :`<a class="play" href="${esc(watch)}" target="_blank" rel="noopener"><i></i>${id?T.playVideo:(lab||T.filmSite)}<span>${esc(who)}</span></a>`;
    return `<div data-s="${esc((t+' '+who+' '+d).toLowerCase())}"><div class="vframe">${frame}</div><h4><a href="${esc(watch)}" target="_blank" rel="noopener">${esc(t)}</a></h4><p>${esc(d)}</p></div>`;
  };
  const item=([t,u,d])=>{const ext=/^https?:/.test(u);return `<a href="${esc(u)}"${ext?' target="_blank" rel="noopener"':' class="internal"'} data-s="${esc((t+' '+d).toLowerCase())}"><b>${esc(t)}</b><span>${esc(d)}</span><em>${ext?esc(host(u)):esc(T.openListing||'Open the full listing')+' →'}</em></a>`};
  const cats=Object.keys(R);let cat='*';
  const chips=$('chips'),rg=$('rgroups'),rq=$('rq'),rempty=$('rempty');
  chips.innerHTML=[['*',T.all],...cats.map(c=>[c,c])].map(([k,l],i)=>`<button type="button" data-c="${esc(k)}" aria-pressed="${!i}">${esc(l)}<sup>${k==='*'?cats.reduce((n,c)=>n+R[c].length,0):R[k].length}</sup></button>`).join('');
  rg.innerHTML=cats.map((c,ci)=>`<div class="rgroup" data-c="${esc(c)}"><h3>${esc(c)}</h3><div class="${c===VIDEOS?'vids':'rlist'}">${R[c].map((r,ii)=>(c===VIDEOS?vid:item)(r).replace(/^<(\w+)/,`<$1 data-k="${ci}-${ii}"`)).join('')}</div></div>`).join('');
  let pick=null;const pk=$('picks');
  const rfilter=()=>{const q=rq.value.trim().toLowerCase();let total=0;rg.querySelectorAll('.rgroup').forEach(g=>{let n=0;[...g.lastElementChild.children].forEach(el=>{const hit=(!q||el.dataset.s.includes(q))&&(!pick||pick.has(el.dataset.k));el.hidden=!hit;n+=hit});const show=(cat==='*'||cat===g.dataset.c)&&n>0;g.hidden=!show;if(show)total+=n});rempty.hidden=total>0};
  const setPick=id=>{const P=typeof PICKS!=='undefined'&&PICKS.find(x=>x.id===id);pick=P?new Set(P.k):null;if(pk)pk.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',!!P&&x.dataset.p===id));if(P){cat='*';chips.querySelectorAll('button').forEach((x,i)=>x.setAttribute('aria-pressed',!i))}rfilter()};
  if(pk&&typeof PICKS!=='undefined'){pk.innerHTML=`<p>${esc(PICKS_H.label)}</p><div>${PICKS.map(x=>`<button type="button" data-p="${x.id}" aria-pressed="false">${esc(x.label)}</button>`).join('')}</div>`;
    pk.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;setPick(b.getAttribute('aria-pressed')==='true'?null:b.dataset.p)});
    const hm=location.hash.match(/^#pick-(\w+)/);if(hm){setPick(hm[1]);setTimeout(()=>pk.scrollIntoView({block:'start'}),60)}}
  chips.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(pick){pick=null;pk&&pk.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',false))}cat=b.dataset.c;chips.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));rfilter()});
  rq.addEventListener('input',rfilter);
  addEventListener('claude:export',e=>e.detail.setRows('#rgroups',cats.flatMap(c=>R[c].map(r=>({Category:c,Title:r[0],Link:c===VIDEOS?(r[3]?`https://www.youtube.com/watch?v=${r[3]}`:r[4]):r[1],About:r[2]})))));

  }
  // Silence timer
  if($('sil')){
  const silBtn=$('sil'),silOut=$('silOut');let timer=null;
  silBtn.addEventListener('click',()=>{
    if(timer){clearInterval(timer);timer=null;silBtn.textContent=T.startMinute;silOut.textContent='';return}
    let s=60;silOut.textContent=s;silBtn.textContent=T.stop;
    timer=setInterval(()=>{s--;silOut.textContent=s>0?s:T.amen;if(s<=0){clearInterval(timer);timer=null;silBtn.textContent=T.startMinute}},1000);
  });

  }
  // Weekly practice
  if($('pledge')){
  const ids=['use','frees','keep'],KEY='hf-pledge';
  const get=()=>Object.fromEntries(ids.map(i=>[i,$(i).value]));
  try{const saved=JSON.parse(localStorage.getItem(KEY)||'{}');ids.forEach(i=>{if(saved[i])$(i).value=saved[i]})}catch(e){}
  ids.forEach(i=>$(i).addEventListener('input',()=>{try{localStorage.setItem(KEY,JSON.stringify(get()))}catch(e){}}));
  const msg=$('msg');
  $('pledge').addEventListener('submit',e=>{e.preventDefault();copy(T.pledge(get()),msg)});
  $('clear').addEventListener('click',()=>{ids.forEach(i=>$(i).value='');try{localStorage.removeItem(KEY)}catch(e){}msg.textContent=''});

  }
  // Faith traditions
  const tg=$('tgroups');
  if(tg&&typeof TRAD!=='undefined'){
    const U=TRAD.ui,tc=$('tchips');let tsel='*';
    const card=([t,who,d,type,u,s,desc])=>`<a class="tcard${s?' star':''}" href="${esc(u)}" target="_blank" rel="noopener"><span class="ttype">${esc(type)}</span>${s?`<span class="tstar" title="${esc(U.starTip)}" aria-label="${esc(U.starTip)}">★</span>`:''}<b>${esc(t)}</b><span class="twho">${esc(who)}${d?' · '+esc(d):''}</span><span class="tdesc">${esc(desc)}</span><em>${esc(U.open)} →</em></a>`;
    tg.innerHTML=TRAD.groups.map(g=>`<div class="tgroup" data-g="${g.id}"><h4>${esc(g.name)} <small>${g.items.length}</small></h4><div class="tcards">${g.items.map(card).join('')}</div></div>`).join('');
    const total=TRAD.groups.reduce((n,g)=>n+g.items.length,0),stars=TRAD.groups.reduce((n,g)=>n+g.items.filter(i=>i[5]).length,0);
    const P=new Set(TRAD.p||[]),pc=TRAD.groups.reduce((n,g)=>n+g.items.filter(i=>P.has(i[4])).length,0);
    tc.innerHTML=[['*',U.all,total],['star','★ '+U.start,stars],...(pc?[['person',U.person,pc]]:[]),...TRAD.groups.map(g=>[g.id,g.name,g.items.length])].map(([k,l,n],i)=>`<button type="button" data-k="${k}" aria-pressed="${i===0}">${esc(l)} <sup>${n}</sup></button>`).join('');
    const apply=()=>tg.querySelectorAll('.tgroup').forEach(g=>{let n=0;g.querySelectorAll('.tcard').forEach(c=>{const hit=tsel==='*'||tsel===g.dataset.g||(tsel==='star'&&c.classList.contains('star'))||(tsel==='person'&&P.has(c.getAttribute('href')));c.hidden=!hit;n+=hit});g.hidden=!n});
    tc.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;tsel=b.dataset.k;tc.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));apply()});
  }

  // Suggest a resource and email updates: on humanandfaithful.ai both post to Bob's Google Apps Script, which logs them in his Google Sheet and sends the emails. If that fails, the visitor's email app opens instead.
  const send=(form,url,out,type)=>form.addEventListener('submit',async e=>{
    e.preventDefault();
    const data=Object.fromEntries(new FormData(form));
    if(data.website)return;
    out.className='fmsg';
    if(!live){out.textContent=T.notLive;return}
    const btn=form.querySelector('button[type=submit]');btn.disabled=true;out.textContent=T.sending;
    try{const sub=url===SUB;const r=await fetch(url,{method:'POST',headers:{'Content-Type':sub?'text/plain;charset=utf-8':'application/json'},body:JSON.stringify({...data,type:type||'signup',lang:document.documentElement.lang})});
      if(sub){const j=await r.json().catch(()=>({}));if(!j.ok)throw new Error('signup')}
      if(!r.ok)throw new Error(r.status);form.reset();out.className='fmsg ok';out.textContent=type?T.suggested:T.subscribed}
    catch(err){
      // No server yet: hand the message to the visitor's own email app instead.
      const sub=!type;
      const lines=sub?[T.mailSubBody,'',data.name||'',data.email||'']:[T.mailSugBody,'',(T.mailWhat||'What')+': '+(data.title||''),(T.mailLink||'Link')+': '+(data.link||''),(T.mailWhy||'Why')+': '+(data.why||''),'',data.email||''];
      location.href='mailto:bob@humanandfaithful.ai?subject='+encodeURIComponent(sub?T.mailSubSubject:T.mailSugSubject)+'&body='+encodeURIComponent(lines.join('\n').trim());
      out.className='fmsg ok';out.textContent=T.mailOpened}
    finally{btn.disabled=false}
  });

  // Cloudflare Web Analytics: cookie-free visit counts, only on the live site.
  if(/(^|\.)humanandfaithful\.ai$/.test(location.hostname)){const b=document.createElement('script');b.defer=true;b.src='https://static.cloudflareinsights.com/beacon.min.js';b.setAttribute('data-cf-beacon','{"token":"1879247ac71c46c9a501fa0b0530c69a"}');document.head.appendChild(b)}
  const API=/(^|\.)humanandfaithful\.ai$/.test(location.hostname)?'https://api.humanandfaithful.ai':'';
  const SUB='https://script.google.com/macros/s/AKfycbzg1h5baGgkeUw7Oxv7feyzhWgiZUZhSfn1UiT1S8htXayP9LJFHKCO3GXcC1HYf5FZag/exec';
  if($('suggest'))send($('suggest'),SUB,$('smsg'),'suggest');
  if($('subscribe'))send($('subscribe'),SUB,$('submsg'));
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-print]');if(!b)return;const g=document.getElementById(b.dataset.print);if(!g)return;
  let box=document.getElementById('printbox');if(!box){box=document.createElement('div');box.id='printbox';document.body.appendChild(box)}
  box.innerHTML='';const c=g.cloneNode(true);c.removeAttribute('id');box.appendChild(c);document.body.classList.add('printing');
  const done=()=>{document.body.classList.remove('printing');box.innerHTML='';removeEventListener('afterprint',done)};addEventListener('afterprint',done);window.print();});

/* About audio: show only if the file exists; block the right-click save menu */
(function(){var w=document.getElementById('aaudio');if(!w)return;var a=w.querySelector('audio');
fetch(a.getAttribute('src'),{method:'HEAD'}).then(function(r){if(r.ok)w.hidden=false}).catch(function(){});
a.addEventListener('contextmenu',function(e){e.preventDefault()});})();


/* Glossary words in context: first use per section gets a tap-to-define link */
(function(){
  if(typeof G==='undefined'||!G.length)return;
  const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  const es=document.documentElement.lang==='es';
  const W=es?[['Chatbot','chatbots?'],['Deepfake','deepfakes?'],['Servilismo','servilismo'],['Centro de datos','centros? de datos'],['Clonación de voz','clonación de voz|clonan voces'],['Algoritmo','algoritmos?'],['Alucinación','alucinaci(?:ón|ones)'],['IA generativa','IA generativa'],['Modelo de lenguaje','modelos? de lenguaje'],['Datos de entrenamiento','datos de entrenamiento'],['Grief bot (bot de duelo)','bots? de duelo'],['Patrones oscuros','patrones oscuros'],['Corredor de datos','corredores? de datos'],['Desinformación','desinformación'],['Vigilancia','vigilancia'],['Decisión automatizada','decisi(?:ón|ones) automatizadas?'],['Relación parasocial','parasociales?'],['Empatía simulada','empatía simulada'],['Economía de la atención','economía de la atención'],['Ayuno digital','ayuno digital'],['Aprendizaje automático','aprendizaje automático'],['Dependencia emocional','dependencia emocional'],['Compañero','compañeros? de IA'],['Interpretabilidad','interpretabilidad'],['Modelo del mundo (world model)','modelos? del mundo'],['Problema del ritmo (pacing problem)','problema del ritmo']]
          :[['Chatbot','chatbots?'],['Deepfake','deepfakes?'],['Sycophancy','sycophan(?:cy|tic)'],['Data center','data centers?'],['Voice cloning','voice[- ]cloning|cloned voices?'],['Algorithm','algorithms?'],['Hallucination','hallucinations?'],['Generative AI','generative AI'],['Language model','language models?'],['Training data','training data'],['Grief bot','grief ?bots?'],['Dark patterns','dark patterns?'],['Data broker','data brokers?'],['Misinformation','misinformation'],['Surveillance','surveillance'],['Automated decision','automated decisions?'],['Parasocial relationship','parasocial'],['Simulated empathy','simulated empathy'],['Attention economy','attention economy'],['Digital sabbath','digital sabbath'],['Machine learning','machine learning'],['AI slop','AI slop'],['Emotional dependence','emotional dependence'],['Companion','AI companions?'],['Interpretability','interpretability'],['World model','world models?'],['Pacing problem','pacing problem']];
  const D=new Map(G.map(g=>[g[0],g[1]]));
  const terms=W.filter(w=>D.has(w[0])).map(([t,r])=>({t,re:new RegExp('(^|[^\\p{L}])('+r+')(?![\\p{L}])','iu')}));
  if(!terms.length)return;
  const page=es?'es-glossary.html':'glossary.html';
  const scopes=document.querySelectorAll('.life, .nc, .dil, details');
  scopes.forEach(sc=>{if(sc.closest('#glist')||(sc.tagName==='DETAILS'&&sc.closest('.life')))return;
    const used=new Set();
    const walker=document.createTreeWalker(sc,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('a,button,h1,h2,h3,h4,summary,.gterm,.ldl,.lq b')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
    const nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
    nodes.forEach(node=>{
      for(const w of terms){if(used.has(w.t))continue;const m=node.nodeValue.match(w.re);if(!m)continue;
        used.add(w.t);const start=m.index+m[1].length,end=start+m[2].length;
        const after=node.splitText(start);after.splitText(end-start);
        const b=document.createElement('button');b.type='button';b.className='gterm';b.dataset.t=w.t;b.setAttribute('aria-expanded','false');b.textContent=after.nodeValue;
        after.replaceWith(b);node=b.nextSibling;if(!node||node.nodeType!==3)break;}
    });
  });
  let pop=null,cur=null;
  const close=()=>{if(pop){pop.remove();pop=null}if(cur){cur.setAttribute('aria-expanded','false');cur=null}};
  document.addEventListener('click',e=>{const b=e.target.closest('.gterm');if(!b){if(!e.target.closest('.gpop'))close();return}
    e.preventDefault();if(cur===b){close();return}close();cur=b;b.setAttribute('aria-expanded','true');
    pop=document.createElement('div');pop.className='gpop';pop.setAttribute('role','dialog');
    pop.innerHTML=`<b>${esc(b.dataset.t)}</b><p>${esc(D.get(b.dataset.t))}</p><a href="${page}#q=${encodeURIComponent(b.dataset.t)}">${es?'Ver el glosario':'See the glossary'} →</a>`;
    document.body.appendChild(pop);const r=b.getBoundingClientRect(),w=Math.min(340,innerWidth-24);pop.style.width=w+'px';
    pop.style.left=Math.max(12,Math.min(r.left+scrollX,scrollX+innerWidth-w-12))+'px';pop.style.top=(r.bottom+scrollY+8)+'px';});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
  addEventListener('resize',close);
})();

/* Practice of the week: one practice per week, in order */
(function(){const box=document.querySelector('#weekly .wkbox');if(!box)return;const ws=box.querySelectorAll('.wk');if(!ws.length)return;
const wk=Math.floor((Date.now()-Date.UTC(2026,0,5))/(7*864e5));const i=((wk%ws.length)+ws.length)%ws.length;
ws.forEach((w,j)=>w.hidden=j!==i);const a=box.querySelector('.wk-all');if(a)a.href=a.getAttribute('href').split('#')[0]+'#p-'+['attention','presence','rest','silence','making','memory','service','wonder','gratitude','welcome','review','study','gathering','notice','imagine'][i];})();

/* Links to other sites open in a new tab; links within Human and Faithful stay in the same tab */
(function(){function nt(a){var h=a.getAttribute('href');if(!h||h.charAt(0)==='#'||/^(mailto|tel|javascript):/i.test(h))return;var u;try{u=new URL(h,location.href)}catch(e){return}
var own=u.origin===location.origin||/(^|\.)humanandfaithful\.ai$/i.test(u.hostname);
if(own){if(a.target==='_blank')a.removeAttribute('target');return}
a.target='_blank';var r=(a.getAttribute('rel')||'').split(/\s+/);if(r.indexOf('noopener')<0)r.push('noopener');a.setAttribute('rel',r.join(' ').trim())}
document.querySelectorAll('a[href]').forEach(nt);document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a)nt(a)},true)})();
