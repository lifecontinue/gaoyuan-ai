from lxml import html
from pathlib import Path
import re, subprocess
exec(Path('build.py').read_text().split('for key,dest in outputs.items():')[0])
for key, dest in outputs.items():
 src=Path(key+'.html').read_bytes().decode();dst=(Path('out')/dest).read_bytes().decode()
 a,b=(html.fromstring(x) for x in (src,dst))
 assert a.xpath('//title/text()') == b.xpath('//title/text()')
 assert a.xpath('//link/@href') == b.xpath('//link/@href')
 assert a.xpath('//script/@src') == b.xpath('//script/@src')
 assert a.xpath('//script/text()') == b.xpath('//script[not(@id="gy-filter-script")]/text()'),key
 assert b.xpath('count(//style[@id="gy-editorial-v1"])')==1
 if key not in ('home','about','essay'):
  assert a.xpath('//@id') == [i for i in b.xpath('//@id') if i!='gy-editorial-v1']
  assert a.xpath('//a/@href')==b.xpath('//a/@href')
 if key=='home':
  aa={u.removeprefix('https://gaoyuan-ai.xyz') for u in a.xpath('//a/@href')}
  bb={u.removeprefix('https://gaoyuan-ai.xyz') for u in b.xpath('//a/@href')}
  assert aa<=bb,aa-bb
  assert b.xpath('count(//*[@data-work-kind])')==11
  p=Path('/tmp/site-refresh/filter.js');p.write_text(b.xpath('//script[@id="gy-filter-script"]/text()')[0])
 if key=='weekly':
  assert b.xpath('count(//section[starts-with(@id,"trend-D")])')==3
  assert len(b.xpath('//*[@id="archiveList"]//a'))==8
 print(key,'pass; scripts / dependencies preserved')
