(() => {
'use strict';
const root=document.documentElement;
const themeButton=document.querySelector('.theme-toggle');
function themeLabel(){const dark=root.dataset.theme==='dark';themeButton.querySelector('.theme-text').textContent=dark?'Светлая':'Тёмная';themeButton.setAttribute('aria-label',dark?'Включить светлую тему':'Включить тёмную тему');document.querySelector('meta[name="theme-color"]').content=dark?'#101210':'#f4f6f0';}
themeLabel();themeButton.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('portfolio-theme',root.dataset.theme)}catch(e){}themeLabel()});
const menu=document.querySelector('#menu-toggle'),shade=document.querySelector('.menu-shade');
function setMenu(open){document.body.classList.toggle('menu-open',open);menu.setAttribute('aria-expanded',String(open));menu.setAttribute('aria-label',open?'Закрыть меню':'Открыть меню');shade.hidden=!open;}
menu.addEventListener('click',()=>setMenu(menu.getAttribute('aria-expanded')!=='true'));
shade.addEventListener('click',()=>setMenu(false));
document.addEventListener('keydown',e=>{if(e.key==='Escape')setMenu(false)});
document.querySelectorAll('.sidebar a').forEach(a=>a.addEventListener('click',()=>setMenu(false)));
let toastTimer;
function toast(message){const el=document.querySelector('#toast');el.textContent=message;el.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>el.classList.remove('show'),3000)}
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(b.dataset.copy);toast('Почта скопирована')}catch(e){toast('Почта: '+b.dataset.copy)}}));
document.querySelector('#print-resume')?.addEventListener('click',()=>window.print());
// Analytics are dormant until an actual owner-provided counter ID is configured.
const counter=window.PORTFOLIO_METRIKA_ID;
function track(name,params={}){if(counter&&typeof window.ym==='function')window.ym(counter,'reachGoal',name,params)}
document.querySelectorAll('[data-event]').forEach(el=>el.addEventListener('click',()=>track(el.dataset.event,{target:el.getAttribute('href')})));
const article=document.querySelector('.case-article');
if(article){
const progress=document.querySelector('.reading-progress span'),percent=document.querySelector('#read-percent'),sent=new Set();
function updateReading(){const start=article.offsetTop,end=start+article.offsetHeight-innerHeight;const value=Math.max(0,Math.min(100,(scrollY-start)/Math.max(1,end-start)*100));progress.style.width=value+'%';percent.textContent=Math.round(value)+'%';for(const threshold of [50,90]){if(value>=threshold&&!sent.has(threshold)){sent.add(threshold);track('case_read_'+threshold,{case:location.pathname})}}}
addEventListener('scroll',updateReading,{passive:true});addEventListener('resize',updateReading);updateReading();
const links=[...document.querySelectorAll('.toc nav a')];const sections=[...document.querySelectorAll('.case-article section[id]')];
let frame=false;function updateTOC(){let current=sections[0]?.id;for(const section of sections){if(section.getBoundingClientRect().top<=155)current=section.id;else break}links.forEach(a=>{const on=a.getAttribute('href')==='#'+current;a.classList.toggle('active',on);if(on)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});frame=false}
addEventListener('scroll',()=>{if(!frame){frame=true;requestAnimationFrame(updateTOC)}},{passive:true});updateTOC();track('case_open',{case:location.pathname});
}else if(location.pathname==='/'){
const sections=[['cases','cases'],['about','about'],['contact','contact']];
function updateNav(){let active='home';for(const [id,key] of sections){const el=document.getElementById(id);if(el&&el.getBoundingClientRect().top<innerHeight*.35)active=key}document.querySelectorAll('[data-nav]').forEach(a=>{const on=a.dataset.nav===active;a.classList.toggle('active',on);if(on)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')})}
addEventListener('scroll',updateNav,{passive:true});updateNav();
}

const documentCount=document.querySelector('#document-count');
if(documentCount){
 const formatHours=value=>new Intl.NumberFormat('ru-RU',{maximumFractionDigits:1}).format(value)+' ч.';
 const updateSavings=()=>{const count=Number(documentCount.value);document.querySelector('#count-value').textContent=String(count);document.querySelector('#hours-before').textContent=formatHours(count*20/60);document.querySelector('#hours-after').textContent=formatHours(count*2/60);document.querySelector('#hours-saved').textContent=formatHours(count*18/60)};
 documentCount.addEventListener('input',updateSavings);updateSavings();
}

})();
