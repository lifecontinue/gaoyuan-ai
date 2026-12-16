"""Independently written CSS skin, based on the reference's visual hierarchy."""
from pathlib import Path
from lxml import html
import json, hashlib, re

base = """
:root{
 --gy-reading:#edf0f3;--gy-page:#f5f7fa;--gy-raised:#fff;
 --gy-text:#222c36;--gy-text-alt:#53616d;--gy-divider:#d5dce3;
 --gy-divider-quiet:#e4e9ee;--gy-link:#264f9b;--gy-link-soft:#e7eefb;
 --gy-section-band:#e6ebf1;--gy-shadow:0 4px 13px #25364916;
 --gy-shadow-float:0 14px 34px #25364923;
 --gy-response:150ms cubic-bezier(.2,.8,.26,1);
}
"""
light = """
:root{--gy-paper:var(--gy-page);--gy-card:var(--gy-raised);--gy-ink:var(--gy-text);
 --gy-muted:var(--gy-text-alt);--gy-line:var(--gy-divider);--gy-green:var(--gy-link);--gy-tint:var(--gy-link-soft)}
"""
home = light + """
html{background:var(--gy-page)}
.mast{border-bottom-color:var(--gy-divider)}
.mast nav a:is(:hover,:focus-visible){color:var(--gy-link)}
.intro h1 span{color:#4f6382}
.index .topline,.writing .topline{background:var(--gy-section-band);border:0;border-radius:10px;padding:11px 14px}
.topline h2{font-size:clamp(26px,3vw,41px)}
.gy-filter button{background:var(--gy-raised);border-color:var(--gy-divider)}
.gy-filter button[aria-pressed=true]{color:var(--gy-link);background:var(--gy-link-soft);border-color:#a0b6dd}
.gy-filter button:active{transform:scale(.97)}
.works .work:nth-child(n){border-color:var(--gy-divider-quiet);box-shadow:0 1px 2px #25364909;transition:background var(--gy-response),box-shadow var(--gy-response),transform var(--gy-response),border-color var(--gy-response)}
.works .work:is(:hover,:focus-visible){background:var(--gy-raised);border-color:#a0b6dd;box-shadow:var(--gy-shadow)}
.work-type{letter-spacing:.035em}
.works .work small{font-size:13px}
.writing .article:focus-visible,.gy-filter button:focus-visible,.work:focus-visible{outline:2px solid var(--gy-link);outline-offset:3px}
.writing .article:hover{background:var(--gy-link-soft);color:var(--gy-link)}
@media(hover:hover) and (pointer:fine){.works .work:hover{transform:translateY(-1px)}}
@media(prefers-reduced-motion:reduce){.works .work:nth-child(n),.gy-filter button{transition:none;transform:none}}
"""
weekly = light + """
:root{--paper:var(--gy-page);--panel:var(--gy-raised);--ink:var(--gy-text);--muted:var(--gy-text-alt);--line:var(--gy-divider)}
.site-head:before{background:var(--gy-page)}
.site-head[data-compact=true]:before{box-shadow:0 1px 0 var(--gy-divider),0 4px 10px #2536490b}
.site-head .top a[aria-current=location]{color:var(--gy-link);text-decoration-color:#5275b6}
.forecast-heading{gap:10px 16px}
.forecast-heading .trend-switch button[aria-pressed=true]{color:var(--gy-link);border-bottom-color:#5275b6}
.forecast-heading .trend-switch button:hover:not([aria-pressed=true]),.matrix-tools .peek-trigger:hover{color:var(--gy-link);background:var(--gy-link-soft);border-bottom-color:#a5b9da}
.trend-viewport{background:var(--gy-raised);border-color:var(--gy-divider)}
.direction-reader{background:var(--gy-page);border-color:var(--gy-divider);border-top-color:#5275b6}
.direction-reader strong{color:var(--gy-link)}
.direction-reader .reader-tabs{background:var(--gy-section-band);border-color:var(--gy-divider);border-radius:8px}
.direction-reader .reader-tabs button{color:var(--gy-text-alt);border-radius:5px}
.direction-reader .reader-tabs button[aria-pressed=true]{background:var(--gy-raised);color:var(--gy-link);box-shadow:0 1px 3px #25364920}
.trend-future{fill:#eaf0fa}
.direction-check{border-top-color:var(--gy-divider)}
.info-pop{border-color:#b6c6d9;background:var(--gy-raised);box-shadow:var(--gy-shadow-float)}
.info-pop>header{background:var(--gy-section-band);border-bottom-color:var(--gy-divider)}
.archive,.week-watch{background:var(--gy-raised);border-color:var(--gy-divider);border-radius:10px}
.archive #archiveTitle{border-radius:8px;background:var(--gy-section-band);padding:8px 10px;font-size:clamp(20px,2vw,25px)}
.archive #archiveList a{border-top-color:var(--gy-divider-quiet);border-radius:5px;line-height:1.48}
.archive #archiveList a:is(:hover,[aria-current=true]){background:var(--gy-link-soft);color:var(--gy-link);border-top-color:#b9c9e3}
.archive .summary{line-height:1.48;color:var(--gy-text-alt)}
.week-focus{background:var(--gy-page);border-color:var(--gy-divider);border-inline-start-color:#5275b6}
.archive a:focus-visible,.trend-switch button:focus-visible,.reader-tabs button:focus-visible{outline:2px solid var(--gy-link);outline-offset:2px}
"""
about = light + """
.about-topbar{background:var(--gy-page)}
.about-wrap .about-products__note,.about-wrap .about-contact{background:var(--gy-link-soft)}
.about-wrap .thinking-card{box-shadow:0 1px 2px #2536490a;transition:box-shadow var(--gy-response),border-color var(--gy-response),transform var(--gy-response)}
.about-wrap .thinking-card:is(:hover,:focus-within){background:var(--gy-raised);border-color:#a0b6dd;box-shadow:var(--gy-shadow);transform:translateY(-1px)}
.about-wrap .thinking-card a:focus-visible{outline:2px solid var(--gy-link);outline-offset:3px}
@media(prefers-reduced-motion:reduce){.about-wrap .thinking-card:is(:hover,:focus-within){transition:none;transform:none}}
"""
essay = """
body.wr-page{--wr-line:#cedbf01b;--wr-line-strong:#cedbf034}
.wr-nav button.wr-nav__item.is-active{border-inline-start-color:#8fb4ff;background:#7b9dea29;color:#eef4ff}
.wr-nav .wr-nav__dot{background:#a1baf2}
.wr-nav button.wr-nav__item:is(:hover,:focus-visible){background:#7b9dea24}
.wr-nav button.wr-nav__item:active{transform:scale(.985)}
.wr-nav button.wr-nav__item:focus-visible{outline:2px solid #a1baf2;outline-offset:2px}
.wr-mainbar__eyebrow{color:#b5c5df}
@media(prefers-reduced-motion:reduce){.wr-nav button.wr-nav__item{transform:none}}
"""
room = """
.topbar__link{transition:background var(--gy-response),color var(--gy-response)}
.topbar__link:is(:hover,:focus-visible){background:#eaf1ff;color:#263853}
.topbar__link:active{transform:scale(.97)}
.topbar__link:focus-visible{outline:2px solid #adcbff;outline-offset:2px}
@media(prefers-reduced-motion:reduce){.topbar__link{transition:none;transform:none}}
"""
white = """
html:not([data-theme=dark]) body:not([data-theme=dark]) #emptyBoard{background:var(--gy-raised);border-color:var(--gy-divider);box-shadow:var(--gy-shadow)}
.zone .tool:not(:disabled):active,.zone .iconbtn:not(:disabled):active,.empty-action:not(:disabled):active{transform:scale(.97)}
@media(prefers-reduced-motion:reduce){.zone .tool:not(:disabled):active,.zone .iconbtn:not(:disabled):active,.empty-action:not(:disabled):active{transform:none}}
"""
synth = """
.boot-card{box-shadow:0 15px 42px #0203098a}
.boot-card button:active,.seg button:not(:disabled):active{transform:scale(.97)}
.boot-card button:focus-visible{outline:2px solid var(--txt);outline-offset:3px}
@media(prefers-reduced-motion:reduce){.boot-card button:active,.seg button:not(:disabled):active{transform:none}}
"""
practice = """
.app-shell :is(.section-button,.song-row,.history-button){transition:background var(--gy-response),border-color var(--gy-response),box-shadow var(--gy-response)}
@media(hover:hover) and (pointer:fine){.app-shell :is(.song-row,.history-button):hover{box-shadow:0 4px 14px #03071663}}
.app-shell :is(.section-button,.history-button):not(:disabled):active{transform:scale(.97)}
.app-shell :is(.section-button,.song-row,.history-button):focus-visible{outline-color:#adc7fc}
@media(prefers-reduced-motion:reduce){.app-shell :is(.section-button,.song-row,.history-button){transition:none;transform:none}}
"""

targets={
 'home':('home','index.html',home),
 'essay':('home','essay.html',essay),
 'about':('home','about.html',about),
 'room':('home','study-room.html',room),
 'practice':('home','practice/index.html',practice),
 'weekly':('weekly','index.html',weekly),
 'white':('white','collab-whiteboard.html',white),
 'synth':('synth','index.html',synth),
}
def build():
 manifest={}
 for name,(project,path,rules) in targets.items():
  original=Path('in',name+'.html').read_bytes().decode()
  assert original.count('</head>')==1 and 'id="gy-editorial-v1"' in original and 'id="gy-editorial-reference-v2"' not in original
  if name in ('home','weekly'): assert len(original)>22000
  addition='<style id="gy-editorial-reference-v2">\n'+base+rules+'\n</style>\n'
  updated=original.replace('</head>',addition+'</head>',1)
  assert updated.replace(addition,'',1)==original
  assert '@import' not in addition and 'url(' not in addition
  a,b=html.fromstring(original),html.fromstring(updated)
  for selector in ('//script/text()','//script/@src','//link/@href','//title/text()','//a/@href'):
   assert a.xpath(selector)==b.xpath(selector),(name,selector)
  if name=='weekly':
   assert len(b.xpath('//*[@id="archiveList"]//a'))==8
   assert len(b.xpath('//section[starts-with(@id,"trend-D")]'))==3
  if name=='home':
   assert len(b.xpath('//*[@data-work-kind]'))==11
   assert len(b.xpath('//*[@data-work-filter]'))==5
  f=Path('out',project,path);f.parent.mkdir(parents=True,exist_ok=True)
  data=updated.encode();f.write_bytes(data)
  manifest.setdefault(project,[]).append(dict(file=path,sha=hashlib.sha1(data).hexdigest(),size=len(data)))
  print(name,len(data),'markup, scripts and links unchanged')
 Path('manifest.json').write_text(json.dumps(manifest))
if __name__=='__main__':build()
