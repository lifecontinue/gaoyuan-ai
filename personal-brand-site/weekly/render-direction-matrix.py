#!/usr/bin/env python3
"""Regenerate the weekly direction matrix: python3 render-direction-matrix.py [--check]."""
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json
import sys
import re

HERE=Path(__file__).resolve().parent
DATA=HERE/'direction-matrix.json'
PAGE=HERE/'index.html'
START='<!-- DIRECTION-MATRIX:START -->'
END='<!-- DIRECTION-MATRIX:END -->'

def render(d):
    def e(s): return escape(str(s),quote=True)
    def a(h,label): return f'<a href="{e(h)}">{e(label)}</a>'
    def sid(id): return f'matrix-{id}'
    ds=d['directions']; ss=d['signals']
    valid={s['id']:s for s in ss}
    assert len(valid)==len(ss) and len({i['id'] for i in ds})==len(ds), 'duplicate IDs'
    assert all(re.fullmatch(r'S[0-9]{3}[A-Z]?',s['id']) and re.fullmatch(r'\d{4}-\d{2}-\d{2}',s['issue']) and urlsplit(s['source']).scheme=='https' for s in ss), 'invalid signal'
    out=['<section class="strategy-matrix" id="matrix" aria-labelledby="matrix-title">', '<header><h2 id="matrix-title">方向预测</h2>',f'<p class="matrix-goal">{e(d["goal"])}</p></header>', '<div class="matrix-frame"><table class="matrix-table" aria-label="企业学习方向、证据、预测和产品决策"><thead><tr><th scope="col">战略方向</th><th scope="col">证据与缺口</th><th scope="col">到期看什么</th><th scope="col">产品决策</th></tr></thead><tbody>']
    def panel(id,title,body,wide=False):
        return f'<section id="{e(id)}" data-peek-title="{e(title)}" data-peek-wide="{str(wide).lower()}" hidden>{body}</section>'
    def peek(id,label,cls=''):
        return f'<button class="peek-trigger {e(cls)}" type="button" data-peek="{e(id)}" aria-controls="info-pop" aria-expanded="false">{e(label)}</button>'
    issues=sorted(set(s['issue'] for s in ss))
    stages=['发现线索','出现产品或方法','真实客户试点','影响业务决策']
    def chart(r, order):
        if 'chart' not in r:
            return ''
        c=r['chart']; f=r['forecast']; checkpoints=[]
        for signal,stage in c['points']:
            assert signal in valid and stage in range(1,5)
            assert signal in r['signals']
            item=valid[signal]
            checkpoints.append((130+62*issues.index(item['issue']),224-(stage-1)*53,item['issue'][5:].replace('-','/'),signal))
        assert checkpoints and c['target'] in range(1,5)
        checkpoints.sort()
        deadline=f['deadline']
        x=663 if deadline.endswith('Q2') else 740
        future=(x,224-(c['target']-1)*53,deadline,r['id'])
        def path(pts):
            return ' '.join(('M' if i==0 else 'L')+str(x)+' '+str(y) for i,(x,y,_,_) in enumerate(pts))
        def point(pt,pred=False):
            x,y,date,ref=pt; title=deadline+' · 待验证' if pred else date+' · '+stages[(224-y)//53]
            key=('peek-' if pred else 'peek-signal-')+ref
            return f'<g class="trend-node" tabindex="0" role="button" data-peek="{e(key)}" aria-label="{e(title)}" aria-controls="info-pop" aria-expanded="false"><circle class="trend-hit" cx="{x}" cy="{y}" r="17"/><circle class="trend-dot" cx="{x}" cy="{y}" r="5.5"/></g>'
        grid=''.join(f'<line x1="126" x2="758" y1="{224-i*53}" y2="{224-i*53}" class="trend-grid"/><text x="13" y="{228-i*53}">{e(stage)}</text>' for i,stage in enumerate(stages))
        labels=''.join(f'<text x="{130+62*i}" y="252" text-anchor="middle">{e(date[5:].replace("-","/"))}</text>' for i,date in enumerate(issues))
        svg=f'<svg viewBox="0 0 780 266" role="group" aria-label="{e(r["title"])}折线"><rect x="604" y="30" width="157" height="207" rx="3" class="trend-future"/><text x="621" y="47">条件性预测</text>{grid}{labels}<text x="663" y="252" text-anchor="middle">27 Q2</text><text x="740" y="252" text-anchor="middle">27 Q3</text><path d="{path(checkpoints)}" class="trend-line"/><path d="{path([checkpoints[-1],future])}" class="trend-line forecast-dash"/>'+''.join(point(v) for v in checkpoints)+point(future,True)+'</svg>'
        footer=''.join(peek('peek-signal-'+ref,date,'trend-pill') for _,_,date,ref in checkpoints)+peek('peek-'+r['id'],deadline+' · 看验证条件','trend-pill')
        hidden=' hidden' if order else ''
        visual=r.get('visual',{})
        status=visual.get('status',r['stance'])
        gap=visual.get('gap',r['gap']).removeprefix('还要看：')
        legend='<p class="trend-key"><span>实线 · 已有证据</span><span>虚线 · 待验证</span><span>纵轴是证据阶段，不是增长率。</span></p>'
        left=f'<div class="trend-chart-column"><div class="trend-viewport" tabindex="0" aria-label="横向滚动查看完整曲线">{svg}</div><nav class="trend-points" aria-label="证据与预测节点">{footer}</nav>{legend}</div>'
        key=e(r['id'])
        v=r.get('validation')
        summary=f'<div class="reader-pane" data-reader-page="0"><p>{e(r["shift"])}</p><div class="direction-check"><p><strong>{e(status)}。</strong>{e(gap)}</p><p><strong>{e(deadline)} 看什么</strong><br>{e(f["claim"])}</p></div>{peek("peek-"+r["id"],"证据与改判条件 ↗","direction-peek")}</div>'
        if v:
            controls=f'<nav class="reader-tabs" aria-label="切换当前方向的内容"><button type="button" data-reader-mode="0" aria-pressed="true" aria-controls="reader-{key}">判断</button><button type="button" data-reader-mode="1" aria-pressed="false" aria-controls="reader-{key}">验证案例</button></nav>'
            study=f'<div class="reader-pane reader-case" data-reader-page="1"><h4>{e(v["title"])}</h4><p>{e(v["scene"])}</p><dl class="case-check"><dt>观察什么</dt><dd>{e(v["measure"])}</dd><dt>什么情况先不做</dt><dd>{e(v["stop"])}</dd></dl></div>'
            content=controls+f'<div class="reader-strip" id="reader-{key}" tabindex="0" aria-label="左右滑动切换判断和验证案例">{summary}{study}</div>'
        else:
            content=summary
        right=f'<aside class="direction-reader" data-reading-root="{key}" aria-labelledby="direction-title-{key}"><h3 id="direction-title-{key}">{e(r["title"])}</h3>{content}</aside>'
        return f'<section class="trend-panel" id="trend-{e(r["id"])}" aria-labelledby="direction-title-{e(r["id"])}"{hidden}>{left}{right}</section>'
    table_open=out.pop()
    out.append('<section class="strategy-chart" id="forecast" aria-label="选择一个方向查看"><nav class="trend-switch" aria-label="切换预测方向">')
    shown=[r for r in ds if 'chart' in r]
    for i,r in enumerate(shown):
        pressed='true' if i==0 else 'false'
        out.append(f'<button type="button" data-trend="{e(r["id"])}" aria-pressed="{pressed}" aria-controls="trend-{e(r["id"])}">{e(r["chart"]["label"])}</button>')
    out.append('</nav><div class="trend-stack">')
    out.extend(chart(r,i) for i,r in enumerate(shown))
    out.extend(['</div></section>','<nav class="matrix-tools" aria-label="研究资料">',peek('matrix-evidence','证据台账'),peek('matrix-intake','新内容怎么入库'),'</nav>', '<section id="matrix-full" data-peek-title="完整对照矩阵" data-peek-wide="true" hidden>',table_open])
    for r in ds:
        assert re.fullmatch(r'D[0-9]{2}',r['id']), 'invalid direction ID'
        assert len(r['signals'])>=1 and set(r['signals'])<=valid.keys(), f'unmapped evidence for {r["id"]}'
        f=r['forecast']
        out.extend([f'<tr id="{sid(r["id"])}"><th scope="row"><span class="matrix-kicker">{e(r["id"])} · {e(r["axis"])}</span><h3>{e(r["title"])}</h3><p>{e(r["shift"])}</p></th>',
         f'<td data-label="证据与缺口"><p><strong>判断：</strong>{e(r["insight"])}</p><p class="matrix-muted">{e(r["gap"])}</p><p class="matrix-links">'+' · '.join(a('#'+sid(k),valid[k]['issue'][5:].replace('-','/')) for k in r['signals'])+'</p></td>',
         f'<td data-label="到期看什么"><p class="matrix-kicker">{e(f["deadline"])} · 待验证</p><p>{e(f["claim"])}</p>{peek("peek-"+r["id"],"成立与改判条件")}</td>',
         f'<td data-label="产品决策"><p class="matrix-stance">{e(r["stance"])}</p><p>{e(r["decision"])}</p></td></tr>'])
    out.extend(['</tbody></table></div></section>','<div class="matrix-notes">','<section id="matrix-evidence" data-peek-title="证据台账 · 8 期" data-peek-wide="true" hidden><ul class="signal-list">'])
    for s in ss:
        out.append(f'<li id="{sid(s["id"])}"><strong>{e(s["id"])} · {a("#/"+s["issue"],s["issue"])} · {e(s["type"])}</strong><p>{e(s["fact"])} {a(s["source"],s["source_name"]+" ↗")}</p><p class="matrix-muted">{e(s["limit"])} <em>{e(s["use"])}</em></p></li>')
    out.extend(['</ul></section>','<section id="matrix-why" data-peek-title="原来三条怎么归位" hidden><dl>'])
    for r in d['reclassify']:
        out.append(f'<dt>{e(r["old"])} → {e(r["new"])}</dt><dd>{e(r["why"])}</dd>')
    out.extend(['</dl></section>','<section id="matrix-intake" data-peek-title="新内容怎么进矩阵" hidden>',f'<p class="intake-template">{e(d["intake"]["template"])}</p><dl>'])
    for title,body in d['intake']['rules']:
        out.append(f'<dt>{e(title)}</dt><dd>{e(body)}</dd>')
    out.extend([f'</dl><p><strong>示例：</strong>{e(d["intake"]["example"])}</p></section>','</div>'])
    for r in ds:
        f=r['forecast']
        links='　'.join(peek('peek-signal-'+k,valid[k]['issue'][5:].replace('-','/')) for k in r['signals'])
        body=f'<p>{e(r["shift"])}</p><dl class="popup-fields"><dt>已有证据与缺口</dt><dd>{e(r["gap"])}<div>{links}</div></dd><dt>{e(f["deadline"])} · 什么会发生</dt><dd>{e(f["claim"])}</dd><dt>如何验证</dt><dd>{e(f["confirm"])}</dd><dt>何时改判</dt><dd>{e(f["falsify"])}</dd><dt>产品下一步</dt><dd>{e(r["decision"])}</dd></dl>'
        out.append(panel('peek-'+r['id'],r['title'],body))
    for x in ss:
        out.append(panel('peek-signal-'+x['id'],x['issue']+' · '+x['type'],f'<p>{e(x["fact"])}</p><p>{e(x["limit"])}</p><p>{a("#/"+x["issue"],"看当期周报")} · {a(x["source"],x["source_name"]+" ↗")}</p>'))
    out.append('</section>')
    return '\n'.join(out)

def main():
    h=PAGE.read_text(encoding='utf-8')
    assert h.count(START)==h.count(END)==1, 'matrix markers missing or duplicated'
    left,mid=h.split(START,1); _,right=mid.split(END,1)
    new=left+START+'\n'+render(json.loads(DATA.read_text(encoding='utf-8')))+'\n'+END+right
    if '--check' in sys.argv:
        if new!=h: raise SystemExit('Matrix HTML is out of date.')
    else: PAGE.write_text(new,encoding='utf-8')
if __name__=='__main__': main()
