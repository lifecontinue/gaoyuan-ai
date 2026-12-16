"""Public portfolio and team research are intentionally independent surfaces."""
from pathlib import Path
import json
from hashlib import sha1
from lxml import html

def one(s,old,new):
 assert s.count(old)==1,old[:110]
 return s.replace(old,new,1)
def style(s,id,css):
 return one(s,'</head>',f'<style id="{id}">\n{css}\n</style>\n</head>')

PORTFOLIO_CSS="""
.intro.pm-hero{grid-template-columns:minmax(0,1fr) minmax(225px,310px);padding:clamp(24px,4.1vw,59px) 0 clamp(20px,3vw,34px);gap:clamp(12px,3vw,30px);align-items:end}
.pm-hero h1{font-size:clamp(35px,5.25vw,75px);letter-spacing:-.057em;text-wrap:pretty}
.pm-hero h1 span{color:var(--gy-link)}
.pm-hero .pm-deck p{max-width:34ch;margin-bottom:12px;line-height:1.75;color:var(--gy-text-alt)}
.pm-hero .pm-jumps{display:flex;align-items:center;gap:14px;flex-wrap:wrap;font-size:13px;font-weight:650}
.pm-jumps a{min-height:40px;display:inline-flex;align-items:center;gap:7px;border-radius:8px;padding:7px 0;color:var(--gy-link);text-underline-offset:4px}
.pm-jumps a:first-child{background:var(--gy-link);color:#fff;padding-inline:12px}
.pm-jumps a:hover{text-decoration:underline}
.pm-cases{margin:0 0 clamp(16px,3vw,38px);scroll-margin-top:16px}
.pm-cases .topline{background:var(--gy-section-band);border:0;border-radius:10px;padding:9px 14px;align-items:center}
.pm-cases .topline h2{font-size:clamp(23px,2.8vw,36px)}
.pm-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;margin-top:8px}
.pm-case{height:100%;border:1px solid var(--gy-divider-quiet);background:var(--gy-raised);border-radius:11px;padding:clamp(11px,1.65vw,19px);display:grid;grid-template-rows:auto auto 1fr auto;gap:7px;transition:background var(--gy-response),border-color var(--gy-response),box-shadow var(--gy-response)}
.pm-case:is(:hover,:focus-visible){border-color:#a0b6dd;background:#fbfcff;box-shadow:var(--gy-shadow)}
.pm-case:focus-visible,.pm-jumps a:focus-visible{outline:2px solid var(--gy-link);outline-offset:3px}
.pm-case .meta{color:var(--gy-link);line-height:1.35}
.pm-case h3{font:650 clamp(17px,1.7vw,24px)/1.25 var(--serif);letter-spacing:-.025em;margin:0}
.pm-case p{font-size:13px;line-height:1.6;margin:0;color:var(--gy-text-alt)}
.pm-case .pm-go{color:var(--gy-link);font-size:12px;font-weight:650}
.pm-case:hover .pm-go{text-decoration:underline;text-underline-offset:3px}
@media(max-width:680px){.intro.pm-hero{grid-template-columns:1fr}.pm-grid{grid-template-columns:1fr}.pm-case{gap:4px}.pm-hero .pm-deck p{max-width:49ch}.pm-jumps a{min-height:44px}}
@media(prefers-reduced-motion:reduce){.pm-case{transition:none}}
"""
WEEK_CSS="""
.team-brief-intro{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:4px 16px;margin:6px 0 0}
.team-brief-intro p{color:var(--gy-text-alt);font-size:13px;line-height:1.54;margin:0}
.team-brief-intro a{color:var(--gy-link);font-size:13px;line-height:1.3;font-weight:650;text-decoration:underline;text-underline-offset:3px;padding:4px 0}
.team-brief-intro a:focus-visible{outline:2px solid var(--gy-link);outline-offset:3px}
.week-signals .signal-type{display:inline-block;margin-right:5px;color:var(--gy-link);font-size:.78em;font-weight:650;letter-spacing:.03em;white-space:nowrap}
.week-focus .action-type{display:inline-block;margin-bottom:5px;font:700 11px/1.25 var(--mono);color:var(--gy-link);letter-spacing:.09em}
@media(max-width:600px){.team-brief-intro{gap:3px 6px}.team-brief-intro p{font-size:12px}}
"""
HERO='''<section class="intro pm-hero" aria-labelledby="hero-title">
<div><div class="meta m-tag">高源 / GAO YUAN · AI 产品经理</div><h1 id="hero-title">把 AI 做进<span>真实的工作</span>里。</h1></div>
<div class="pm-deck"><p>我从人在哪一步卡住开始做产品。先用原型把流程跑通，再决定哪一步交给 AI、哪一步留给人。</p>
<div class="pm-jumps"><a href="#casework">看精选案例 <span aria-hidden="true">↓</span></a><a href="/essay.html">读产品思考 <span aria-hidden="true">↗</span></a></div></div>
</section>
<section class="pm-cases" id="casework" aria-labelledby="casework-title">
<div class="topline"><div><div class="meta m-tag">SELECTED CASES</div><h2 id="casework-title">三个产品判断</h2></div><a class="micro" href="#works">全部作品 ↓</a></div>
<div class="pm-grid">
<a class="pm-case" href="#fret-demo"><span class="meta">01 / 交互原型</span><h3>练完一遍，怎么知道该重练哪里？</h3><p>FRET FLOW 把反馈放回乐谱。听到节拍、看到落点，下一遍就知道先练哪一段。</p><span class="pm-go">看三幕演示 ↓</span></a>
<a class="pm-case" href="/collab-whiteboard.html"><span class="meta">02 / 工作台设计</span><h3>想法还没成形时，先别逼人选结构。</h3><p>素白板先给一张空白画布。灵感可以贴出来，再用连线慢慢整理成关系。</p><span class="pm-go">打开素白板 ↗</span></a>
<a class="pm-case" href="/essay.html#/p/2026-07-24-Human-in-the-Loop-产品的构建复盘"><span class="meta">03 / 人机协作复盘</span><h3>流程交给 AI 后，什么情况该人来接？</h3><p>用 Human-in-the-Loop 的构建复盘，讨论人工判断应该放在流程的哪一步。</p><span class="pm-go">读构建复盘 ↗</span></a>
</div>
</section>'''
def portfolio(s):
 s=one(s,'<a href="#works">作品</a><a href="https://gaoyuan-ai.xyz/essay.html">写作</a><a href="https://gaoyuan-ai.xyz/weekly/">周报</a>','<a href="#casework">案例</a><a href="#works">作品</a><a href="/essay.html">写作</a>')
 a=s.index('<section class="intro"');b=s.index('</section>',a)+len('</section>')
 s=s[:a]+HERO+s[b:]
 s=one(s,'<section class="showcase"','<section class="showcase" id="fret-demo"')
 s=one(s,'<title>高源 / Gao Yuan · 产品、作品与写作</title>','<title>高源 / Gao Yuan · AI 产品经理作品集</title>')
 s=one(s,'<meta property="og:title" content="高源 / 亲手做出来，再拿来用。">','<meta property="og:title" content="高源 / Gao Yuan · AI 产品经理作品集">')
 s=one(s,'<meta name="description" content="高源的个人网站。这里有可以上手的产品原型、AI 产品实践以及写作。">','<meta name="description" content="高源的 AI 产品经理作品集。查看交互原型、工作台设计、人机协作复盘与产品写作。">')
 s=one(s,'<h2 id="works-title">做过的东西</h2></div><span class="micro">从能玩的开始</span>','<h2 id="works-title">作品目录</h2></div><span class="micro">按类型查看</span>')
 return style(s,'gy-portfolio-scope',PORTFOLIO_CSS)
def weekly(s):
 s=one(s,'<title>企业学习与 AI 产品战略研判周报 · 高源</title>','<title>企业学习与 AI 产品战略研判周报</title>')
 s=one(s,'按期阅读企业学习与 AI 产品战略周报，查看可回溯、可验证的技术方向预测。','为产品与研发团队整理企业学习与 AI 的每周信号、本期建议与下周追踪。')
 s=one(s,'<a class="mark" href="https://gaoyuan-ai.xyz/">Gao Yuan</a><nav aria-label="周报页导航"><a href="#matrix" data-top-nav="matrix">方向预测</a><a href="#reading" data-top-nav="reading">阅读</a><a href="#archive" data-top-nav="archive" data-archive-jump>往期</a><a href="https://gaoyuan-ai.xyz/essay.html">写作 ↗</a>','<a class="mark" href="/weekly/">企业学习研究</a><nav aria-label="周报页导航"><a href="#reading" data-top-nav="reading">本期简报</a><a href="#matrix" data-top-nav="matrix">方向预测</a><a href="#archive" data-top-nav="archive" data-archive-jump>往期</a>')
 s=one(s,'<footer class="shell foot"><span>企业学习与 AI 产品战略研判 · 高源</span><a href="https://gaoyuan-ai.xyz/">个人主页 ↗</a></footer>','<footer class="shell foot"><span>企业学习与 AI 产品战略研判</span><a href="#tracking">下周追踪 ↑</a></footer>')
 s=one(s,'<span class="mast-series">产品战略研判周报</span></h1>','<span class="mast-series">产品战略研判周报</span></h1>\n<div class="team-brief-intro"><p>给产品与研发团队：每周记录新变化、值得先验证的判断，以及下周要追的证据。</p><a href="#reading">直接读本期简报 ↓</a></div>')
 changes={
  '<h3 class="weekly-label">本周速览</h3>':'<h3 class="weekly-label">本周信号</h3>',
  '<li><strong>答案对，不等于过程可靠。</strong>':'<li><span class="signal-type">Agent 评测</span><strong>答对的任务也可能漏掉关键步骤。</strong>',
  '<li><strong>练得顺，不等于上岗能独立做。</strong>':'<li><span class="signal-type">岗位训练</span><strong>模拟学员的表现还需要岗位复测。</strong>',
  '<li><strong>定了战略，也不等于业务会采用。</strong>':'<li><span class="signal-type">采用与运营</span><strong>AI 战略写下来了，运营责任还不一定明确。</strong>',
  '<section class="week-focus">\n<h3>这轮 AI 试点，值得扩大吗？</h3>':'<section class="week-focus">\n<span class="action-type">本期产品建议</span>\n<h3>这轮 AI 试点，值得扩大吗？</h3>',
  '<strong>本期判断：</strong>先在一个岗位上同时验两件事：':'<strong>产品和研发先一起验证：</strong>选一个岗位、同一组真实任务，比较两件事：',
  '<strong>扩大的条件：</strong>':'<strong>什么时候考虑扩大：</strong>',
 }
 for old,new in changes.items():
  assert s.count(old)==2,old
  s=s.replace(old,new)
 return style(s,'gy-team-research-scope',WEEK_CSS)
def about(s):
 return one(one(s,'    <a href="weekly/">周报</a>\r\n','    <a href="/#casework">案例</a>\r\n'),'          <li><span class="k">周报</span><a href="weekly/">企业学习 AI 战略研判</a></li>\r\n','')
def essay(s):
 return one(s,'<a class="gy-sibling" href="/weekly/">企业学习周报 ↗</a>','<a class="gy-sibling" href="/#casework">精选产品案例 ↗</a>')
def room(s):
 return one(one(s,'        <a class="topbar__link" href="weekly/">周报</a>\r\n','        <a class="topbar__link" href="/#casework">案例</a>\r\n'),'每周战略研判见 <a href="weekly/">周报目录</a>。','')
targets={'home':('home','index.html',portfolio),'essay':('home','essay.html',essay),'about':('home','about.html',about),'room':('home','study-room.html',room),'practice':('home','practice/index.html',lambda x:x),'weekly':('weekly','index.html',weekly)}
def build():
 manifest={}
 for name,(project,path,transform) in targets.items():
  original=Path('in',name+'.html').read_bytes().decode()
  updated=transform(original)
  a,b=html.fromstring(original),html.fromstring(updated)
  for selector in ('//script/text()','//script/@src','//link/@href'):
   assert a.xpath(selector)==b.xpath(selector),(name,selector)
  if name!='weekly':
   assert not b.xpath('//a[contains(@href,"weekly/")]'),name
   if name=='home':
    assert b.xpath('count(//*[@id="casework"]//a[contains(@class,"pm-case")])')==3
    assert b.xpath('count(//*[@data-work-kind])')==11
    assert b.xpath('count(//*[@id="fretVisual"])')==1
   if name=='practice':assert original==updated
  else:
   assert not b.xpath('//a[@href="https://gaoyuan-ai.xyz/" or @href="https://gaoyuan-ai.xyz/essay.html"]')
   assert len(b.xpath('//*[@id="archiveList"]//a'))==8
   assert len(b.xpath('//section[starts-with(@id,"trend-D")]'))==3
   assert b.xpath('count(//*[@id="tracking"])')==1
   assert original.split('<!-- DIRECTION-MATRIX:START -->')[1].split('<!-- DIRECTION-MATRIX:END -->')[0]==updated.split('<!-- DIRECTION-MATRIX:START -->')[1].split('<!-- DIRECTION-MATRIX:END -->')[0]
   assert len(b.xpath('//template[@id="full-008"]//*[@class="signal-type"]'))==3
  f=Path('out',project,path);f.parent.mkdir(parents=True,exist_ok=True)
  data=updated.encode();f.write_bytes(data)
  manifest.setdefault(project,[]).append(dict(file=path,sha=sha1(data).hexdigest(),size=len(data)))
  print(name,len(data),'OK')
 Path('manifest.json').write_text(json.dumps(manifest))
if __name__=='__main__':build()
