(()=>{
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
// sticky shrinking header
const hd=$('.hd');const onS=()=>hd.classList.toggle('sm',scrollY>24);onS();addEventListener('scroll',onS,{passive:true});
// underline sweep (desktop)
const dn=$('nav.dn');if(dn){const sw=$('.sw',dn),links=$$('a',dn);const to=a=>{sw.style.left=a.offsetLeft+16+'px';sw.style.width=a.offsetWidth-32+'px'};
 const home=()=>{const on=$('a.on',dn);on?to(on):sw.style.width='0'};home();
 links.forEach(a=>{a.addEventListener('mouseenter',()=>to(a));a.addEventListener('focus',()=>to(a))});dn.addEventListener('mouseleave',home);addEventListener('resize',home);document.fonts&&document.fonts.ready.then(home)}
// burger
const bg=$('.bg'),menu=$('.menu');if(bg){const set=o=>{bg.setAttribute('aria-expanded',o);menu.classList.toggle('open',o);document.body.style.overflow=o?'hidden':''};
 bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));$$('a',menu).forEach(a=>a.addEventListener('click',()=>set(false)));
 addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});matchMedia('(min-width:820px)').addEventListener('change',e=>e.matches&&set(false))}
// scroll reveal with stagger
const rv=$$('.rv');if(rm||!('IntersectionObserver' in window)){rv.forEach(e=>e.classList.add('in'))}else{
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
 rv.forEach(e=>{const sib=[...e.parentElement.children].filter(c=>c.classList.contains('rv'));e.style.setProperty('--i',Math.min(sib.indexOf(e),6));io.observe(e)})}
// spotlight border + lift and tilt (fine pointers only)
if(!rm&&matchMedia('(hover:hover) and (pointer:fine)').matches){$$('.card').forEach(c=>{
 c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%');c.style.transform=`perspective(900px) translateY(-4px) rotateX(${(.5-y)*5}deg) rotateY(${(x-.5)*6}deg)`});
 c.addEventListener('pointerleave',()=>{c.style.transform=''})})}
// filter reflow (FLIP)
$$('[data-filter]').forEach(box=>{const grid=$(box.dataset.filter);if(!grid)return;const cards=$$('.sc',grid);
 $$('.chip',box).forEach(ch=>ch.addEventListener('click',()=>{$$('.chip',box).forEach(x=>x.classList.toggle('on',x===ch));const k=ch.dataset.k;
  const first=new Map(cards.filter(c=>!c.hidden).map(c=>[c,c.getBoundingClientRect()]));
  cards.forEach(c=>{c.hidden=!(k==='all'||c.dataset.t===k)});
  if(rm)return;cards.filter(c=>!c.hidden).forEach(c=>{const f=first.get(c),l=c.getBoundingClientRect();if(f){const dx=f.left-l.left,dy=f.top-l.top;if(dx||dy){c.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:'none'}],{duration:450,easing:'cubic-bezier(.2,.8,.2,1)'})}}else{c.animate([{opacity:0,transform:'scale(.92)'},{opacity:1,transform:'none'}],{duration:400,easing:'cubic-bezier(.2,.8,.2,1)'})}});
  const em=$('.empty',grid.parentElement);if(em)em.hidden=cards.some(c=>!c.hidden)}))});
// accordion glide
$$('.step').forEach(s=>{const b=$('button',s),r=$('.reveal',s);b.addEventListener('click',()=>{const o=!s.classList.contains('open');s.classList.toggle('open',o);r.classList.toggle('open',o);b.setAttribute('aria-expanded',o)})});
// reveal with mask (try it first)
$$('[data-reveal]').forEach(b=>{b.addEventListener('click',()=>{const t=document.getElementById(b.dataset.reveal);const o=!t.classList.contains('open');t.classList.toggle('open',o);b.querySelector('.lab').textContent=o?b.dataset.hide:b.dataset.show;b.setAttribute('aria-expanded',o)})});
// pulse to confirm (copy)
$$('.cp').forEach(b=>b.addEventListener('click',async()=>{const t=b.parentElement.dataset.copy;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy')}catch(_){}a.remove()}
 b.classList.remove('done');void b.offsetWidth;b.classList.add('done');setTimeout(()=>b.classList.remove('done'),1600)}));
// stage the focus: resource preview
const lb=$('.lb');if(lb){const img=$('img',lb),go=$('a.btn',lb),nm=$('.nm',lb);const close=()=>{lb.classList.remove('open');document.body.style.overflow=''};
 $$('[data-prev]').forEach(el=>el.addEventListener('click',e=>{e.preventDefault();img.src=el.dataset.img;nm.textContent=el.dataset.name;go.href=el.dataset.href;lb.classList.add('open');document.body.style.overflow='hidden'}));
 lb.addEventListener('click',e=>{if(e.target===lb||e.target.classList.contains('x'))close()});addEventListener('keydown',e=>{if(e.key==='Escape')close()})}
})();
// video drawer
(function(){const d=document.getElementById('vd'),t=document.querySelector('.vtab');if(!d||!t)return;const v=d.querySelector('video');
const set=o=>{d.classList.toggle('open',o);d.setAttribute('aria-hidden',!o);t.setAttribute('aria-expanded',o);document.body.classList.toggle('vopen',o);if(!o&&v)v.pause()};
t.addEventListener('click',()=>set(true));d.querySelector('.vscrim').addEventListener('click',()=>set(false));d.querySelector('.vx').addEventListener('click',()=>set(false));
addEventListener('keydown',e=>{if(e.key==='Escape')set(false)})})();
