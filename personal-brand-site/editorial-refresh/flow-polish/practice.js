(()=>{
 const root=document.getElementById('root'),actions=document.getElementById('gy-practice-actions'),hint=document.getElementById('gy-practice-hint');
 const buttons=[...actions.querySelectorAll('[data-gy-source]')];
 const initial=hint.textContent;let selection='',wasShow=false;
 function starter(){
  return [...root.querySelectorAll('.coach-panel button.guide-action')].find(b=>b.textContent.trim()==='START LISTENING'&&!b.disabled);
 }
 function sync(){
  const start=starter(), show=Boolean(start);
  actions.hidden=!show;
  for(const b of root.querySelectorAll('.gy-practice-existing'))if(b!==start){b.classList.remove('gy-practice-existing');b.hidden=false;}
  if(start){start.classList.add('gy-practice-existing');start.hidden=true;}
  if(show&&!wasShow&&selection){selection='';hint.textContent=initial;}
  wasShow=show;
 }
 for(const b of buttons)b.addEventListener('click',()=>{
  const start=starter();if(!start){sync();return;}
  const url=new URL(location.href),demo=b.dataset.gySource==='demo';
  if(demo)url.searchParams.set('audio','synth');else url.searchParams.delete('audio');
  history.replaceState(history.state,'',url);
  selection=demo?'demo':'mic';
  hint.textContent=demo?'演示使用预设音源，不开启麦克风。下方的点评是示例。':'正在请求麦克风权限。麦克风用于检测音频输入，练习建议仍是预设示例。';
  hint.setAttribute('tabindex','-1');hint.focus({preventScroll:true});
  start.click();
 });
 const observer=new MutationObserver(sync);observer.observe(root,{childList:true,subtree:true});
 sync();
})();
