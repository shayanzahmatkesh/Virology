/* v3 layer: module-card PDF button, back button, homepage snow toggle.
   Annotation/highlight/pen, search, font scaling, dark mode, flashcards,
   games, videos and mindmap are the portal's existing wired features. */
(function(){
'use strict';
var cfg=window.V3_CONFIG||{};
function fa(n){return String(n).replace(/\d/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d];});}
/* --- PDF/print button inside every module card --- */
function injectModulePdf(){
  document.querySelectorAll('.portal-mod-card').forEach(function(card,i){
    var actions=card.querySelector('.pmod-actions');
    if(!actions||actions.querySelector('.pdf-print-btn'))return;
    var open=card.querySelector('[data-open-mod]');
    var id=open?open.getAttribute('data-open-mod'):'';
    var num=parseInt(String(id).replace(/\D/g,''),10)||(i+1);
    var nn=(num<10?'0':'')+num;
    var a=document.createElement('a');
    a.className='pmod-btn pdf-print-btn';
    a.href='exports/'+cfg.pdfPrefix+'-ch'+nn+'.pdf';
    a.setAttribute('download','');
    a.title='دانلود و چاپ PDF مبحث '+fa(num)+' / Download module '+num+' PDF';
    a.innerHTML='<span class="lang-fa">🖨️ PDF / چاپ مبحث '+fa(num)+'</span><span class="lang-en">🖨️ Module '+num+' PDF</span>';
    actions.appendChild(a);
  });
}
/* --- back button on every page --- */
function injectBack(){
  if(document.querySelector('.v3-back-btn'))return;
  var inGames=/\/games\//.test(location.pathname);
  var isIndex=/(^|\/)(index\.html)?$/.test(location.pathname)||!!document.getElementById('portalHomeView');
  var b=document.createElement(isIndex?'button':'a');
  b.className='v3-back-btn'; b.type='button';
  b.innerHTML='<span aria-hidden="true">→</span><span>بازگشت</span><span dir="ltr" style="font-size:.82em;opacity:.75">Back</span>';
  if(isIndex){
    b.addEventListener('click',function(){
      var home=document.getElementById('goHomeBtn');
      if(home){home.click();}
      else if(location.hash&&location.hash!=='#home'){location.hash='#home';}
      else{history.back();}
    });
  }else{
    b.href=inGames?'../index.html':'index.html';
  }
  document.body.appendChild(b);
}
/* --- Christmas snow, homepage only, with toggle --- */
function initSnow(){
  if(!document.getElementById('portalHomeView'))return;
  var canvas=document.createElement('canvas');canvas.id='snowCanvas';canvas.setAttribute('aria-hidden','true');
  document.body.appendChild(canvas);
  var btn=document.createElement('button');
  btn.id='snowToggleBtn';btn.type='button';btn.className='action-pill-btn snow-toggle-btn';
  btn.title='برف کریسمس / Christmas snow';btn.innerHTML='<span>❄️</span><span class="btn-label lang-fa">برف</span><span class="btn-label lang-en">Snow</span>';
  var actions=document.querySelector('.header-actions');
  if(actions)actions.appendChild(btn);
  var key=cfg.snowKey||'v3_snow_mode',stored=null;
  try{stored=localStorage.getItem(key);}catch(e){}
  var enabled=stored?stored==='on':!window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ctx=canvas.getContext('2d'),flakes=[],raf=null,W=innerWidth,H=innerHeight;
  function resize(){W=innerWidth;H=innerHeight;var d=Math.min(devicePixelRatio||1,1.5);canvas.width=W*d;canvas.height=H*d;ctx.setTransform(d,0,0,d,0,0);}
  function make(){flakes=[];var n=Math.min(140,Math.max(50,Math.floor(W/10)));
    for(var i=0;i<n;i++)flakes.push({x:Math.random()*W,y:Math.random()*H,r:1+Math.random()*2.6,s:.35+Math.random()*1.1,drift:Math.random()*Math.PI*2,glyph:i%9===0});}
  function tick(){
    if(!enabled||!document.body.classList.contains('on-home')||document.hidden){raf=null;ctx.clearRect(0,0,W,H);return;}
    ctx.clearRect(0,0,W,H);
    flakes.forEach(function(f){
      f.y+=f.s;f.drift+=.008;f.x+=Math.sin(f.drift)*.45;
      if(f.y>H+12){f.y=-12;f.x=Math.random()*W;}
      if(f.x>W+12)f.x=-12; if(f.x<-12)f.x=W+12;
      if(f.glyph){ctx.font=(10+f.r*5)+'px serif';ctx.fillStyle='rgba(255,255,255,.92)';ctx.fillText('❄',f.x,f.y);}
      else{ctx.beginPath();ctx.arc(f.x,f.y,f.r,0,Math.PI*2);ctx.fillStyle='rgba(255,255,255,.88)';ctx.fill();}
    });
    raf=requestAnimationFrame(tick);
  }
  function sync(){btn.classList.toggle('active',enabled);btn.setAttribute('aria-pressed',enabled?'true':'false');
    canvas.style.display=enabled?'':'none';
    if(enabled&&!raf)raf=requestAnimationFrame(tick);}
  btn.addEventListener('click',function(){enabled=!enabled;try{localStorage.setItem(key,enabled?'on':'off');}catch(e){}sync();});
  addEventListener('resize',function(){resize();make();});
  document.addEventListener('visibilitychange',sync);
  new MutationObserver(sync).observe(document.body,{attributes:true,attributeFilter:['class']});
  resize();make();sync();
}
function initDark(){
  if(document.getElementById('portalHomeView')||document.getElementById('v3DarkBtn'))return;
  if(/mindmap\.html$/.test(location.pathname))return;
  var bar=document.createElement('div');bar.className='v3-subbar';
  bar.style.cssText='position:sticky;top:0;z-index:50;display:flex;gap:.5rem;align-items:center;justify-content:space-between;padding:.5rem .9rem;background:#f0fdf4;border-bottom:1px solid #bbf7d0;font-family:Vazirmatn,Tahoma,sans-serif';
  var inGames=/\/games\//.test(location.pathname);
  bar.innerHTML='<a href="'+(inGames?'../index.html':'index.html')+'" style="color:#15803d;font-weight:800;text-decoration:none;border:1px solid #bbf7d0;background:#fff;border-radius:999px;padding:.4rem 1rem">\u2192 \u0628\u0627\u0632\u06af\u0634\u062a \u0628\u0647 \u0635\u0641\u062d\u0647\u0654 \u0627\u0635\u0644\u06cc</a><button type="button" id="v3DarkBtn" style="font:inherit;font-weight:800;cursor:pointer;border:1px solid #bbf7d0;background:#fff;color:#15803d;border-radius:999px;padding:.4rem 1rem">\u263e \u062d\u0627\u0644\u062a \u062a\u06cc\u0631\u0647</button>';
  document.body.insertBefore(bar,document.body.firstChild);
  var k='v3_dark_virology',d=false;try{d=localStorage.getItem(k)==='1';}catch(e){}
  function ap(){document.documentElement.dataset.theme=d?'dark':'light';document.documentElement.style.filter=d?'invert(0.92) hue-rotate(180deg)':'none';var b=document.getElementById('v3DarkBtn');if(b)b.textContent=d?'\u2600 \u062d\u0627\u0644\u062a \u0631\u0648\u0634\u0646':'\u263e \u062d\u0627\u0644\u062a \u062a\u06cc\u0631\u0647';}
  ap();document.getElementById('v3DarkBtn').addEventListener('click',function(){d=!d;try{localStorage.setItem(k,d?'1':'0');}catch(e){}ap();});
}
function init(){injectModulePdf();injectBack();initSnow();initDark();
  new MutationObserver(function(){injectModulePdf();}).observe(document.body,{childList:true,subtree:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
