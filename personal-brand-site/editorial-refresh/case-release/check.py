from lxml import html
from pathlib import Path
from urllib.parse import unquote,urlsplit
import re
home,about,essay=map(lambda f: html.fromstring(Path(f).read_text()), ['index.html','about.html','essay.html'])
def link(doc, href):
    return doc.xpath('//a[@href=$v]', v=href)
for href in ('/cases/fret-flow/','/cases/su-whiteboard/'):
    assert link(home,href), href
for href in ('/practice/','/collab-whiteboard.html','/web-audio-synth.html'):
    assert link(home,href), href
known={unquote(urlsplit(k).fragment) for k in essay.xpath('//*[@id="gy-catalog"]//a/@href') if k.startswith('#/p/')}
assert len(known)==37, len(known)
for a in about.xpath('//a[contains(@href,"#/p/")]'):
    assert unquote(urlsplit(a.get('href')).fragment) in known, a.get('href')
assert len(essay.xpath('//*[@id="gy-writing-notice"]'))==1
assert essay.xpath('//*[@id="gy-writing-notice"]//a/@href')==['#/']
for n,node in enumerate(essay.xpath('//script[@type="module"]')):
    Path('module-%d.mjs'%n).write_text(node.text or '')
r=Path('robots.txt').read_text()
assert re.findall(r'^User-agent:\s*(.*)$',r,re.M)==['*']
for p in ('work','survey-evaluation','intro','weekly','content/weekly'):
    assert f'Disallow: /{p}$' in r and f'Disallow: /{p}/' in r
print('All 37 article links, About cross-links, recovery markup, original app links and robots rules pass.')
