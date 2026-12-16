from pathlib import Path
import json,re,html,hashlib
from lxml import html as lh
def read(k):return Path('in',k).read_bytes().decode()
def one(s,old,new):
 assert s.count(old)==1,(old[:90],s.count(old))
 return s.replace(old,new,1)
def style(s,id,css):return one(s,'</head>',f'<style id="{id}">\n{css}\n</style>\n</head>')
def about(s):
 s=one(s,'    "email": "mailto:[邮箱]",\r\n','')
 s=one(s,'    <section class="about-section">\r\n      <h2>联系方式</h2>','    <section class="about-section" id="contact" tabindex="-1">\r\n      <h2>联系方式</h2>')
 s=one(s,'          <li><span class="k">邮箱</span><a href="mailto:[邮箱]">[邮箱]</a></li>\r\n','')
 s=one(s,'          <li><span class="k">微信</span>见首页「关于」面板二维码（公众号 / 个人微信）</li>',
 '''          <li class="gy-connect"><a href="/assets/img/qrcode.png"><img src="/assets/img/qrcode.png" width="104" height="104" alt="高源的微信公众号二维码" loading="lazy"></a><span><strong>微信公众号</strong><br>扫码关注，或在手机上打开二维码图片，保存后用微信扫一扫。</span></li>''')
 return style(s,'gy-public-contact','#contact{scroll-margin-top:76px}.gy-connect{display:flex;align-items:center;gap:14px}.gy-connect img{display:block;width:104px;height:104px;border:1px solid var(--gy-divider);border-radius:8px;background:white}.gy-connect a:focus-visible{outline:2px solid var(--gy-link);outline-offset:3px}.gy-connect span{line-height:1.5}')
def room(s):
 for a,b in [
  ('    "email": "mailto:[邮箱]",\r\n',''),
  ('<li><a href="mailto:[邮箱]">[邮箱]</a></li>','<li><a href="/about.html#contact">公众号与联系方式 ↗</a></li>'),
  ('Email：<a href="mailto:[邮箱]">[邮箱]</a>。微信公众号与个人微信二维码见首页「关于」面板。','<a href="/about.html#contact">查看微信公众号与联系方式</a>。')]:s=one(s,a,b)
 return s
def essay(s):
 css='''#gy-catalog[hidden],#gy-catalog-filters[hidden]{display:none!important}
body[data-portfolio-view=catalog] .wr-chatbox,body[data-portfolio-view=other] #gy-catalog{display:none}
#gy-catalog{padding:clamp(14px,3vw,28px) clamp(15px,3vw,30px)}
#gy-catalog h1{font:650 clamp(26px,3vw,41px)/1.1 var(--gy-serif);margin:0 0 7px;color:#f0f3fc}
.gy-cat-lede{font-size:14px;color:#b8c4da;margin:0 0 15px}
#gy-catalog-filters{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:7px;align-items:end}
#gy-catalog-filters label{display:block;color:#c1cce0;font-size:12px}
#gy-catalog-filters :is(input,select){display:block;margin-top:4px;min-height:44px;border-radius:8px;background:#202838;color:#eef2ff;border:1px solid #4b5b77;padding:6px 10px;font:inherit}
#gy-catalog-filters input{width:100%}
#gy-catalog-count{font-size:12px;color:#b8c4da;margin:11px 0 6px}
#gy-catalog-list{list-style:none;margin:0;padding:0}
#gy-catalog-list a{display:grid;gap:4px;padding:11px 9px;border-block-start:1px solid #ffffff1d;color:#eef2ff}
#gy-catalog-list a:hover{background:#202c41;text-decoration:none}
.gy-cat-meta{font-size:12px;color:#a5bce4;font-variant-numeric:tabular-nums}
.gy-cat-summary{font-size:13px;line-height:1.55;color:#c3ccdc;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.gy-cat-guide{font-size:13px;color:#b9d0fc;display:inline-block;margin-top:16px;text-decoration:underline;text-underline-offset:3px}
#gy-catalog :is(a,input,select):focus-visible{outline:2px solid #b8ceff;outline-offset:2px}
@media(min-width:981px){body[data-portfolio-view=catalog] .wr-main{max-height:100dvh;overflow-y:auto}}
@media(max-width:980px){body[data-portfolio-view=catalog] .wr-sidebar-foot{display:none}}
@media(max-width:450px){#gy-catalog-filters{grid-template-columns:minmax(0,1fr) 106px}}'''
 rows=[];posts=json.loads(read('posts'))['posts']
 options={'AI产品':'AI 产品','静夜思':'长文与反思'}
 for p in posts:
  if p.get('archived') or not p.get('slug'):continue
  date=html.escape(p.get('date',''))
  meta=date+(' · '+options.get(p['categories'][0],p['categories'][0]) if p.get('categories') else '')
  rows.append(f'<li><a href="#/p/{html.escape(p["slug"],quote=True)}"><span class="gy-cat-meta">{html.escape(meta)}</span><strong>{html.escape(p["title"])}</strong></a></li>')
 catalog='''<section id="gy-catalog" aria-labelledby="gy-catalog-title">
 <h1 id="gy-catalog-title">文章目录</h1>
 <p class="gy-cat-lede">AI 产品实践与长文反思。可以按主题浏览，也可以直接搜一篇。</p>
 <form id="gy-catalog-filters" role="search" hidden>
  <label>关键词<input type="search" id="gy-catalog-query" placeholder="搜标题、摘要或标签" autocomplete="off"></label>
  <label>主题<select id="gy-catalog-topic"><option value="">全部主题</option><option value="AI产品">AI 产品</option><option value="静夜思">长文与反思</option></select></label>
 </form>
 <p id="gy-catalog-count" role="status" aria-live="polite">'''+str(len(rows))+''' 篇文章</p>
 <ul id="gy-catalog-list">'''+''.join(rows)+'''</ul>
 <a class="gy-cat-guide" href="#/assistant">看导览与写作工具 ↗</a>
</section>'''
 s=one(s,'<body class="wr-page wr-page--agent-shell">','<body class="wr-page wr-page--agent-shell" data-portfolio-view="catalog"><script>if(location.hash.startsWith("#/p/")||location.hash==="#/assistant")document.body.dataset.portfolioView="other";</script>')
 s=one(s,'<main class="wr-main" aria-label="Assistant output">','<main class="wr-main" aria-label="写作与文章正文">')
 s=one(s,'      <section class="wr-chatbox"',catalog+'\r\n      <section class="wr-chatbox"')
 s=one(s,'<span>Overview</span>','<span>文章目录</span>')
 s=one(s,'<span>AI Product Essays</span>','<span>AI 产品</span>')
 s=one(s,'<span>Long-form Reflections</span>','<span>长文与反思</span>')
 s=one(s,'name="description" content="A three-column agent-style reading surface for Yuan Gao: navigation on the left, assistant output in the center, and past experience on the right."','name="description" content="高源的 AI 产品写作与长文反思。按主题查找文章，或搜索标题、摘要和标签。"')
 source=read('essayjs').replace('\r\n','\n').replace("from './audio-ambience.js'","from '/assets/js/audio-ambience.js'").replace("from './editorial-renderer.js'","from '/assets/js/editorial-renderer.js'")
 source=one(source,'        Back to overview','        返回文章目录')
 source=one(source,"  hideEditorialView();\n\n  if (postMatch) {",'''  if (!postMatch && hash !== '#/assistant') {
    const label = sectionMatch ? ({
      'ai-product-essays':'AI产品','long-form-reflections':'静夜思'
    })[decodeURIComponent(sectionMatch[1])] : undefined;
    openCatalog(label);
    return;
  }
  closeCatalog();
  hideEditorialView();

  if (postMatch) {''')
 source=one(source,'  if (sectionMatch) {\n    await renderCategoryFocus(postsCache, decodeURIComponent(sectionMatch[1]));\n    return;\n  }\n','')
 source=one(source,'\ninit();\n','\n'+Path('catalog.js').read_text()+'\ninit();\n')
 assert '</script' not in source.lower()
 Path('combined.mjs').write_text(source)
 s=one(s,'<script type="module" src="assets/js/essay.js"></script>','<script type="module" id="gy-writing-module">\n'+source+'\n</script>')
 s=one(s,'This page needs JavaScript to render the assistant interface.','文章索引已显示；打开站内正文需要 JavaScript。')
 s=one(s,'Please enable JavaScript, or return to the','开启 JavaScript，或返回')
 return style(s,'gy-article-directory',css)
def practice(s):
 inline=Path('practice.inline').read_text()
 css,bar=inline.split('</style>',1)
 s=one(s,'</head>',css+'</style>\n</head>')
 return one(s,'<div id="root"></div>',bar+'\n<div id="root"></div>\n<script id="gy-practice-controls">\n'+Path('practice.js').read_text()+'\n</script>')
proj={'home':('index.html',lambda x:x),'essay':('essay.html',essay),'about':('about.html',about),'room':('study-room.html',room),'practice':('practice/index.html',practice)}
manifest=[]
for k,(f,fn) in proj.items():
 s=read(k);v=fn(s);a=lh.fromstring(s);b=lh.fromstring(v)
 assert a.xpath('//link/@href')==b.xpath('//link/@href')
 if k in ('about','room'):assert 'mailto:[邮箱]' not in v
 if k=='about':assert b.xpath('//*[@id="contact"]//img/@src')==['/assets/img/qrcode.png']
 if k=='essay':
  assert len(b.xpath('//*[@id="gy-catalog-list"]/li'))==37
  assert not b.xpath('//script[@src="assets/js/essay.js"]')
 if k=='practice':assert a.xpath('//script/@src')==b.xpath('//script/@src') and '预设示例' in v
 if k=='home':assert s==v
 path=Path('out',f);path.parent.mkdir(exist_ok=True,parents=True);content=v.encode();path.write_bytes(content)
 manifest.append(dict(file=f,size=len(content),sha=hashlib.sha1(content).hexdigest()));print(k,len(content))
Path('manifest.json').write_text(json.dumps(manifest))
