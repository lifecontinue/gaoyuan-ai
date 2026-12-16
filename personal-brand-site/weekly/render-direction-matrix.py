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
    out=['<section class="strategy-matrix" id="matrix" aria-labelledby="matrix-title">', '<header><h2 id="matrix-title">方向研判矩阵</h2>',f'<p class="matrix-goal">{e(d["goal"])}</p></header>', '<div class="matrix-frame"><table class="matrix-table" aria-label="企业学习方向、证据、预测和产品决策"><thead><tr><th scope="col">战略方向</th><th scope="col">证据与缺口</th><th scope="col">到期看什么</th><th scope="col">产品决策</th></tr></thead><tbody>']
    table_open=out.pop()
    icons={
      'book':'<path d="M8 7h12a3 3 0 0 1 3 3v17H11a3 3 0 0 0-3 3V7Zm19 20V10a3 3 0 0 1 3-3h12v23a3 3 0 0 0-3-3H27ZM13 13h6m-6 5h6m13-5h5m-5 5h5"/>',
      'work':'<rect x="8" y="9" width="34" height="25" rx="4"/><path d="M8 17h34m-26 6h8m-8 5h7m8-5 6 3-6 3V23Z"/><circle cx="13" cy="13" r=".6"/><circle cx="17" cy="13" r=".6"/>',
      'list':'<rect x="13" y="9" width="26" height="30" rx="3"/><path d="M21 9V6h10v3m-13 8 2 2 4-4m-6 11 2 2 4-4m5-6h5m-5 9h5"/>',
      'target':'<circle cx="24" cy="23" r="14"/><circle cx="24" cy="23" r="8"/><path d="m23 24 13-13m-2 2V7l4-4v6h6l-4 4h-6Z"/>',
      'file':'<path d="M15 7h16l8 8v23H15zM31 7v8h8m-18 7h12m-12 6h12m-12 5h7"/>',
      'refresh':'<path d="M17 11h12l5 5v12H17zM29 11v6h5m-12 3h7m-7 4h7M9 21a16 16 0 0 1 16-16m16 21a16 16 0 0 1-16 15M7 16l2 6 6-2m28 11-2-6-6 2"/>'
    }
    def badge(kind,label):
        assert kind in icons
        return f'<div class="visual-step"><svg viewBox="0 0 50 44" aria-hidden="true" focusable="false">{icons[kind]}</svg><span>{e(label)}</span></div>'
    out.append('<div class="visual-directions">')
    for r in ds:
        v=r.get('visual',{'from':['list',r['axis']],'to':['target',r['title']],'gap':r['gap'],'status':r['stance'],'tone':'clay'})
        assert v['tone'] in ('clay','olive','slate')
        out.extend([f'<article class="visual-direction" data-tone="{e(v["tone"])}" aria-labelledby="card-{e(r["id"])}">',
          f'<span class="visual-axis">{e(r["axis"])}</span><h3 id="card-{e(r["id"])}">{e(r["title"])}</h3>',
          '<div class="visual-figure" role="group" aria-label="从旧做法到假设中的新做法">'+badge(*v['from'])+'<span class="visual-arrow" aria-hidden="true">→</span>'+badge(*v['to'])+'</div>',
          f'<p class="visual-gap"><strong>{e(v["status"])}</strong><br>{e(v["gap"])}</p>',
          f'<footer class="visual-footer"><span>{e(r["forecast"]["deadline"])} 复核</span>{a("#"+sid(r["id"]),"看证据与条件 ↗")}</footer></article>'])
    out.extend(['</div>','<details class="matrix-full" id="matrix-full"><summary>展开完整对照矩阵</summary>',table_open])
    for r in ds:
        assert re.fullmatch(r'D[0-9]{2}',r['id']), 'invalid direction ID'
        assert len(r['signals'])>=1 and set(r['signals'])<=valid.keys(), f'unmapped evidence for {r["id"]}'
        f=r['forecast']
        out.extend([f'<tr id="{sid(r["id"])}"><th scope="row"><span class="matrix-kicker">{e(r["id"])} · {e(r["axis"])}</span><h3>{e(r["title"])}</h3><p>{e(r["shift"])}</p></th>',
         f'<td data-label="证据与缺口"><p><strong>判断：</strong>{e(r["insight"])}</p><p class="matrix-muted">{e(r["gap"])}</p><p class="matrix-links">'+' · '.join(a('#'+sid(k),valid[k]['issue'][5:].replace('-','/')) for k in r['signals'])+'</p></td>',
         f'<td data-label="到期看什么"><p class="matrix-kicker">{e(f["deadline"])} · 待验证</p><p>{e(f["claim"])}</p><details class="matrix-conditions"><summary>成立与改判条件</summary><p><strong>成立：</strong>{e(f["confirm"])}</p><p><strong>改判：</strong>{e(f["falsify"])}</p></details></td>',
         f'<td data-label="产品决策"><p class="matrix-stance">{e(r["stance"])}</p><p>{e(r["decision"])}</p></td></tr>'])
    out.extend(['</tbody></table></div></details>','<div class="matrix-notes">','<details id="matrix-evidence"><summary>证据台账 · 8 期</summary><ul class="signal-list">'])
    for s in ss:
        out.append(f'<li id="{sid(s["id"])}"><strong>{e(s["id"])} · {a("#/"+s["issue"],s["issue"])} · {e(s["type"])}</strong><p>{e(s["fact"])} {a(s["source"],s["source_name"]+" ↗")}</p><p class="matrix-muted">{e(s["limit"])} <em>{e(s["use"])}</em></p></li>')
    out.extend(['</ul></details>','<details><summary>原来三条怎么归位</summary><dl>'])
    for r in d['reclassify']:
        out.append(f'<dt>{e(r["old"])} → {e(r["new"])}</dt><dd>{e(r["why"])}</dd>')
    out.extend(['</dl></details>','<details id="matrix-intake"><summary>新内容怎么进矩阵</summary>',f'<p class="intake-template">{e(d["intake"]["template"])}</p><dl>'])
    for title,body in d['intake']['rules']:
        out.append(f'<dt>{e(title)}</dt><dd>{e(body)}</dd>')
    out.extend([f'</dl><p><strong>示例：</strong>{e(d["intake"]["example"])}</p></details>','</div>','</section>'])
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
