const vm=require('vm'),assert=require('node:assert/strict'),fs=require('fs')
const nodes={}
function node(){return {hidden:false,innerHTML:'',value:'',childNodes:[],listeners:{},addEventListener(name,fn){this.listeners[name]=fn},setAttribute(){},append(...children){this.childNodes.push(...children)},replaceChildren(...children){this.childNodes=children},scrollTop:0,scrollTo({top}){this.scrollTop=top}}}
const doc={body:{dataset:{}},querySelector(x){return nodes[x]??=(node())},createElement:node,createTextNode:x=>x}
const posts=JSON.parse(fs.readFileSync('in/posts','utf8')).posts.filter(p=>!p.archived)
const ctx={document:doc,postsCache:posts,sessionStorage:{setItem(){},getItem(){return null}},matchMedia:()=>({matches:true}),window:{addEventListener(){}},hideEditorialView(){},markNav(){},requestAnimationFrame:cb=>cb()}
vm.runInNewContext(fs.readFileSync('catalog.js','utf8')+'\nthis.catTest={openCatalog,closeCatalog,catalogPostMatches};',ctx)
ctx.catTest.openCatalog()
assert.equal(nodes['#gy-catalog-list'].childNodes.length,37)
nodes['#gy-catalog-query'].value='Human-in-the-Loop'
nodes['#gy-catalog-query'].listeners.input()
const filtered=nodes['#gy-catalog-list'].childNodes.length
assert.ok(filtered>0&&filtered<37)
nodes['.wr-main'].scrollTop=190
ctx.catTest.closeCatalog()
nodes['.wr-main'].scrollTop=0
ctx.catTest.openCatalog()
assert.equal(nodes['.wr-main'].scrollTop,190)
assert.equal(nodes['#gy-catalog-list'].childNodes.length,filtered)
assert.equal(nodes['#gy-catalog-query'].value,'Human-in-the-Loop')
assert.ok(ctx.catTest.catalogPostMatches(posts[0],'Vibe Coding','静夜思'))
assert.ok(!ctx.catTest.catalogPostMatches(posts[0],'Vibe Coding','AI产品'))
console.log('catalog: 37 rows, keyword, category, relaunch and scroll restoration')
let href='https://gaoyuan-ai.xyz/practice/', click=[]
const makeBtn=(src)=>Object.assign(node(),{dataset:{gySource:src}})
const demo=makeBtn('demo'),mic=makeBtn('mic')
const start={textContent:'START LISTENING',hidden:false,disabled:false,classList:{add(){},remove(){}},click(){click.push(new URL(href).searchParams.get('audio'))}}
const acts=Object.assign(node(),{querySelectorAll:()=>[demo,mic]})
const root={querySelectorAll:(q)=>q.includes('guide-action')?[start]:[start]}
const hint=Object.assign(node(),{textContent:'default',focus(){}})
const pctx={document:{getElementById:id=>({'root':root,'gy-practice-actions':acts,'gy-practice-hint':hint})[id]},MutationObserver:class{observe(){}},location:{get href(){return href}},URL,history:{state:null,replaceState(_,__,u){href=String(u)}}}
vm.runInNewContext(fs.readFileSync('practice.js','utf8'),pctx)
assert.equal(acts.hidden,false);assert.equal(start.hidden,true)
demo.listeners.click();mic.listeners.click()
assert.deepEqual(click,['synth',null])
console.log('practice: explicit synthesized source, mic path clears demo, only starts on clicks')
