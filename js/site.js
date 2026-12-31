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
// slide direction: Previous and menu items to the left of the current page go back, the rest go forward
(()=>{const cur=(()=>{const a=document.querySelector('nav.dn a.on');return a?+a.dataset.o:0})();
document.addEventListener('click',e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;const a=e.target.closest('a[rel=prev],a[data-o]');if(!a)return;
 const back=a.rel==='prev'||(a.dataset.o!==undefined&&+a.dataset.o<cur);try{sessionStorage.setItem('mmdir',(back?'back':'fwd')+'|'+Date.now())}catch(_){}})})();
// search + filters on Solved
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const grid=$('#sg'),box=$('#q');if(!grid||!box)return;
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches,EASE='cubic-bezier(.3,.7,.3,1)';
const cards=$$('.sc',grid),orig=new Map(cards.map((c,i)=>[c,i])),TOTAL=cards.length;
const st={q:'',t:'all',l:'all'};
const stop=new Set('a an the of in on at to and or is are how find'.split(' '));
const words=s=>String(s||'').toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
function dist(a,b){if(Math.abs(a.length-b.length)>2)return 9;const d=[...Array(a.length+1)].map((_,i)=>[i,...Array(b.length).fill(0)]);for(let j=1;j<=b.length;j++)d[0][j]=j;
 for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++){d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]!==b[j-1]));if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])d[i][j]=Math.min(d[i][j],d[i-2][j-2]+1)}return d[a.length][b.length]}
const near=(t,w)=>t.length>=4&&dist(t,w)<=(t.length>=7?2:1);
const data=cards.map(c=>{const ti=$('h3',c),me=$('.meta span',c);return{c,ti,me,t:ti.textContent,m:me?me.textContent:'',w:words(c.dataset.x)}});
const all=new Set(data.flatMap(d=>d.w));
function score(d,toks,known){let sum=0;const hits=[];for(let i=0;i<toks.length;i++){const x=toks[i];let h=d.w.find(w=>w===x||w.startsWith(x)),n=10,len=x.length;
 if(!h&&!known[i]){h=d.w.find(w=>near(x,w));n=6;len=h?h.length:0}if(!h)return null;sum+=n;hits.push([h,len])}return{sum,hits}}
function mark(text,hits){const l=text.toLowerCase(),r=[];for(const[h,len]of hits){let i=l.indexOf(h);while(i>=0){if(i===0||!/[a-z0-9]/.test(l[i-1])){r.push([i,i+Math.min(len,h.length)]);break}i=l.indexOf(h,i+1)}}
 r.sort((a,b)=>a[0]-b[0]);let o='',p=0;for(const[a,b]of r){if(a<p)continue;o+=esc(text.slice(p,a))+'<mark>'+esc(text.slice(a,b))+'</mark>';p=b}return o+esc(text.slice(p))}
// odometer count
const odo=$('.odo'),cw=$('.cw'),sr=$('.sr'),em=$('.empty'),et=$('.et',em),fbb=$('.fb'),fn=$('.fn'),sx=$('.sx'),sf=$('.sfield');
const ROWS=Array.from({length:20},(_,i)=>'<s>'+(i%10)+'</s>').join('');let srT;
function setOdo(n,first){const s=String(n);if(odo.children.length!==s.length||odo.querySelector('u')===null){odo.innerHTML='';[...s].forEach(()=>{const u=document.createElement('u');u.setAttribute('aria-hidden','true');u.innerHTML=ROWS;u.style.transition='none';odo.appendChild(u)});void odo.offsetWidth}
 const go=()=>[...odo.children].forEach((u,i)=>{u.style.transition=rm?'none':`transform ${first?1.4:.7}s cubic-bezier(.2,.7,.2,1) ${i*120}ms`;u.style.transform=`translateY(-${(10+ +s[i])*1.3}em)`});first&&!rm?setTimeout(go,250):go()}
// pinned pill
const bar=$('#sbar'),pill=$('.spill'),pt=$('.pt',pill);let out=false;
const activeF=()=>st.q||st.t!=='all'||st.l!=='all';
function pillUpd(){pt.textContent=st.q||'Filters on';pill.classList.toggle('on',out&&!!activeF());pill.tabIndex=pill.classList.contains('on')?0:-1}
if('IntersectionObserver' in window)new IntersectionObserver(es=>{const e=es[0];out=!e.isIntersecting&&e.boundingClientRect.top<0;pillUpd()}).observe(bar);
pill.addEventListener('click',()=>{bar.scrollIntoView({behavior:rm?'auto':'smooth',block:'center'});box.focus({preventScroll:true})});
let firstRun=true;
function apply(){
 let toks=words(st.q);const f=toks.filter(x=>!stop.has(x));if(f.length)toks=f;
 const known=toks.map(x=>[...all].some(w=>w.startsWith(x)));
 const first=new Map();cards.forEach(c=>{if(!c.hidden)first.set(c,c.getBoundingClientRect())});
 const res=[];
 data.forEach(d=>{const c=d.c;let ok=(st.t==='all'||c.dataset.t===st.t)&&(st.l==='all'||c.dataset.l===st.l);let s=null;if(ok&&toks.length){s=score(d,toks,known);ok=!!s}d.s=s;d.ok=ok;if(ok)res.push(d)});
 res.sort((a,b)=>toks.length?(b.s.sum-a.s.sum||orig.get(a.c)-orig.get(b.c)):orig.get(a.c)-orig.get(b.c));
 data.forEach(d=>{d.c.hidden=!d.ok;d.ti.innerHTML=d.ok&&d.s?mark(d.t,d.s.hits):esc(d.t);if(d.me)d.me.innerHTML=d.ok&&d.s?mark(d.m,d.s.hits):esc(d.m)});
 res.forEach(d=>grid.appendChild(d.c));
 if(!firstRun&&!rm){let k=0;res.forEach(d=>{const c=d.c,f0=first.get(c),l=c.getBoundingClientRect();
  if(f0){const dx=f0.left-l.left,dy=f0.top-l.top;if(dx||dy)c.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:'none'}],{duration:420,easing:EASE})}
  else c.animate([{opacity:0,transform:'translateY(16px)'},{opacity:1,transform:'none'}],{duration:420,easing:EASE,delay:Math.min(k++,6)*90,fill:'backwards'})})}
 const n=res.length;setOdo(n,firstRun);firstRun=false;
 cw.textContent=(n!==TOTAL?'of '+TOTAL+' ':'')+'sums';if(fn)fn.textContent=n;
 clearTimeout(srT);srT=setTimeout(()=>{sr.textContent=n+(n===1?' sum shown':' sums shown')},500);
 em.hidden=n>0;if(!n)et.textContent=st.q?'No sum matches \u201c'+st.q+'\u201d.':'No sums with these filters.';$('.clr',em).textContent=st.q?'Clear search':'Clear filters';
 $$('.chip[data-g]').forEach(ch=>ch.classList.toggle('on',ch.dataset.k===st[ch.dataset.g]));
 const fc=(st.t!=='all')+(st.l!=='all');fbb.hidden=!fc;fbb.textContent=fc;sx.hidden=!box.value;sf.classList.toggle('has',!!box.value);pillUpd()}
box.addEventListener('input',()=>{st.q=box.value.trim();apply();const r=bar.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)bar.scrollIntoView({block:'start',behavior:rm?'auto':'smooth'})});
box.addEventListener('keydown',e=>{if(e.key==='Escape'){if(box.value){box.value='';st.q='';apply()}else box.blur()}else if(e.key==='Enter')box.blur()});
sx.addEventListener('click',()=>{box.value='';st.q='';apply();box.focus()});
$('.clr',em).addEventListener('click',()=>{if(st.q){box.value='';st.q=''}else{st.t='all';st.l='all'}apply()});
document.addEventListener('click',e=>{const ch=e.target.closest('.chip[data-g]');if(ch){st[ch.dataset.g]=ch.dataset.k;apply()}});
addEventListener('keydown',e=>{if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)&&!document.querySelector('dialog[open]')){e.preventDefault();box.focus()}});
// filters bottom sheet (phones)
const fs=$('#fs'),fb=$('.fbtn');let pushed=false;
function closeSheet(){if(!fs.open)return;if(rm){fs.close();return}fs.classList.add('closing');setTimeout(()=>{fs.classList.remove('closing');fs.close()},230)}
function dismiss(){if(pushed){pushed=false;history.back()}else closeSheet()}
fb.addEventListener('click',()=>{fs.showModal();history.pushState({fs:1},'');pushed=true});
fs.addEventListener('cancel',e=>{e.preventDefault();dismiss()});
$('.fx',fs).addEventListener('click',dismiss);$('.btn.ok',fs).addEventListener('click',dismiss);
fs.addEventListener('click',e=>{const r=fs.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dismiss()});
addEventListener('popstate',()=>{if(fs.open){pushed=false;closeSheet()}});
addEventListener('pageshow',e=>{if(e.persisted&&fs.open)fs.close()});
const ph=()=>{box.placeholder=matchMedia('(max-width:700px)').matches?'Search '+TOTAL+' sums\u2026':'Search '+TOTAL+' sums: clocks, averages, series\u2026'};ph();matchMedia('(max-width:700px)').addEventListener('change',ph);
apply();
})();
