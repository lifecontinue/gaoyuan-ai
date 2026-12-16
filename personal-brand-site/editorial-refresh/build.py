from pathlib import Path
import re
from html import escape

root=Path('out')
tokens='''/* GY editorial system · independently authored */
:root{
 --gy-ink:#242821;--gy-muted:#5e6256;--gy-paper:#f6f5ee;--gy-card:#fffdf8;
 --gy-line:#d7d9cb;--gy-green:#405744;--gy-tint:#e8eee3;--gy-copper:#894a33;
 --gy-serif:Georgia,"Songti SC","Noto Serif CJK SC",serif;
 --gy-mono:ui-monospace,"SFMono-Regular",Consolas,monospace;
 --gy-ease:cubic-bezier(.2,.72,.25,1);--gy-radius:12px;
}
'''
extra={}
extra['home']='''
html{--paper:var(--gy-paper);--quiet:var(--gy-muted);--rule:var(--gy-line);--ink:var(--gy-ink)}
.mast .wordmark b{background:var(--gy-green);border-radius:7px}
.mast nav a{border-bottom:2px solid transparent}
.mast nav a:hover,.mast nav a:focus-visible{color:var(--gy-green);border-color:var(--gy-green)}
.intro{padding-block:clamp(26px,5vw,54px) 24px}
.intro h1{font-size:clamp(37px,6.1vw,88px)}
.intro p{color:var(--gy-muted);line-height:1.7}
.meta.m-tag{color:var(--gy-green)}
.showcase{border-radius:var(--gy-radius);overflow:hidden}
.index .topline,.writing .topline{border-color:var(--gy-line);align-items:center}
.gy-filter{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding:10px 0 14px}
.gy-filter[hidden],.work[hidden]{display:none!important}
.gy-filter button{border:1px solid var(--gy-line);border-radius:999px;background:transparent;color:var(--gy-ink);font:600 13px/1.25 var(--sans);padding:8px 12px;cursor:pointer;min-height:40px;transition:background .18s var(--gy-ease),border-color .18s var(--gy-ease)}
.gy-filter button:hover{background:var(--gy-tint)}
.gy-filter button[aria-pressed=true]{background:var(--gy-green);border-color:var(--gy-green);color:white}
.gy-count{font:12px var(--gy-mono);color:var(--gy-muted);margin-left:auto;white-space:nowrap}
.works{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;border-bottom:0}
.works .work:nth-child(n){padding:13px;margin:0;background:var(--gy-card);border:1px solid var(--gy-line);border-radius:var(--gy-radius);transition:background .18s var(--gy-ease),border-color .18s var(--gy-ease);min-height:85px}
.works .work:hover,.works .work:focus-visible{background:var(--gy-tint);border-color:#929e8c}
.works .work strong{font-size:clamp(16px,1.65vw,21px);overflow-wrap:anywhere}
.works .work small{font-size:12px;line-height:1.55}
.tile{border-radius:8px}
.work-type{color:var(--gy-green);display:block;font:700 10px/1.2 var(--gy-mono);margin-bottom:3px;letter-spacing:.06em}
.writing .article{padding:13px 7px;transition:background .18s var(--gy-ease),color .18s var(--gy-ease)}
.writing .article:hover{background:var(--gy-tint);color:var(--gy-green)}
@media(max-width:600px){.works{grid-template-columns:1fr}.index .topline h2,.writing .topline h2{font-size:31px}.gy-filter{gap:5px}.gy-filter button{padding-inline:9px}.gy-count{font-size:11px}}
@media(prefers-reduced-motion:reduce){.gy-filter button,.works .work,.writing .article{transition:none}}
'''
extra['weekly']='''
:root{--paper:var(--gy-paper);--panel:var(--gy-card);--ink:var(--gy-ink);--muted:var(--gy-muted);--line:var(--gy-line);--accent:var(--gy-copper)}
.site-head:before{background:var(--gy-paper)}
.mast-series{border-color:var(--gy-line);color:var(--gy-muted)}
.eyebrow,.volume{color:var(--gy-green)}
.strategy-matrix{border-radius:var(--gy-radius)}
.trend-viewport{background:#fbfaf3;border-color:var(--gy-line);border-radius:9px}
.direction-reader{background:#f0f3eb;border-color:#d6ddce;border-top-color:var(--gy-green);border-radius:9px}
.direction-reader strong{color:var(--gy-green)}
.trend-switch button[aria-pressed=true]{color:var(--gy-green);border-bottom-color:var(--gy-green)}
.info-pop{background:var(--gy-card);border-color:#aab4a3;border-radius:var(--gy-radius);box-shadow:0 14px 34px #2a382329}
.info-pop>header{background:var(--gy-tint)}
.archive a{padding-inline:8px;transition:background .18s var(--gy-ease)}
.archive a:hover,.archive a[aria-current=true]{background:var(--gy-tint);color:var(--gy-green)}
.archive a[aria-current=true]{border-top-color:var(--gy-green)}
.week-focus{border-radius:var(--gy-radius)}
.week-signals li{border-color:var(--gy-line)}
@media(prefers-reduced-motion:reduce){.archive a{transition:none}}
'''
extra['room']='''
.topbar__name{font-family:var(--gy-serif);letter-spacing:-.03em}
.topbar__link{border-radius:999px;transition:background .18s var(--gy-ease),color .18s var(--gy-ease)}
.topbar__link:hover,.topbar__link:focus-visible{background:#eef2df;color:#243728}
@media(prefers-reduced-motion:reduce){.topbar__link{transition:none}}
'''
extra['white']='''
html:not([data-theme=dark]) body:not([data-theme=dark]) #emptyBoard{
 background:var(--gy-card);border-color:var(--gy-line);border-radius:var(--gy-radius)}
#emptyBoard h1{font-family:var(--gy-serif)}
.zone .tool,.zone .iconbtn,.empty-action{transition:background .18s var(--gy-ease),border-color .18s var(--gy-ease),color .18s var(--gy-ease)}
@media(prefers-reduced-motion:reduce){.zone .tool,.zone .iconbtn,.empty-action{transition:none}}
'''
extra['synthOrigin']='''
.boot-card{border-radius:var(--gy-radius);border-color:color-mix(in srgb,var(--accent) 38%,var(--line));background:var(--panel1)}
.boot-title{font:650 clamp(20px,3vw,31px)/1.14 var(--gy-serif);letter-spacing:-.025em;color:var(--txt)}
.boot-sub{color:var(--txt);opacity:.84}
.boot-card button{border-radius:999px;min-height:42px}
.glabel{font-family:var(--gy-mono)}
.seg button,.boot-card button{transition:background .18s var(--gy-ease),color .18s var(--gy-ease)}
.seg:focus-within{outline:1px solid var(--accent);outline-offset:2px}
@media(prefers-reduced-motion:reduce){.seg button,.boot-card button,.boot{transition:none}}
'''
extra['essay']='''
.wr-sidebar .wr-brand__home{font-family:var(--gy-serif);letter-spacing:-.02em}
.wr-nav button.wr-nav__item{border-inline-start:2px solid transparent;border-radius:7px;transition:background .18s var(--gy-ease),border-color .18s var(--gy-ease)}
.wr-nav button.wr-nav__item:hover{background:rgba(119,150,115,.14)}
.wr-nav button.wr-nav__item.is-active{border-inline-start-color:#8cab89;background:rgba(119,150,115,.2)}
.wr-nav .wr-nav__dot{background:#8cab89}
.wr-skill-download{border-radius:var(--gy-radius)}
.wr-mainbar__eyebrow,.wr-skill-download__label{font-family:var(--gy-mono)}
.ed-article-view h1,.ed-article-view h2{font-family:var(--gy-serif);text-wrap:pretty}
a.gy-sibling{font-size:13px;text-decoration:underline;text-underline-offset:3px;white-space:nowrap;color:inherit;opacity:.88}
a.gy-sibling:hover{opacity:1}
@media(prefers-reduced-motion:reduce){.wr-nav button.wr-nav__item{transition:none}}
'''
extra['about']='''
body{background:var(--gy-paper);color:var(--gy-ink);color-scheme:light}
.about-topbar{background:var(--gy-paper);border-color:var(--gy-line);color:var(--gy-ink)}
.about-topbar a,.about-wrap a{color:var(--gy-green);text-underline-offset:3px}
.about-topbar a:hover,.about-wrap a:hover{color:var(--gy-copper)}
.about-topbar>a:first-child{font-family:var(--gy-serif);color:var(--gy-ink)}
.about-wrap{width:min(100%,1040px);max-width:1040px;margin-inline:auto;padding-block-start:20px}
.about-hero{border-color:var(--gy-line);padding-block:clamp(30px,6vw,66px);background:transparent}
.about-hero .role{color:var(--gy-green);font-family:var(--gy-mono)}
.about-hero h1{font:650 clamp(38px,7vw,80px)/1.05 var(--gy-serif);letter-spacing:-.06em;color:var(--gy-ink);margin:8px 0 13px;text-shadow:none}
.about-hero .lede,.about-section p,.thinking-card p{color:var(--gy-muted);line-height:1.75}
.about-hero .lede{max-width:62ch}
.about-section{border-color:var(--gy-line);color:var(--gy-ink)}
.about-section h2,.about-section h3,.about-section strong{color:var(--gy-ink)}
.about-section h2{font:650 clamp(24px,3vw,36px)/1.22 var(--gy-serif)}
.about-section>h2::after{background:var(--gy-green)}
.about-wrap .thinking-card h3{text-shadow:none}
.about-products__note,.about-contact{background:var(--gy-tint);border-color:var(--gy-line);border-radius:var(--gy-radius)}
.about-contact li,.about-contact .k,.about-foot{color:var(--gy-muted)}
.thinking-links li::before{background:var(--gy-green)}
.about-wrap .thinking-card{background:var(--gy-card);border:1px solid var(--gy-line);border-radius:var(--gy-radius);transition:background .18s var(--gy-ease),border-color .18s var(--gy-ease)}
.about-wrap .thinking-card:hover,.about-wrap .thinking-card:focus-within{background:var(--gy-tint);border-color:#aab4a3}
@media(prefers-reduced-motion:reduce){.about-wrap .thinking-card{transition:none}}
'''

extra['practice']='''
.app-shell .brand strong,.app-shell .stage-heading h1,.app-shell .library-heading h2{font-family:var(--gy-serif);letter-spacing:-.024em}
.app-shell .eyebrow,.app-shell .metric-label{font-family:var(--gy-mono)}
.app-shell :is(.session-card,.coach-callout,.song-list){border-radius:var(--gy-radius)}
.app-shell :is(.section-button,.song-row,.history-button){transition:background .18s var(--gy-ease),border-color .18s var(--gy-ease)}
.app-shell :is(.section-button,.song-row,.history-button):focus-visible{outline:2px solid #b3d2ad;outline-offset:2px}
@media(prefers-reduced-motion:reduce){.app-shell :is(.section-button,.song-row,.history-button){transition:none}}
'''

cats={'music':'音乐互动','tools':'效率工具','life':'生活记录','games':'游戏体验'}
def card(name,desc,href,category,symbol):
 return f'<a class="work" href="{escape(href)}" data-work-kind="{category}"><span class="tile" aria-hidden="true">{symbol}</span><span><span class="work-type">{cats[category]}</span><strong>{escape(name)}</strong><small>{escape(desc)}</small></span><span class="arrow" aria-hidden="true">↗</span></a>'

work_data=[
('FRET FLOW','吉他和钢琴练习，跟着谱子弹，得到实时反馈。','/practice/','music','♩'),
('Web Audio 合成器','切换合成器、古筝和吉他，边弹边看频谱。','/web-audio-synth.html','music','≋'),
('素白板','用便签、画笔和连线整理还不成形的想法。','/collab-whiteboard.html','tools','▧'),
('PM Growth OS','把产品经理的日常练习做成工作台。','/pm-growth-os/','tools','PM'),
('Trails · Travel Story Map','把去过的地方放回地图。','https://travel-map.gaoyuan-ai.xyz','life','⌖'),
('Growth Starfield','用星空记录孩子的成长。','https://growth-stars.gaoyuan-ai.xyz','life','✦'),
('Child Growth Assessment','查看孩子的生长情况。','https://child-assessment.gaoyuan-ai.xyz','life','↗'),
('Baby Poop Tracker','记录宝宝排便，方便回看变化。','/poop-tracker/','life','⋯'),
('Breathe','跟着节奏做一次呼吸练习。','https://breathe.gaoyuan-ai.xyz','life','○'),
('Tank Wars','一个可以直接上手的坦克小游戏。','/tank-wars/','games','▤'),
('Neck Soccer','试试这个足球互动小游戏。','https://neck-soccer.gaoyuan-ai.xyz','games','◉'),
]
# Keep every live public project link in the directory, no accordion.
workjs='''<script id="gy-filter-script">
(()=>{
 const filter=document.querySelector('.gy-filter'),grid=document.getElementById('gy-work-list');
 const buttons=[...filter.querySelectorAll('button')],cards=[...grid.querySelectorAll('[data-work-kind]')];
 const count=filter.querySelector('.gy-count');
 function select(kind){
   let shown=0;
   for(const el of cards){el.hidden=kind!=='all'&&el.dataset.workKind!==kind;if(!el.hidden)shown++;}
   for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.workFilter===kind));
   count.textContent=shown+' 项';
 }
 for(const b of buttons)b.addEventListener('click',()=>select(b.dataset.workFilter));
 select('all');filter.hidden=false;
})();
</script>
'''

def swap_once(s,a,b):
 assert s.count(a)==1, a
 return s.replace(a,b,1)

def render(page):
 s=Path(page+'.html').read_bytes().decode()
 s=swap_once(s,'</head>',f'<style id="gy-editorial-v1">\n{tokens}{extra[page]}\n</style>\n</head>')
 if page=='home':
  a=s.index('<div class="works">',s.index('<section id="works"'))
  z=s.index('</details>',a)+len('</details>')
  buttons=''.join(f'<button type="button" aria-controls="gy-work-list" aria-pressed="{"true" if k=="all" else "false"}" data-work-filter="{k}">{v}</button>' for k,v in {'all':'全部',**cats}.items())
  nav=f'<div class="gy-filter" role="group" aria-label="筛选作品" hidden>{buttons}<span class="gy-count" role="status"></span></div>'
  s=s[:a]+nav+'\n<div class="works" id="gy-work-list">\n'+'\n'.join(card(*a) for a in work_data)+'\n</div>'+s[z:]
  s=swap_once(s,'</body>',workjs+'</body>')
 if page=='essay':
  s=swap_once(s,'<p class="wr-mainbar__eyebrow">Assistant</p>','<p class="wr-mainbar__eyebrow">写作 / WRITING</p>')
  s=swap_once(s,'      </header>\r\n\r\n      <p class="wr-status"', '        <a class="gy-sibling" href="/weekly/">企业学习周报 ↗</a>\r\n      </header>\r\n\r\n      <p class="wr-status"')
 if page=='about':
  s=swap_once(s,'<h1>我是gaoyuan（Yuan Gao）：把大模型能力做成产品的 AI 产品经理</h1>','<h1>高源 / Gao Yuan</h1>')
  s=swap_once(s,'<a href="https://www.gaoyuan-ai.xyz/">首页沉浸式书房</a>','<a href="/#works">首页作品目录</a>')
  s=swap_once(s,'逐一点开体验请回到 <a href="/#works">首页作品目录</a>——每个应用都有独立的产品浮窗与实时预览，这里不再重复介绍。','可以在<a href="/#works">首页作品目录</a>按类别找到它们，或到<a href="/study-room.html">互动书房</a>慢慢逛。')
  s=swap_once(s,'<a href="essay.html">Writing</a>','<a href="essay.html">写作</a>')
 return s

outputs={'home':'home/index.html','room':'home/study-room.html','essay':'home/essay.html','about':'home/about.html','practice':'home/practice/index.html','weekly':'weekly/index.html','white':'white/collab-whiteboard.html','synthOrigin':'synth/index.html'}
for key,dest in outputs.items():
 p=root/dest;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(render(key).encode())
Path('gy-editorial.css').write_text(tokens)
