const fs=require('fs'), vm=require('vm'), assert=require('node:assert/strict');
const html=fs.readFileSync('index.html','utf8');
assert.equal((html.match(/<script>/g)||[]).length,1);
assert.ok(html.indexOf('</template>')<html.indexOf('<script>'));
assert.match(html,/<details open><summary>Agent 过程评测/);
assert.equal((html.match(/class="number">/g)||[]).length,8);
assert.doesNotMatch(html,/id="originalLabel"/);
assert.match(html,/这轮 AI 试点，值得扩大吗/);
assert.match(html,/class="forecast-heading"><h2 id="matrix-title">方向预测<\/h2><nav class="trend-switch"/);
const ids=new Set([...html.matchAll(/\bid="([\w-]+)"/g)].map(x=>x[1]));
class E{constructor(){this.dataset={};this.style={};this.tagName='BUTTON';this.offsetHeight=68;this.rect={top:700,bottom:1000,left:45,width:390,height:300};this.scrollLeft=0;this.clientWidth=420;this.children=[];this.classList={toggle(){}};this.events={};this.content={cloneNode:()=>({cloned:true})}} replaceChildren(...c){this.children=c;this.innerHTML=''} append(...c){this.children.push(...c)} prepend(...c){this.children.unshift(...c)} querySelectorAll(s){return s==='button'?this.children:[]} addEventListener(k,f){this.events[k]=f} setAttribute(k,v){this[k]=v} removeAttribute(k){delete this[k]} get childNodes(){return this.children} contains(t){return t===this} matches(){return false} closest(q){return q==="[data-peek]"&&this.dataset.peek?this:null} getBoundingClientRect(){return this.rect} animate(frames,options){this.animated=(this.animated||0)+1;this.frameOptions=options} scrollTo(v){this.scrollLeft=v.left;this.scrollBehavior=v.behavior} scrollIntoView(){} focus(){this.focused=true}}
const map=new Map(),get=id=>{assert.ok(ids.has(id),id);if(!map.has(id))map.set(id,new E());return map.get(id)};
const jump=new E(),topNav=["matrix","reading","archive"].map(x=>{const e=new E();e.dataset.topNav=x;return e}),events={},listeners={},docEvents={}, loc={hash:'#archive',origin:'https://gaoyuan-ai.xyz',hostname:'gaoyuan-ai.xyz'};
const trendList=["D01","D02","D03"].map(id=>{const b=new E();b.dataset.trend=id;return b});
const trendPanels=trendList.map(x=>get("trend-"+x.dataset.trend));
const strips=trendList.map(x=>{
 const id=x.dataset.trend,strip=get('reader-'+id),panel=get('trend-'+id);
 strip.id='reader-'+id;
 const pages=[new E(),new E()], tabs=[new E(),new E()];
 pages.forEach((p,i)=>{p.offsetLeft=420*i;p.dataset.readerPage=String(i)});
 tabs.forEach((p,i)=>p.dataset.readerMode=String(i));
 strip.querySelector=s=>pages[s.includes('"1"')?1:0];
 panel.querySelectorAll=s=>s==='[data-reader-page]'?pages:s==='[data-reader-mode]'?tabs:[];
 strip.pages=pages;strip.tabs=tabs;return strip;
});
const document={addEventListener(k,f){docEvents[k]=f},querySelector:()=>anchor,getElementById:get,createElement:()=>new E(),createTextNode:t=>t,querySelectorAll:s=>s==='.reader-strip'?strips:s==='[data-top-nav]'?topNav:s==='[data-trend]'?trendList:s==='.trend-panel'?trendPanels:[jump]};
const fetch=async url=>{const date=url.match(/(\d{4}-\d{2}-\d{2})\.md$/)?.[1];return date?{ok:true,text:async()=>`---\nslug: ${date}\n---\n## 原刊\n\n正文

## 下周追踪

跟踪真实工单使用

## 附录

必须保留`}:{ok:false}};
const anchor=new E();anchor.dataset.peek='peek-D02';
get('info-pop').hidden=true;get('peek-D02').dataset.peekTitle='能力验收';get('peek-signal-S003').dataset.peekTitle='外部产品信号';
let reduce=false;const frames=[],pageMoves=[];const W={scrollBy(o){pageMoves.push(o)},matchMedia:()=>({matches:reduce}),innerWidth:1100,innerHeight:800,scrollY:0,requestAnimationFrame(f){frames.push(f);return frames.length},addEventListener(k,f){(listeners[k]??=[]).push(f);events[k]=()=>listeners[k].forEach(fn=>fn())}};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document,location:loc,window:W,fetch,setTimeout,clearTimeout});
const settle=()=>new Promise(r=>setImmediate(r));
(async()=>{await settle();assert.equal(get('archiveList').children.length,8);
frames.shift()();assert.equal(topNav[0]['aria-current'],'location');
W.scrollY=160;get('reading').rect.top=70;events.scroll();frames.shift()();
assert.equal(get('siteHead').dataset.compact,'true');assert.equal(topNav[1]['aria-current'],'location');
W.scrollY=0;get('reading').rect.top=700;events.scroll();frames.shift()();
assert.equal(get('siteHead').dataset.compact,'false');
assert.equal(get('info-pop').hidden,true);
loc.hash='#direction-D02';events.hashchange();
assert.deepEqual(trendPanels.map(p=>p.hidden),[true,false,true]);
assert.equal(trendList[1]['aria-pressed'],'true');
const toD03=new E();toD03.dataset.trend='D03';toD03.closest=q=>q==='[data-trend]'?toD03:null;
docEvents.click({target:toD03});assert.deepEqual(trendPanels.map(p=>p.hidden),[true,true,false]);
assert.equal(trendList[2]['aria-pressed'],'true');assert.equal(trendPanels[2].animated,1);
loc.hash='#validation-D03';events.hashchange();assert.equal(strips[2].scrollLeft,420);assert.equal(strips[2].pages[0].inert,true);
const modeKey=strips[2].tabs[1],modeHost=new E();modeHost.dataset.readingRoot='D03';modeHost.querySelector=()=>modeKey;modeKey.closest=q=>q==='[data-reader-mode]'?modeKey:q==='[data-reading-root]'?modeHost:null;
docEvents.keydown({key:'ArrowLeft',target:modeKey,preventDefault(){}});assert.equal(strips[2].scrollLeft,0);
reduce=true;
docEvents.keydown({key:'ArrowRight',target:modeKey,preventDefault(){}});assert.equal(strips[2].scrollBehavior,'instant');
reduce=false;loc.hash='#archive';
docEvents.pointerover({pointerType:'mouse',target:anchor});assert.equal(get('info-pop').hidden,false);assert.equal(get('info-pop-title').textContent,'能力验收');assert.equal(get('info-pop').animated,1);
docEvents.pointerout({pointerType:'mouse',target:anchor,relatedTarget:new E()});
await new Promise(r=>setTimeout(r,310));assert.equal(get('info-pop').hidden,true);
W.innerWidth=390;docEvents.click({target:anchor,detail:1,preventDefault(){}});assert.equal(get('info-pop').dataset.mobile,'true');
docEvents.pointerdown({target:new E()});assert.equal(get('info-pop').hidden,true);
loc.hash='#matrix-S003';events.hashchange();assert.equal(get('info-pop-title').textContent,'外部产品信号');
docEvents.keydown({key:'Escape',preventDefault(){}});assert.equal(get('info-pop').hidden,true);
loc.hash='#trialChart';events.hashchange();assert.equal(get('trialArchive').hidden,false);
loc.hash='#archive';


assert.equal(get('staticForecast').hidden,true);assert.equal(get('switcher').hidden,false);assert.equal(get('liveChart').hidden,false);assert.ok(get('chart').innerHTML.includes('<svg'));assert.equal(get('switcher').children.length,3);assert.equal(get('evidence').hidden,true);assert.equal(get('outlookRail').dataset.pointOpen,'false');for(let i=0;i<3;i++){get('switcher').children[i].events.click();for(let j=0;j<3;j++)assert.equal(get('outlook'+j).hidden,i!==j);const buttons=get('pointIndex').children;buttons.at(-2).events.click();assert.equal(get('outlookRail').dataset.selectedWindow,'q1');buttons.at(-1).events.click();assert.equal(get('outlookRail').dataset.selectedWindow,'q2');assert.equal(get('evidence').hidden,false);assert.equal(get('outlookRail').dataset.pointOpen,'true');get('evidence').children.at(-1).events.click();assert.equal(get('evidence').hidden,true);assert.equal(get('outlookRail').dataset.pointOpen,'false');}get('switcher').children[1].events.click();assert.match(get('chart').innerHTML,/岗位训练与迁移/);loc.hash='#/2026-12-04';events.hashchange();await settle();assert.equal(get('fullBrief').hidden,true);assert.equal(get('retroReview').hidden,false);jump.events.click({preventDefault(){}});assert.equal(get('archive').focused,true);assert.equal(loc.hash,'#/2026-12-04');loc.hash='#/2026-12-11';events.hashchange();await settle();assert.ok(get('fullBrief').children[0].cloned);assert.equal(get('article').hidden,true);
assert.equal(get('article').hidden,true);assert.equal(get('article').innerHTML,'');
loc.hash='#/2026-12-04';events.hashchange();await settle();assert.equal(get('article').hidden,false);assert.match(get('article').innerHTML,/附录/);
assert.doesNotMatch(get('article').innerHTML,/下周追踪|跟踪真实工单使用/);
assert.match(get('trackingOriginal').innerHTML,/跟踪真实工单使用/);
assert.equal(get('nextSignals').hidden,true);get('matrix').rect={top:125,bottom:745};
events.wheel=()=>listeners.wheel.forEach(f=>f({deltaX:0,deltaY:75,target:new E()}));
events.wheel();events.scroll();await new Promise(r=>setTimeout(r,175));
assert.equal(pageMoves.length,1);assert.equal(pageMoves[0].top,48);
events.wheel();events.scroll();await new Promise(r=>setTimeout(r,175));assert.equal(pageMoves.length,1);
console.log('Static fallback, template closure, #archive initialization, forecast tab switch, archive selection and return, original document, and Vol. 008 deep link passed.');})().catch(e=>{console.error(e);process.exit(1)});
