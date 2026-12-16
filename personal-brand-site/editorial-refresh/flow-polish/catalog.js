const catalog = document.querySelector('#gy-catalog');
const catForm = document.querySelector('#gy-catalog-filters');
const catQuery = document.querySelector('#gy-catalog-query');
const catTopic = document.querySelector('#gy-catalog-topic');
const catList = document.querySelector('#gy-catalog-list');
const catCount = document.querySelector('#gy-catalog-count');
const catScroll = document.querySelector('.wr-main');
const catalogKey = 'gy:writing-catalog:v1';
let catalogInView = false;
let lastCatalogState = {query:'',topic:'',scroll:0};
try {lastCatalogState={...lastCatalogState,...JSON.parse(sessionStorage.getItem(catalogKey)||'{}')};} catch {}
const normalizeCatalog=(s='')=>String(s).normalize('NFKC').toLocaleLowerCase();
const wideCatalog = ()=>matchMedia('(min-width:981px)').matches;
const catalogPosition = ()=>wideCatalog()?catScroll.scrollTop:window.scrollY;
function rememberCatalog(){
 if(!catalogInView)return;
 lastCatalogState={query:catQuery.value,topic:catTopic.value,scroll:catalogPosition()};
 try{sessionStorage.setItem(catalogKey,JSON.stringify(lastCatalogState));}catch{}
}
function nameTopic(key){
 return {'AI产品':'AI 产品','静夜思':'长文与反思'}[key]||key;
}
function catalogPostMatches(post,query,topic){
 const cs=Array.isArray(post.categories)?post.categories:[];
 const tags=Array.isArray(post.tags)?post.tags:[];
 if(topic&&!cs.includes(topic))return false;
 const text=normalizeCatalog([post.title,post.summary,post.date,...cs,...tags].join(' '));
 return normalizeCatalog(query).trim().split(/\s+/).every(word=>text.includes(word));
}
function makeCatalogCard(p){
 const row=document.createElement('li'), a=document.createElement('a');
 a.href='#/p/'+encodeURIComponent(p.slug);
 const meta=document.createElement('span'), time=document.createElement('time');
 const title=document.createElement('strong'), sum=document.createElement('span');
 title.textContent=p.title;
 const date=(p.date||'').slice(0,10);
 if(/^\d{4}-\d{2}-\d{2}$/.test(date)){time.dateTime=date;time.textContent=date;meta.append(time);}
 if(p.categories?.[0])meta.append(document.createTextNode((meta.childNodes.length?' · ':'')+nameTopic(p.categories[0])));
 meta.className='gy-cat-meta';sum.className='gy-cat-summary';
 sum.textContent=String(p.summary||'').replace(/\\x26quot;|&quot;/g,'“').replace(/\\x26amp;|&amp;/g,'&');
 a.append(meta,title);if(sum.textContent)a.append(sum);row.append(a);
 return row;
}
function fillCatalog(){
 if(!postsCache.length)return;
 const list=postsCache.filter(p=>p.slug&&p.title&&catalogPostMatches(p,catQuery.value,catTopic.value));
 catList.replaceChildren(...list.map(makeCatalogCard));
 catCount.textContent=list.length?'找到 '+list.length+' 篇文章':'没有找到文章，试试换个关键词或选「全部主题」。';
}
function openCatalog(topic){
 hideEditorialView();
 catalog.hidden=false;
 document.body.dataset.portfolioView='catalog';
 catalogInView=true;
 markNav(topic==='AI产品'?'ai-product-essays':topic==='静夜思'?'long-form-reflections':'home');
 const prior=Math.max(0,Number(lastCatalogState.scroll)||0);
 catQuery.value=typeof lastCatalogState.query==='string'?lastCatalogState.query:'';
 catTopic.value=topic===undefined?lastCatalogState.topic:topic;
 fillCatalog();
 catForm.hidden=false;
 const node=wideCatalog()?catScroll:window;
 requestAnimationFrame(()=>{
  if(!catalogInView)return;
  node.scrollTo({top:topic===undefined?prior:0,behavior:'instant'});
 });
}
function closeCatalog(){
 rememberCatalog();catalogInView=false;catalog.hidden=true;
 document.body.dataset.portfolioView='other';
}
catForm.addEventListener('submit',event=>event.preventDefault());
for(const node of [catQuery,catTopic])node.addEventListener('input',()=>{fillCatalog();rememberCatalog();});
catList.addEventListener('click',rememberCatalog);
window.addEventListener('pagehide',rememberCatalog);
