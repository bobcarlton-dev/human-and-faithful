(function(){
var s=document.getElementById('sa-slide');
if(s){var vs=[].slice.call(document.querySelectorAll('.sa-v'));function draw(){var x=+s.value;vs.forEach(function(v){var d=Math.abs(+v.dataset.p-x);v.classList.toggle('close',d<=15);v.classList.toggle('far',d>35)})}s.addEventListener('input',draw);draw()}
var o=document.getElementById('sa-opts');
if(o){o.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;[].forEach.call(o.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b)});[].forEach.call(document.querySelectorAll('.sa-resp'),function(r){r.hidden=r.dataset.k!==b.dataset.k})})}
[].forEach.call(document.querySelectorAll('.sa-more'),function(b){b.addEventListener('click',function(){var r=b.previousElementSibling,open=r.hidden;r.hidden=!open;b.setAttribute('aria-expanded',open);b.textContent=open?b.dataset.fewer:b.dataset.more})});
var f=document.getElementById('sa-filters');
if(f){f.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;[].forEach.call(f.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b)});var t=b.dataset.t;[].forEach.call(document.querySelectorAll('.sa-story'),function(c){c.hidden=!!t&&c.dataset.topic!==t})})}
})();
