import os,sys,html,json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW='--preview' in sys.argv
OUT=sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else ROOT
SITE='https://themindmatics.vercel.app'
EMAIL='hellomindmatics@gmail.com'
IG='https://www.instagram.com/the.mindmatics';YT='https://www.youtube.com/@the.mindmatics'
I={
'arr':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
'ig':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor"/></svg>',
'yt':'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.3 5 12 5 12 5s-6.3 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.7 2 12 2 12s0 3.3.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.7 19 12 19 12 19s6.3 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.5.4-4.8.4-4.8s0-3.3-.4-4.8zM10 15V9l5.2 3z"/></svg>',
'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7l8 6 8-6"/></svg>',
'play':'<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>',
'cp':'<svg class="cc" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg><svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>',
'chk':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>',
'mark':'<svg viewBox="-5 0 110 100"><polygon points="6,88 6,12 22,12 42,40 62,12 78,12 78,88 62,88 62,36 42,64 22,36 22,88" fill="#1f2a5b" stroke="#1f2a5b" stroke-width="6" stroke-linejoin="round"/><polygon points="75.5,33 84.5,33 84.5,45.5 97,45.5 97,54.5 84.5,54.5 84.5,67 75.5,67 75.5,54.5 63,54.5 63,45.5 75.5,45.5" fill="#1f2a5b" stroke="#1f2a5b" stroke-width="8" stroke-linejoin="round"/><polygon points="75.5,33 84.5,33 84.5,45.5 97,45.5 97,54.5 84.5,54.5 84.5,67 75.5,67 75.5,54.5 63,54.5 63,45.5 75.5,45.5" fill="#f0dbbb" stroke="#f0dbbb" stroke-width="2" stroke-linejoin="round"/></svg>'}
ARR=f'<span class="arr">{I["arr"]}{I["arr"]}</span>'
def fr(a,b): return f'<span class="fr"><i>{a}</i><i>{b}</i></span>'
exec(open(os.path.join(ROOT,'_src','content.py')).read())
def esc(s): return html.escape(s,quote=True)
import subprocess
def _dur(slug):
    try: return str(round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',os.path.join(ROOT,'videos',slug+'.mp4')]).decode().strip())))
    except Exception: return '40'
for _p in POSTS: _p['dur']=_dur(_p['slug'])
def make(depth):
    R='../'*depth
    def L(p=''):
        if p=='' : return (R+'index.html') if PREVIEW else (R or './')
        if p.endswith('/') : return R+p+('index.html' if PREVIEW else '')
        return R+p
    return R,L
NAVJS='''<script>addEventListener("pagereveal",function(e){if(!e.viewTransition)return;var d="fwd";try{var n=navigation.activation;if(n&&n.navigationType==="traverse"&&n.from&&n.entry.index<n.from.index)d="back";var m=(sessionStorage.getItem("mmdir")||"").split("|");if(m[0]&&Date.now()-+m[1]<4000)d=m[0];sessionStorage.removeItem("mmdir")}catch(x){}document.documentElement.dataset.nav=d})</script>'''
NAV=[('Home','',''),('Resources','resources/','res'),('Solved','solved/','solved'),('About','about/','about')]
def shell(title,desc,body,active,depth,og=None,extra_head=''):
    R,L=make(depth)
    dn=''.join(f'<a href="{L(p)}" data-o="{i}"{" class=on" if k==active else ""}>{n}</a>' for i,(n,p,k) in enumerate(NAV))
    mn=''.join(f'<a href="{L(p)}" data-o="{i}" style="--i:{i}"{" class=on" if k==active else ""}>{n}<span class="arr" style="color:var(--sand)">{I["arr"]}{I["arr"]}</span></a>' for i,(n,p,k) in enumerate(NAV))
    ogi=SITE+'/'+(og or 'cover.png')
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="claude:search" content="A multi-page website for Mindmatics, a maths and aptitude exam prep brand. It has free PDF resources, solved sums with a video and a full written solution, and an about page. Dark navy design with sand cards and a coloured accent per topic. Also called a study site or a maths learning website."><meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{ogi}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1f2a5b">
<link rel="icon" href="{R}logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gelasio:wght@600;700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}css/site.css?v=5">{NAVJS}{extra_head}</head><body>
<header class="hd"><div class="wrap in"><a class="brand" href="{L()}" data-o="0"><span class="bd">{I['mark']}</span>Mindmatics</a>
<nav class="dn" aria-label="Main">{dn}<span class="sw"></span></nav>
<button class="bg" aria-label="Menu" aria-expanded="false"><i></i><i></i><i></i></button></div>
<div class="menu" id="menu">{mn}<div class="soc"><a href="{IG}" aria-label="Instagram" target="_blank" rel="noopener">{I['ig']}</a><a href="{YT}" aria-label="YouTube" target="_blank" rel="noopener">{I['yt']}</a></div></div></header>
<main>{body}</main>
<footer class="ft"><div class="wrap"><div class="cols">
<div><a class="brand" href="{L()}" data-o="0"><span class="bd">{I['mark']}</span>Mindmatics</a><p style="color:#e8dcc0;font-size:14.5px;margin:14px 0 0;max-width:290px">One maths sum at a time, for CAT, SNAP, XAT, GMAT, MAT and aptitude exams.</p></div>
<div><h4>Pages</h4>{''.join(f'<a class="l" href="{L(p)}" data-o="{i}">{n}</a>' for i,(n,p,k) in enumerate(NAV))}</div>
<div><h4>Follow</h4><a class="l" href="{IG}" target="_blank" rel="noopener">Instagram · @the.mindmatics</a><a class="l" href="{YT}" target="_blank" rel="noopener">YouTube · @the.mindmatics</a></div>
<div><h4>Contact</h4><a class="l" href="mailto:{EMAIL}">{EMAIL}</a><div class="soc" style="margin-top:12px"><a href="{IG}" aria-label="Instagram" target="_blank" rel="noopener">{I['ig']}</a><a href="{YT}" aria-label="YouTube" target="_blank" rel="noopener">{I['yt']}</a><a href="mailto:{EMAIL}" aria-label="Email">{I['mail']}</a></div></div>
</div><div class="small">© 2026 Mindmatics. Free resources and a new sum every day. Made by <a href="https://madeehaanwar.vercel.app" target="_blank" rel="noopener" class="by">Madeeha Anwar</a>.</div></div></footer>
<script src="{R}js/site.js?v=3"></script></body></html>'''
def write(path,s):
    p=os.path.join(OUT,path);os.makedirs(os.path.dirname(p),exist_ok=True)
    if path.endswith('index.html') and not PREVIEW:
        d=path[:-10];s=s.replace('</head>',f'<link rel="canonical" href="{SITE}/{d}"></head>',1)
    if path=='index.html': s=s.replace('</head>','<meta name="google-site-verification" content="emuPzWowu7QCtQDu1NwbM6T6Y_sGqR0Lf3QKUPkSZlE" /></head>',1)
    open(p,'w').write(s)
# ---------- components
def res_card(r,L,R):
    return f'''<a class="card res rv t-{r['t']}" href="{L('resources/')}"><span class="stripe"></span><img src="{R}{r['img']}" alt="{esc(r['name'])} cover" loading="lazy"><div class="rb"><h3>{r['name']}</h3><p>{r['short']}</p><div class="tags"><span class="pill">FREE PDF</span><span class="pill nv">{r['pages']}</span></div><span class="go">Get it free {ARR}</span></div></a>'''
def post_card(p,L,R):
    t=TOPICS[p['t']]
    return f'''<a class="card sc rv t-{p['t']}" data-t="{p['t']}" data-l="{p['level']}" data-x="{esc(re.sub('<[^>]+>','',p['title'])+' '+t['label']+' '+p['topic']+' '+p['level']+' '+p['slug'].replace('-',' '))}" href="{L('solved/'+p['slug']+'/')}"><div class="th"><img src="{R}posters/{p['slug']}.jpg" alt="{esc(p['title'])}" loading="lazy"><span class="play">{I['play']}</span></div><div class="bd2"><span class="pill" style="margin-bottom:10px">{t['label']}</span><h3>{p['title']}</h3><div class="meta"><span>{p['level']} · {p['topic']}</span><span>{p['read']} min read</span></div></div></a>'''
def chips(posts,target):
    present={p['t'] for p in posts};ks=[k for k in ['quant','di','lr','trick'] if k in present]
    c='<button class="chip on" data-k="all">All</button>'+''.join(f'<button class="chip" data-k="{k}">{TOPICS[k]["label"]}</button>' for k in ks)
    return f'<div class="chips" data-filter="{target}">{c}</div>'
# ---------- pages
def home():
    R,L=make(0)
    covers=''.join(f'<img src="{r["img"]}" alt="">' for r in RES[:3])
    body=f'''<div class="wrap"><section class="hero"><div><div class="eyebrow rv">Free for CAT · SNAP · XAT · GMAT · MAT</div>
<h1 class="rv" style="margin-top:14px">One maths sum <em>at a time.</em></h1>
<p class="lead rv">Free formula sheets and starter packs for aptitude exams, plus a new sum every day. Watch it solved in 40 seconds, or read every step.</p>
<div class="cta rv"><a class="btn" href="{L('resources/')}">Free resources {ARR}</a><a class="btn ghost" href="{L('solved/')}">Watch Solved {ARR}</a></div>
<div class="exams rv"><span>Quant</span><span>Data Interpretation</span><span>Logical Reasoning</span></div></div>
<div class="fan rv">{covers}</div></section>
<section class="sec" id="resources"><div class="sec-h rv"><div><div class="eyebrow">Start here</div><h2 style="margin-top:8px">Free resources</h2><p>Four PDFs, free to download. No sign-up.</p></div><a class="link" href="{L('resources/')}">See all {ARR}</a></div>
<div class="grid g3">{''.join(res_card(r,L,R) for r in RES)}</div></section>
<section class="sec" id="solved"><div class="sec-h rv"><div><div class="eyebrow">Solved</div><h2 style="margin-top:8px">Latest sums, solved step by step</h2><p>{len(POSTS)} videos and counting. Every video comes with the full written solution, formulas and the trap to avoid.</p></div><a class="link" href="{L('solved/')}">All solved {ARR}</a></div>
<div class="grid g3 sg" id="hg">{''.join(post_card(p,L,R) for p in POSTS[:6])}</div></section>
<section class="strip rv"><div><h2>New sum every day</h2><p>Follow along on Instagram and YouTube, then come here for the written solution and the free PDFs.</p></div><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{IG}" target="_blank" rel="noopener">{I['ig'].replace('<svg','<svg width=20 height=20')} Instagram</a><a class="btn ghost" href="{YT}" target="_blank" rel="noopener">{I['yt'].replace('<svg','<svg width=20 height=20')} YouTube</a></div></section></div>'''
    write('index.html',shell('Mindmatics · One maths sum at a time','Free formula sheets, starter packs and a new solved maths sum every day for CAT, SNAP, XAT, GMAT, MAT and aptitude exams.',body,'',0))
def resources():
    R,L=make(1)
    rows=''
    for r in RES:
        aid={'trick':'tricks'}.get(r['t'],r['t']);al='<span id="formula"></span>' if r['t']=='quant' else ''
        rows+=f'''{al}<article id="{aid}" class="rrow rv t-{r['t']}"><img class="cv" src="{R}{r['img']}" alt="{esc(r['name'])} cover" data-prev data-img="{R}{r['img']}" data-name="{esc(r['name'])}" data-href="{r['url']}"><div><span class="pill">FREE PDF · {r['pages']}</span><h2 style="margin-top:12px">{r['name']}</h2><p style="margin:8px 0 0;color:#3b4678">{r['short']}</p><ul>{''.join(f'<li>{x}</li>' for x in r['inside'])}</ul><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn ac" href="{r['url']}" target="_blank" rel="noopener">Get it free {ARR}</a><a class="btn" style="--bgc:transparent;--fg:var(--navy);border-color:rgba(31,42,91,.3)" href="#" data-prev data-img="{R}{r['img']}" data-name="{esc(r['name'])}" data-href="{r['url']}">Preview</a></div></div></article>'''
    body=f'''<div class="wrap"><div class="ph"><div class="eyebrow">Resources</div><h1>Free PDFs for aptitude exams</h1><p>Made to be used, not just saved. Download, print, or keep on your phone.</p></div><div style="margin-top:30px">{rows}</div>
<div class="card rv dashed" style="padding:22px;--ac:#8f7bd8;background:transparent;box-shadow:none"><b>More coming soon</b><p style="margin:6px 0 0;font-size:14.5px">A 30-day study plan is next. Follow @the.mindmatics to hear first.</p></div></div>
<div class="lb" role="dialog" aria-modal="true" aria-label="Preview"><div class="box"><img src="" alt=""><div class="nm" style="font-weight:800;margin-bottom:14px"></div><a class="btn ac" href="#" target="_blank" rel="noopener">Get it free {ARR}</a><button class="x">Close</button></div></div>'''
    write('resources/index.html',shell('Free resources · Mindmatics','Free Quant Formula Sheet, Data Interpretation Starter, Logical Reasoning Starter and Speed Maths Tricks PDFs for CAT, SNAP, XAT, GMAT and MAT.',body,'res',1))
def chipset(g,pairs,cls=''):
    return f'<div class="chips{cls}" data-g="{g}" role="group">'+''.join(f'<button type="button" class="chip{" on" if k=="all" else ""}" data-g="{g}" data-k="{k}">{n}</button>' for k,n in pairs)+'</div>'
MAG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/></svg>'
def solved_list():
    R,L=make(1)
    present={p['t'] for p in POSTS}
    tp=[('all','All')]+[(k,TOPICS[k]['label']) for k in ['quant','di','lr','trick'] if k in present]
    lv=[('all','All')]+[(k,k) for k in ['Easy','Medium','Hard'] if any(p['level']==k for p in POSTS)]
    n=len(POSTS)
    body=f'''<div class="wrap"><div class="ph"><div class="eyebrow">Solved</div><h1>Every sum, solved step by step</h1><p>Read the full written solution, with formulas and the trap to avoid. A short video is there if you want one.</p></div>
<div class="sbar rv" id="sbar"><label class="sfield">{MAG}<input id="q" type="search" placeholder="Search {n} sums: clocks, averages, series\u2026" aria-label="Search solved sums" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"><kbd class="sk" aria-hidden="true">/</kbd><button type="button" class="sx" aria-label="Clear search" hidden>&times;</button></label><button type="button" class="fbtn" aria-haspopup="dialog">Filters<span class="fb" hidden></span></button></div>
<div class="frow rv">{chipset('t',tp)}<div class="lvl"><span class="lbl">Level</span>{chipset('l',lv)}</div></div>
<div class="cline"><span class="cnt"><span class="odo">{n}</span> <span class="cw">sums</span></span><span class="sr" role="status" aria-live="polite"></span></div>
<div class="grid g3 sg" id="sg">{''.join(post_card(p,L,R) for p in POSTS)}</div><p class="empty" hidden><span class="et">Nothing here yet.</span> <button type="button" class="clr">Clear</button></p></div>
<dialog class="fsheet" id="fs" aria-label="Filters"><div class="fh"><b>Filters</b><button type="button" class="fx" aria-label="Close">&times;</button></div><div class="fl">Topic</div>{chipset('t',tp)}<div class="fl">Level</div>{chipset('l',lv)}<button type="button" class="btn ok">Show <span class="fn">{n}</span> sums</button></dialog>
<button type="button" class="spill" aria-label="Back to search" tabindex="-1">{MAG}<span class="pt"></span></button>'''
    write('solved/index.html',shell('Solved · Mindmatics','Maths, data interpretation and logical reasoning sums solved step by step, with video, formulas and the common trap.',body,'solved',1))
def solved_page(i,p):
    R,L=make(2)
    t=TOPICS[p['t']];pdf=[r for r in RES if r['t']==t['res']][0]
    steps=''
    for n,s in enumerate(p['steps']):
        fb=''.join(f'<div class="fbox" data-copy="{esc(f["copy"])}"><span class="lbl">{f["label"]}</span><button class="cp" aria-label="Copy formula">{I["cp"]}</button>{"".join(f"<span class=ln>{x}</span>" for x in f["lines"])}</div>' for f in s.get('f',[]))
        o=' open' if n==0 else ''
        steps+=f'''<div class="step{o}"><button aria-expanded="{'true' if n==0 else 'false'}"><span class="n">{n+1}</span><span class="t">{s['t']}</span><span class="pl"></span></button><div class="reveal{o}"><div><div class="body">{s['body']}{fb}</div></div></div></div>'''
    prev=POSTS[i-1] if i>0 else None;nxt=POSTS[i+1] if i<len(POSTS)-1 else None
    pn=''
    if prev: pn+=f'<a rel="prev" href="{L("solved/"+prev["slug"]+"/")}"><small>← Previous</small><b>{prev["title"]}</b></a>'
    if nxt: pn+=f'<a rel="next" href="{L("solved/"+nxt["slug"]+"/")}" style="text-align:right"><small>Next →</small><b>{nxt["title"]}</b></a>'
    body=f'''<div class="wrap"><div class="crumb"><a href="{L()}">Home</a>›<a href="{L('solved/')}">Solved</a>›<span>{t['label']}</span></div>
<article class="sp t-{p['t']}"><div class="head"><div class="tagrow"><span class="pill">{t['label']}</span><span class="pill nv">{p['level']}</span><span class="pill line" style="color:var(--sand)">{p['topic']}</span><span class="pill line" style="color:var(--sand)">{p['read']} min read</span></div><h1>{p['title']}</h1></div>
<button class="vtab" aria-controls="vd" aria-expanded="false"><span class="vi">{I['play']}</span><span class="vt">Watch video</span></button>
<div class="vdrawer" id="vd" aria-hidden="true"><div class="vscrim"></div><aside class="vpanel" role="dialog" aria-label="Video"><button class="vx" aria-label="Close video">&times;</button><div class="vframe"><video controls playsinline preload="none" poster="{R}posters/{p['slug']}.jpg"><source src="{R}videos/{p['slug']}.mp4" type="video/mp4"></video></div><div class="vcap">{p['dur']} seconds. Same solution as the text.</div></aside></div>
<div class="paper-col"><div class="paper">
<section class="blk"><h2>The question</h2><div class="q">{p['q']}<small>{p['qnote']}</small></div>
<div class="try"><button class="btn ac tbtn" data-reveal="ans1" data-show="Try it first, then tap to check" data-hide="Hide the answer" aria-expanded="false"><span class="lab">Try it first, then tap to check</span></button>
<div class="reveal" id="ans1"><div><div class="ans mask"><b>THE ANSWER</b><div class="big">{p['ans']}</div></div></div></div></div></section>
<section class="blk"><h2>{p['traph']}</h2><div class="trap{'' if p['wrong'] else ' why'}">{('<b>Most people say '+p['wrong']+'.</b> ') if p['wrong'] else ''}{p['trap']}</div></section>
<section class="blk"><h2>Solution, step by step</h2>{steps}</section>
<section class="blk"><div class="final"><span class="ic">{I['chk']}</span><div><b>{p['ans']}</b><span>{p['final']}</span></div></div></section>
<section class="blk"><h2>Now you try</h2><div class="next"><div class="q">{p['next']}</div>
<div class="try"><button class="btn tbtn" style="--bgc:var(--navy);--fg:var(--cream)" data-reveal="ans2" data-show="Show the answer" data-hide="Hide the answer" aria-expanded="false"><span class="lab">Show the answer</span></button><div class="reveal" id="ans2"><div><div class="ans mask"><b>ANSWER</b><div class="big">{p['nextans']}</div><div style="font-size:13.5px;color:var(--soft);margin-top:6px">{p['nexthow']}</div></div></div></div></div></div></section>
<section class="blk"><a class="pdfc" href="{pdf['url']}" target="_blank" rel="noopener"><img src="{R}{pdf['img']}" alt=""><div><b>{pdf['name']}</b><span>{pdf['short']}</span><em>Get it free</em></div></a></section>
</div>{'<div class="pn">'+pn+'</div>' if pn else ''}</div></article></div>'''
    desc=f"{p['title']} Solved step by step with video, formulas and the common trap. {t['label']} for CAT, SNAP, XAT, GMAT and MAT."
    write(f"solved/{p['slug']}/index.html",shell(f"{re_text(p['title'])} · Solved · Mindmatics",desc,body,'solved',2,og=f"posters/{p['slug']}.jpg"))
import re
def re_text(s): return re.sub('<[^>]+>','',s)
def about():
    R,L=make(1)
    body=f'''<div class="wrap"><div class="ph"><div class="eyebrow">About</div><h1>Maths made quick and clear</h1></div>
<div class="prose rv" style="margin-top:20px"><p>Mindmatics is built by <a href="https://madeehaanwar.vercel.app" target="_blank" rel="noopener" class="by">Madeeha Anwar</a>, a CAT and SNAP aspirant with an MBA (Marketing) from Symbiosis School for Online and Digital Learning. The idea is simple: one maths sum at a time, explained in under a minute, and written out in full so you can study it your way.</p><p>Every sum on Instagram and YouTube has a page here with the video, the written solution, the formulas in boxes and the common trap to avoid. The PDFs are free, with no sign-up.</p></div>
<div class="steps3"><div class="rv"><b>1. Watch</b><span>A 40-second video shows the trap and the shortcut.</span></div><div class="rv"><b>2. Read</b><span>The written solution has every step, so nothing is skipped.</span></div><div class="rv"><b>3. Practise</b><span>A "now you try" question and a free PDF for more.</span></div></div>
<div class="strip rv"><div><h2>Say hello</h2><p>Questions, requests for a topic, or a mistake to point out? Write to <a href="mailto:{EMAIL}" style="color:var(--sand)">{EMAIL}</a>.</p></div><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{IG}" target="_blank" rel="noopener">Instagram</a><a class="btn ghost" href="{YT}" target="_blank" rel="noopener">YouTube</a></div></div></div>'''
    write('about/index.html',shell('About · Mindmatics','About Mindmatics: one maths sum at a time for CAT, SNAP, XAT, GMAT and MAT aspirants.',body,'about',1))
home();resources();solved_list();about()
for i,p in enumerate(POSTS): solved_page(i,p)
urls=['','resources/','solved/','about/']+[f'solved/{p["slug"]}/' for p in POSTS]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}/{u}</loc></url>' for u in urls)+'</urlset>')
write('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
print('built',len(POSTS),'posts preview' if PREVIEW else 'prod')
