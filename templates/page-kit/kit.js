// One filter for a table: the search text and the chosen threat level (L7) apply together.
function ciFilter(tb){if(!tb)return;const v=tb.closest('[data-view]')||document,inp=v.querySelector('.search input'),q=inp?inp.value.trim().toLowerCase():'',lv=v.querySelector('.risk>span[aria-pressed=true]'),w=lv?new RegExp(lv.dataset.th+' threat\\b'):null;
[...tb.tBodies[0].rows].forEach(r=>{r.hidden=(!!q&&!r.innerText.toLowerCase().includes(q))||(!!w&&!w.test(r.textContent))})}
// Page kit behaviour: the copy icon (K1) copies its block and shows the toast (O5): a table row as a whole, a facts row as its label and value.
document.addEventListener('click',e=>{const b=e.target.closest('.cp');if(!b)return;const d=b.closest('.facts>dd');let t;if(d){let l=d.previousElementSibling;while(l&&l.tagName!=='DT')l=l.previousElementSibling;t=((l?l.innerText.trim()+'\n':'')+d.innerText.trim()).trim()}else t=((b.parentElement.tagName==='TD'&&b.closest('tr'))||b.parentElement).innerText.trim();navigator.clipboard&&navigator.clipboard.writeText(t).catch(()=>{});let x=document.querySelector('.toastfx');if(!x){x=document.createElement('div');x.className='toast toastfx';x.style.cssText='position:fixed;bottom:24px;left:50%;transform:translateX(-50%);z-index:99';document.body.appendChild(x)}x.textContent='Copied';x.style.display='block';clearTimeout(x._t);x._t=setTimeout(()=>x.style.display='none',2000)});
// Views: a page holds several views (home, each edition, each profile); the address #id shows one.
(function(){
  const views=[...document.querySelectorAll('[data-view]')];
  function show(){
    if(!views.length)return;
    const id=decodeURIComponent(location.hash.slice(1)),prev=views.find(x=>!x.hidden);
    const v=views.find(x=>x.dataset.view===id)||views.find(x=>x.hasAttribute('data-default'))||views[0];
    views.forEach(x=>x.hidden=(x!==v));
    if(!id||!views.some(x=>x.dataset.view===id)){const all=id?[...document.querySelectorAll('[id="'+CSS.escape(id)+'"]')]:[];const t=all.find(x=>prev&&x.closest('[data-view]')===prev)||all[0];if(t){const host=t.closest('[data-view]');if(host){views.forEach(x=>x.hidden=(x!==host));t.scrollIntoView();return}}}
    window.scrollTo(0,0);
  }
  window.addEventListener('hashchange',show);show();
})();
// Side rail (F3): a click scrolls to its section; the section in view is marked.
document.addEventListener('click',e=>{const a=e.target.closest('.rail a[data-to]');if(!a)return;e.preventDefault();const v=a.closest('[data-view]'),q='[id="'+CSS.escape(a.dataset.to)+'"]';const t=(v&&v.querySelector(q))||document.querySelector(q);if(t)t.scrollIntoView({behavior:'smooth'})});
(function(){
  const io=new IntersectionObserver(es=>{es.forEach(en=>{if(!en.isIntersecting)return;const v=en.target.closest('[data-view]');(v||document).querySelectorAll('.rail a[data-to]').forEach(a=>a.classList.toggle('on',a.dataset.to===en.target.id))})},{rootMargin:'-20% 0px -70% 0px'});
  document.querySelectorAll('.sec[id]').forEach(s=>io.observe(s));
  document.querySelectorAll('.rail').forEach(r=>{const f=r.querySelector('a[data-to]');if(f&&!r.querySelector('a.on'))f.classList.add('on')});
})();
// Header action (F1): copy link copies the address of the open view. Sharing and exporting the page are Claude's own (the ••• menu by the page name).
function kitToast(w){let x=document.querySelector('.toastfx');if(!x){x=document.createElement('div');x.className='toast toastfx';x.style.cssText='position:fixed;bottom:24px;left:50%;transform:translateX(-50%);z-index:99';document.body.appendChild(x)}x.textContent=w;x.style.display='block';clearTimeout(x._t);x._t=setTimeout(()=>x.style.display='none',2000)}
// The page's own address sits in data-address once the first run has written it (read-layer-adapters.md). Until then Copy link is hidden,
// as is a header link still holding a "[... page address]" placeholder, so the page never shares a wrong address.
(function(){const ph=/\[[^\]]*page address\]/i;document.querySelectorAll('.hdr a[href]').forEach(a=>{if(ph.test(a.getAttribute('href')))a.hidden=true});const p=document.querySelector('[data-address]'),ad=p?p.getAttribute('data-address'):'';if(!ad||ph.test(ad))document.querySelectorAll('[data-act="link"]').forEach(b=>{b.hidden=true})})();
// A link in the content (outside .hdr) whose address still holds a "[... page address]" placeholder becomes plain text when the page opens.
// It keeps its words and its class, so a name reads as before but never leads a reader to a dead link.
(function(){const ph=/\[[^\]]*page address\]/i;document.querySelectorAll('a[href]').forEach(a=>{if(a.closest('.hdr')||!ph.test(a.getAttribute('href')))return;const t=document.createElement('span');if(a.className)t.className=a.className;t.textContent=a.textContent;a.replaceWith(t)})})();
// A link in the content to a view this page does not hold, such as a competitor whose profile is not on the profiles page yet,
// becomes plain text when the page opens (read-layer-adapters.md, Claude Artifact, profiles on a new page). It keeps its words and
// its class. A link to a view or to any element id on the page stays, and so do "#" and links outside the page.
(function(){const has=id=>document.querySelector('[data-view="'+CSS.escape(id)+'"]')||document.getElementById(id);document.querySelectorAll('a[href^="#"]').forEach(a=>{if(a.closest('.hdr'))return;let id=a.getAttribute('href').slice(1);try{id=decodeURIComponent(id)}catch(e){}if(!id||has(id))return;const t=document.createElement('span');if(a.className)t.className=a.className;t.textContent=a.textContent;a.replaceWith(t)})})();
function kitHref(){const p=document.querySelector('[data-address]'),a=p?p.dataset.address:'';return a&&!a.startsWith('[')?a+location.hash:location.href}
document.addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b)return;const act=b.dataset.act;
  if(act==='link'){navigator.clipboard&&navigator.clipboard.writeText(kitHref()).catch(()=>{});kitToast('Link copied')}
});
// Tables (L1): a click on a labelled header sorts by it (again reverses); cells carry data-v for the sort value.
document.addEventListener('click',e=>{const th=e.target.closest('.tb thead th[data-sort]');if(!th)return;const tb=th.closest('table'),i=[...th.parentNode.children].indexOf(th),body=tb.tBodies[0];
  const up=th.classList.contains('srt')?!th.classList.contains('up'):th.dataset.sort==='asc';
  tb.querySelectorAll('thead th').forEach(x=>x.classList.remove('srt','up'));th.classList.add('srt');if(up)th.classList.add('up');
  const v=r=>{const c=r.children[i];const d=c.dataset.v!==undefined?c.dataset.v:c.innerText.trim();return isNaN(d)||d===''?d.toLowerCase():+d};
  [...body.rows].sort((a,b)=>{const x=v(a),y=v(b);return (x>y?1:x<y?-1:0)*(up?1:-1)}).forEach(r=>body.appendChild(r))});
// Search field (K3): filters the rows of the table that follows it.
document.addEventListener('input',e=>{const f=e.target.closest('.search input');if(!f)return;const tb=f.closest('.search').parentNode.querySelector('table.tb');if(!tb)return;const q=f.value.toLowerCase();ciFilter(tb)});

(function(){const sel='.rail a[data-to],.tb thead th[data-sort],[data-act]';const prep=()=>{document.querySelectorAll('.tip[tabindex]').forEach(t=>{if(t.querySelector('a[href]'))t.removeAttribute('tabindex')});document.querySelectorAll(sel).forEach(el=>{if(!el.hasAttribute('tabindex'))el.tabIndex=0;if(!el.hasAttribute('role')&&el.tagName!=='A')el.setAttribute('role','button')})};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',prep);else prep();
document.addEventListener('keydown',e=>{if(e.key!=='Enter'&&e.key!==' ')return;const el=e.target.closest(sel);if(!el||el.tagName==='INPUT')return;e.preventDefault();el.click()});})();

document.addEventListener('click',e=>{const tr=e.target.closest('.tb.hub tbody tr,.tb.sty tbody tr');if(!tr||e.target.closest('a,.tip,button'))return;const a=tr.querySelector('a.cn');if(a)a.click()});

(function(){const f=()=>{document.querySelectorAll('[title][role=button],[data-act][title]').forEach(el=>{if(!el.getAttribute('aria-label'))el.setAttribute('aria-label',el.title)})};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',f);else f();
document.addEventListener('click',e=>{const th=e.target.closest('.tb thead th[data-sort]');if(!th)return;setTimeout(()=>{th.parentNode.querySelectorAll('th').forEach(x=>x.removeAttribute('aria-sort'));th.setAttribute('aria-sort',th.classList.contains('up')?'ascending':'descending')},0)});})();
// L7 Threat summary: a threat level filters the table below it; a second press clears the filter.
(function(){const prep=()=>document.querySelectorAll('.risk>span[data-th]').forEach(el=>{el.tabIndex=0;el.setAttribute('role','button');el.setAttribute('aria-pressed','false')});
const go=el=>{const p=el.parentElement,on=el.getAttribute('aria-pressed')!=='true';p.querySelectorAll('span[data-th]').forEach(x=>x.setAttribute('aria-pressed','false'));if(on)el.setAttribute('aria-pressed','true');p.classList.toggle('f',on);
const v=el.closest('[data-view]')||document,tb=v.querySelector('.tb tbody');if(!tb)return;ciFilter(tb.closest('table'))};
document.addEventListener('click',e=>{const el=e.target.closest('.risk>span[data-th]');if(el)go(el)});
document.addEventListener('keydown',e=>{const el=e.target.closest&&e.target.closest('.risk>span[data-th]');if(el&&(e.key==='Enter'||e.key===' ')){e.preventDefault();go(el)}});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',prep);else prep()})();
// O1 placement: a tooltip never leaves the screen; it slides back inside by the overflow.
(function(){const fit=t=>{const p=t.querySelector(':scope>.pop');if(!p)return;p.style.left='';p.style.right='';const r=p.getBoundingClientRect(),W=document.documentElement.clientWidth;let dx=0;if(r.right>W-8)dx=W-8-r.right;if(r.left+dx<8)dx=8-r.left;if(dx){p.style.left=Math.round(p.offsetLeft+dx)+'px';p.style.right='auto'}};
document.addEventListener('mouseover',e=>{const t=e.target.closest&&e.target.closest('.tip');if(t)fit(t)});document.addEventListener('focusin',e=>{const t=e.target.closest&&e.target.closest('.tip');if(t)fit(t)})})();
// Story name (meta line): when cut by its ellipsis, the full name shows in the one tooltip style.
(function(){let f=null;const hide=()=>{if(f){f.remove();f=null}};const show=el=>{hide();if(el.scrollWidth<=el.clientWidth)return;f=document.createElement('span');f.className='pop';f.textContent=el.dataset.full;f.style.cssText='display:block;position:fixed;z-index:50';document.body.appendChild(f);const r=el.getBoundingClientRect(),W=document.documentElement.clientWidth,fr=f.getBoundingClientRect();f.style.top=(r.bottom+8)+'px';f.style.left=Math.max(8,Math.min(r.left,W-8-fr.width))+'px'};
document.addEventListener('mouseover',e=>{const el=e.target.closest&&e.target.closest('.sn[data-full]');if(el)show(el);else if(f&&!(e.target.closest&&e.target.closest('.sn')))hide()});document.addEventListener('focusin',e=>{const el=e.target.closest&&e.target.closest('.sn[data-full]');if(el)show(el);else hide()});const tab=()=>document.querySelectorAll('.sn[data-full]').forEach(el=>{if(el.offsetParent&&el.scrollWidth>el.clientWidth){el.tabIndex=0;el.setAttribute('aria-label',el.dataset.full)}else el.removeAttribute('tabindex')});addEventListener('load',tab);addEventListener('resize',tab);addEventListener('hashchange',()=>setTimeout(tab,50));addEventListener('scroll',()=>{const a=document.activeElement;if(!(a&&a.matches&&a.matches('.sn')))hide()},{passive:true})})();
// F3 at the top of a page: the first section is the one in view.
let ciRT;addEventListener('scroll',()=>{clearTimeout(ciRT);ciRT=setTimeout(()=>{if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)document.querySelectorAll('[data-view]:not([hidden]) .rail,.page>.ed .rail').forEach(r=>{const a=r.querySelectorAll('a[data-to]');a.forEach((x,i)=>x.classList.toggle('on',i===a.length-1))});else if(scrollY<40)document.querySelectorAll('[data-view]:not([hidden]) .rail,.page>.ed .rail').forEach(r=>{const a=r.querySelectorAll('a[data-to]');a.forEach((x,i)=>x.classList.toggle('on',i===0))})},120)},{passive:true});
// Output home (H1, H2), footer (F4) and the Latest edition link: built when the page opens from each edition view's own run data
// (data-kind, data-published, data-by, data-version), so a run adds an edition with one insertion and never edits the home or a footer.
(function(){
  const box=document.getElementById('editions');if(!box)return;
  const eds=[...box.querySelectorAll(':scope>[data-view]')].sort((a,b)=>(b.dataset.published||'').localeCompare(a.dataset.published||''));
  if(!eds.length)return;
  const M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  const day=s=>{const p=s.split('-');return new Date(Date.UTC(+p[0],+p[1]-1,+(p[2]||1)))};
  const short=s=>{if(!s)return '';const d=day(s);return d.getUTCDate()+' '+M[d.getUTCMonth()]};
  const week=s=>{if(!s)return '';const d=day(s),t=new Date(d);t.setUTCDate(d.getUTCDate()+3-(d.getUTCDay()+6)%7);const y=new Date(Date.UTC(t.getUTCFullYear(),0,4));return 'W'+(1+Math.round(((t-y)/864e5-3+(y.getUTCDay()+6)%7)/7))};
  const icon=(n,c)=>'<svg class="ic'+(c?' '+c:'')+'"><use href="#i-'+n+'"/></svg>';
  const html=(v,sel)=>{const e=v.querySelector(sel);return e?e.innerHTML:''};
  const picks=v=>[...v.querySelectorAll('.rail a.pick')].map(a=>{const d=a.querySelector('.dot');return {c:d?[...d.classList].find(x=>x!=='dot')||'l':'l',h:a.innerHTML}});
  const key=v=>v.dataset.view;
  // H1: the latest edition card.
  const home=document.querySelector('[data-view][data-default] [data-home]');
  if(home){
    const v=eds[0];
    let h='<div class="card"><p class="eyebrow"><span class="ink">Latest edition</span>'+(v.dataset.published?'<span class="vr"></span>'+short(v.dataset.published)+'<span class="vr"></span>'+week(v.dataset.published):'')+'</p><p class="t32">'+html(v,'.t52')+'</p><p>'+html(v,'.lede0')+'</p>';
    picks(v).forEach(p=>{h+='<div class="lr"><span>'+p.h+'</span></div>'});
    h+='<p class="more r"><a href="#'+key(v)+'" style="text-decoration:none">Read the edition'+icon('arrow','sm')+'</a></p></div>';
    // H2: every earlier edition, weekly, flash and monthly together, newest first.
    if(eds.length>1){
      const rows=eds.slice(1).map(e=>{const n={};picks(e).forEach(p=>{n[p.c]=(n[p.c]||0)+1});
        const lab=[['h','High'],['m','Moderate'],['l','Low']].filter(x=>n[x[0]]).map(x=>'<span class="k"><i class="dot '+x[0]+'"></i>'+x[1]+' threat'+(n[x[0]]>1?' <span class="n">×'+n[x[0]]+'</span>':'')+'</span>').join('');
        return '<a class="er" href="#'+key(e)+'"><span class="when"><b>'+short(e.dataset.published)+'</b><span>'+week(e.dataset.published)+'</span></span><h3>'+html(e,'.t52')+icon('arrow','sm')+'</h3><span class="rk"><span class="rkl">'+lab+'</span></span></a>'}).join('');
      h+='<section class="sec" id="earlier"><p class="eyebrow">Earlier editions</p><div class="eds">'+rows+'</div></section>';
    }
    home.innerHTML=h;
  }
  // F4: who ran it and the version, from the edition the view shows; the home shows the latest edition's.
  document.querySelectorAll('footer[data-foot]').forEach(f=>{
    const v=f.closest('#editions>[data-view]')||eds[0],by=v.dataset.by,ver=v.dataset.version;
    f.innerHTML=(by?'<p>'+icon('ok')+'By '+by+'</p>':'')+'<p class="cr"><span>Made with Competitive Intelligence'+(ver?' '+ver:'')+', an open source system</span><span class="lk"><a href="https://github.com/chagoz/competitive-intelligence/blob/main/LICENSE" target="_blank" rel="noopener">License</a><span class="vr"></span><a href="https://github.com/chagoz/competitive-intelligence" target="_blank" rel="noopener">See it on GitHub</a></span></p>';
  });
  // F1: the Latest edition link opens the newest edition.
  document.querySelectorAll('a[data-latest]').forEach(a=>{a.setAttribute('href','#'+key(eds[0]))});
})();
// K1 at open: the copy icon on the blocks whose stored markup does not carry it (follow-up rows, watch list rows, ledes outside
// the home and hub views, facts rows, body rows of content tables). The stored markup stays as it is, so a page published with
// an older kit shows none. Navigation rows (H2 edition rows, L1 hub rows, L3 stories rows) and a block that holds one get none.
// A content table gets its icons the first time it shows, and only when it still fits its box with the icon's room (.cpr):
// a table that scrolls sideways, such as an old wide table, gets none, so no icon sits off screen or adds sideways scroll.
(function(){const CP='<button class="cp" aria-label="Copy"><svg><use href="#i-copy"/></svg></button>';
const table=el=>{let t=el;while(t&&t.tagName!=='TABLE')t=t.parentElement;return t};
const fits=t=>{t.classList.add('cpr');const p=t.parentElement,s=getComputedStyle(p),w=p.clientWidth-parseFloat(s.paddingLeft)-parseFloat(s.paddingRight);const ok=t.scrollWidth<=t.clientWidth+1&&t.getBoundingClientRect().width<=w+1;if(!ok)t.classList.remove('cpr');return ok};
const rows=new Map(),ro=window.ResizeObserver?new ResizeObserver(es=>es.forEach(e=>{const t=e.target;if(!t.offsetWidth)return;ro.unobserve(t);if(fits(t))rows.get(t).forEach(c=>c.insertAdjacentHTML('beforeend',CP))})):null;
const add=()=>{document.querySelectorAll('.fr,.wr,[data-view]:not([data-default]) .lede0,.facts>dd,.tb:not(.hub,.sty) tbody td:last-child').forEach(el=>{if(el.closest('.hub,.sty,.pop'))return;if(el.querySelector(':scope>.cp'))return;if(el.tagName==='DD'&&(el.previousElementSibling||{}).tagName!=='DT')return;if(el.tagName==='TD'){const t=table(el);if(!ro||!t)return;if(!rows.has(t)){rows.set(t,[]);ro.observe(t)}rows.get(t).push(el);return}el.insertAdjacentHTML('beforeend',CP)})};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',add);else add()})();
// K2 Show all: under a long list (a story's signals, 9 or more), the latest 8 show and Show all opens the rest in place.
// The control is a .more with no link in it, right after its list or table; a click, Enter or Space opens every item.
(function(){const K=8;const items=m=>{let t=m.previousElementSibling;if(!t)return [];if(t.tagName!=='TABLE'){const tb=t.querySelector('table');if(tb)t=tb}return t.tagName==='TABLE'?(t.tBodies[0]?[...t.tBodies[0].rows]:[]):[...t.children]};
const ctl=()=>[...document.querySelectorAll('.more')].filter(m=>!m.querySelector('a[href]')&&!m.closest('.pop'));
const prep=()=>ctl().forEach(m=>{const it=items(m);if(!it.length)return;if(it.length<=K){m.hidden=true;return}it.slice(K).forEach(x=>{x.hidden=true;x.setAttribute('data-more','')});m.tabIndex=0;m.setAttribute('role','button');m.setAttribute('aria-expanded','false')});
const open=m=>{items(m).forEach(x=>{if(x.hasAttribute('data-more')){x.hidden=false;x.removeAttribute('data-more')}});m.setAttribute('aria-expanded','true');m.hidden=true};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',prep);else prep();
document.addEventListener('click',e=>{const m=e.target.closest('.more');if(m&&ctl().includes(m))open(m)});
document.addEventListener('keydown',e=>{if(e.key!=='Enter'&&e.key!==' ')return;const m=e.target.closest('.more');if(!m||!ctl().includes(m))return;e.preventDefault();open(m)});})();
