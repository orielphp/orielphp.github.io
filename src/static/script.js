{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const still=matchMedia('(prefers-reduced-motion: reduce)');
const EASE='cubic-bezier(.3,1.2,.4,1)',IN='cubic-bezier(.6,0,.9,.6)',OUT='cubic-bezier(.2,.7,.3,1)';

/* Menu */
const burger=$('#burger'),menu=$('#menu');
const openMenu=o=>{menu.classList.toggle('open',o);burger.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''};
burger.onclick=()=>openMenu(!menu.classList.contains('open'));
menu.onclick=e=>{if(e.target.closest('a'))openMenu(false)};
addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.classList.contains('open')){openMenu(false);burger.focus()}});
matchMedia('(min-width:1021px)').onchange=()=>openMenu(false);

/* Idle motion pauses off screen. */
const watch=new IntersectionObserver(es=>es.forEach(e=>{e.target.classList.toggle('still',!e.isIntersecting);e.target.live=e.isIntersecting;e.target.onlive?.()}));
$$('section').forEach(s=>watch.observe(s));

/* Water. A beaver and its log rise and dive apart: he breaks the surface nose first and shoves the log up after him, and
   goes down head first, pulling the log under before his tail. All lengths are % of the thing that moves, so it holds at every size.
   Each call returns the animations it started, his, the log's and the sprig's first. `deep` makes the front water solid, so nothing shows under the surface line. */
const sway='cubic-bezier(.4,0,.6,1)';
function splash(raft,at,delay,size=1){
  const dip=raft.parentElement,land=dip.parentElement,k=dip.offsetWidth/1440,w=parseFloat(getComputedStyle($('.bv',raft)).width)*.85*size,b=land.getBoundingClientRect().left;
  const o={fill:'both'},draw=(into,body)=>{
    const s=document.createElementNS('http://www.w3.org/2000/svg','svg');
    s.setAttribute('class','splash');s.setAttribute('viewBox','-70 -30 140 60');s.setAttribute('aria-hidden',true);s.innerHTML=body;
    Object.assign(s.style,{left:at-into.getBoundingClientRect().left+'px',top:20*k+'px',width:w+'px'});into.prepend(s);return s};
  /* rings lie on the front water; drops fly behind him and fall back under the surface */
  const rings=draw(land,'<path d="M-60 0Q0 18 60 0"/>'.repeat(2)),drops=draw(dip,[-38,-22,22,38].map(x=>`<path class="dr" d="M${x} -9q8 9 0 13q-8-4 0-13Z"/>`).join(''));
  const all=[...[...rings.children].map((e,n)=>e.animate([{transform:'scale(.25,.6)',opacity:0},{opacity:1,offset:.15},{transform:`scale(${1.35-n*.4},1)`,opacity:0}],{...o,duration:820,delay:delay+n*130,easing:OUT})),
    ...[...drops.children].map((e,n)=>e.animate([{transform:'translate(0,30px) scale(.5)',opacity:0,easing:'ease-out'},{opacity:1,offset:.06,easing:'ease-out'},{transform:`translate(${[-20,-6,8,18][n]}px,${[-24,-46,-38,-20][n]}px)`,opacity:1,offset:.45,easing:'ease-in'},{transform:`translate(${[-34,-11,14,31][n]}px,34px) scale(.8)`,opacity:0}],{...o,delay,duration:660}))];
  Promise.allSettled(all.map(a=>a.finished)).then(()=>{rings.remove();drops.remove()});
  return all;
}
const parts=raft=>{const bv=$('.bv',raft),log=$('.log',raft),l=raft.getBoundingClientRect().left,w=parseFloat(getComputedStyle(bv).width);return{bv,log,w,nose:l+w*.72,mid:l+w+log.offsetWidth*.45}};
function rise(raft){
  const {bv,log,w,nose,mid}=parts(raft),o={duration:1350,fill:'both',easing:'linear'};
  return[bv.animate([{transform:'translate(-14%,135%) rotate(-40deg)',easing:'cubic-bezier(.2,.6,.4,1)'},{transform:'translate(-3%,-10%) rotate(-17deg)',offset:.42,easing:sway},{transform:'translate(0,8%) rotate(4deg)',offset:.68,easing:sway},{transform:'translate(0,-3%) rotate(-1deg)',offset:.86,easing:sway},{transform:'none'}],o),
    log.animate([{transform:'translateY(260%) rotate(9deg)',easing:'cubic-bezier(.2,.6,.4,1)'},{transform:'translateY(-9%) rotate(2.2deg)',offset:.45,easing:sway},{transform:'translateY(8%) rotate(-1.2deg)',offset:.7,easing:sway},{transform:'translateY(-4%)',offset:.87,easing:sway},{transform:'none'}],{...o,delay:150}),
    log.animate([{scale:0},{scale:1}],{pseudoElement:'::after',duration:300,delay:620,fill:'both',easing:'ease-out'}),
    ...splash(raft,nose,90),...splash(raft,mid,320,.8)];
}
function dive(raft){
  const {bv,log,nose,mid}=parts(raft),o={fill:'both',easing:'linear'};
  return[bv.animate([{transform:'none',easing:sway},{transform:'translate(-2%,-14%) rotate(-9deg)',offset:.24,easing:'cubic-bezier(.5,0,.8,.6)'},{transform:'translate(9%,24%) rotate(44deg)',offset:.62,easing:'linear'},{transform:'translate(20%,190%) rotate(66deg)'}],{...o,duration:960}),
    log.animate([{transform:'none',easing:sway},{transform:'translateY(-5%) rotate(1deg)',offset:.3,easing:'cubic-bezier(.5,0,.9,.7)'},{transform:'translateY(280%) rotate(-9deg)'}],{...o,duration:700}),
    log.animate([{scale:1},{scale:0}],{pseudoElement:'::after',duration:140,delay:380,fill:'both',easing:'ease-in'}),
    ...splash(raft,mid,430,.8),...splash(raft,nose,470)];
}

/* Hero. The beaver thumps its tail and shakes a card loose, dives for the log that makes it, comes up behind the
   dashboard with the finished card, drops it in the gap and slaps it flat. Then the next card. It loops until paused. */
const ico=n=>`<svg class="ico" aria-hidden="true"><use href="#${n}"/></svg>`;
const hero=$('.hero'),build=$('#build'),raft=$('#raft'),pond=raft.closest('.land'),behind=$('#behind'),lean=$('.bv',behind),ghost=$('#ghost'),hold=$('#hold'),rig=$('#rig'),lid=$('#lid'),sitter=$('#sitter'),tl=$('.tl',sitter),dash=$('#dash'),play=$('#play');
const slots=$$('.slot',dash),lines=["Stat::make('Projects', 12)","Stat::make('Tasks done', 7)","Stat::make('Budget', $budget)"];
const active=new Set();let paused=false;
const halted=()=>paused||!hero.live||document.hidden;
const sync=()=>active.forEach(a=>halted()?a.pause():a.play());
async function move(els,frames,duration,easing=EASE){
  await Promise.all([].concat(els).map(async el=>{
    const a=el.animate(frames,{duration,easing,fill:'forwards'});active.add(a);if(halted())a.pause();
    await a.finished;active.delete(a);a.commitStyles();a.cancel();
  }));
}
/* The same, for the water moves: hold what they end on until `then` has run. */
async function water(all,then){
  all.forEach(a=>{active.add(a);if(halted())a.pause()});
  await Promise.all(all.map(a=>a.finished));then?.();all.forEach(a=>{active.delete(a);a.cancel()});
}
const rest=ms=>move(build,[{opacity:1},{opacity:1}],ms);
const y=v=>({transform:`translateY(${v}px)`}),rot=v=>({transform:`rotate(${v}deg)`});
const set=(els,o)=>[].concat(els).forEach(e=>Object.assign(e.style,o));
const px=(e,p)=>parseFloat(getComputedStyle(e)[p]);
/* Arms only turn about the shoulder. 0 hangs straight down, positive is outwards. Their length never changes. */
const arms=$$('.arm',rig),bent=(el,v)=>({rotate:v*(el.classList.contains('r')?-1:1)+'rad'});
const swing=(vs,ms,ease)=>Promise.all(arms.map(el=>move(el,vs.map(v=>bent(el,v)),ms,ease)));
/* Centre the act on slot i. Over the first one the beaver sits on the right and faces the other way. */
let at=1;
function place(i){
  at=i;const w=slots[i].offsetWidth,cx=slots[i].getBoundingClientRect().left-build.getBoundingClientRect().left+w/2,s=sitter.offsetWidth,turn=slots.findIndex(e=>e.offsetWidth)===i;
  build.style.setProperty('--cx',cx+'px');build.style.setProperty('--pw',w+'px');
  set(sitter,{left:cx-s*(turn?.27:.73)+'px',scale:turn?'-1 1':''});
}
async function run(i){
  const piece=slots[i].firstElementChild;
  /* thump: the next card comes loose and falls off */
  await move(tl,[rot(0),rot(-34)],260,'ease-out');await move(tl,[rot(-34),rot(3),rot(0)],170,'ease-in');
  move(dash,[y(0),y(4),y(0)],200,'ease-out');set(piece,{zIndex:2,boxShadow:'0 18px 36px -12px rgb(46 27 18/.35)'});
  await move(piece,[{transform:'none',opacity:1},{transform:'translateY(-12px) rotate(-3deg)',opacity:1,offset:.3},{transform:'translateY(40px) rotate(5deg)',opacity:1,offset:.6},{transform:'translateY(210px) rotate(16deg)',opacity:0}],760,'ease-in');
  await rest(260);
  /* after it */
  lid.classList.add('shut');
  pond.classList.add('deep');const gone=move(sitter,[y(0),y(-10),y(260)],520,'ease-in').then(()=>set(sitter,{visibility:'hidden'}));
  await rest(444);
  /* its line arrives on the water */
  $('#raftlog').textContent=lines[i];set(raft,{visibility:'visible'});
  const push=move(raft,[{transform:'translateX(var(--trip))'},{transform:'none'}],2700,'cubic-bezier(.5,.05,.4,1)');
  await Promise.all([gone,water(rise(raft))]);pond.classList.remove('deep');await push;
  await rest(650);
  pond.classList.add('deep');const down=water(dive(raft),()=>set(raft,{visibility:'hidden'}));
  await rest(656);
  /* up behind the dashboard, card in hand */
  place(i);ghost.innerHTML=piece.innerHTML;set([piece,rig,ghost],{transform:'none'});
  const up=piece.getBoundingClientRect().top-ghost.getBoundingClientRect().top;
  const air=(d,r=-1.5)=>({transform:`translateY(${d}px) rotate(${r}deg)`});
  const side=slots[i].offsetWidth/2-px(lean,'width')*.17,grip=46,out=Math.atan2(side,grip);
  hold.classList.add('shut');set([behind,rig],y(340));set(ghost,{visibility:''});arms.forEach(el=>set(el,{height:Math.hypot(side,grip)+16+'px',...bent(el,out)}));
  set([behind,hold],{visibility:'visible'});
  await Promise.all([down,move([behind,rig],[y(340),y(0)],800)]);pond.classList.remove('deep');await rest(420);
  /* let go: the paws open and the card falls into its gap, bounces once and lies a little proud of it */
  hold.classList.remove('shut');
  const open=swing([out,out+.12],130,'ease-out').then(()=>swing([out+.12,.44,.5],620,'ease-in-out'));
  await move(ghost,[air(0,0),air(up-9)],430,'cubic-bezier(.45,0,.9,.55)');
  move(dash,[y(0),y(3),y(0)],160,'ease-out');
  await move(ghost,[air(up-9),air(up-20,.6),air(up-9)],240,'ease-in-out');
  set(piece,{opacity:1,...air(-9)});set(ghost,{visibility:'hidden'});
  await open;hold.classList.add('shut');await rest(120);
  const sunk=move([behind,rig],[y(0),y(340)],420,IN).then(()=>set([behind,hold],{visibility:'hidden'}));await rest(376);
  /* hop up, slap, slap */
  set(tl,rot(-58));set(sitter,{visibility:'visible'});await Promise.all([sunk,move(sitter,[y(240),y(-14),y(0)],620,OUT)]);
  lid.classList.remove('shut');
  for(const last of [0,1]){
    await move(tl,[rot(-58),rot(-70)],240,'ease-out');
    await move(tl,[rot(-70),rot(60)],130,'ease-in');
    move(dash,[y(0),y(4),y(0)],200,'ease-out');
    await move(piece,last?[air(-4),y(2),y(0)]:[air(-9),air(-1),air(-4)],150,'ease-out');
    if(last)set(piece,{boxShadow:'',zIndex:''});
    await rest(last?160:90);
    await move(tl,[rot(60),rot(last?0:-58)],last?420:260,'ease-out');
  }
}
place(at);
/* a resize between acts re-centres the beaver; during one, the next act does */
let acting=false;addEventListener('resize',()=>{if(!acting)place(at)});
(async()=>{
  await rest(1400);
  for(let i=at;!still.matches;i=(i+1)%3){
    if(!slots[i].offsetWidth)continue;
    acting=true;await run(i);acting=false;await rest(2600);
  }
})();
hero.onlive=sync;document.addEventListener('visibilitychange',sync);
play.onclick=()=>{paused=!paused;play.textContent=paused?'Play':'Pause';play.setAttribute('aria-label',play.textContent+' the animation');hero.classList.toggle('still',paused);sync()};

/* How it works. The picked line crosses the water and wets what it becomes. */
const keys=['name','status','budget','rows'],three=$('#three'),tug=$('#tug'),pool=tug.closest('.land'),how=$('.how');
const notes={rows:'query() runs on your server. Only the current page of records reaches the browser.',name:'label() names the column. sortable() lets people sort by it.',status:'One badge() call becomes one flag in the JSON and a badge in every row.',budget:"money('USD') formats the number on your server, so the browser only has to show it."};
let k='name',held=false,trip=0,busy=null,swim=null;
/* One rise or dive at a time; a new pick waits for it. */
const surf=all=>busy=Promise.all(all.slice(0,3).map(a=>a.finished)).then(()=>{busy=null;return all.slice(0,3)});
const wet=(sel,n)=>$$(sel,three).forEach(e=>e.classList.toggle('on',e.dataset.k===n||n==='rows'&&e.tagName==='TD'));
async function pick(n,go=true){
  k=n;const t=++trip;
  $$('.src button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===n));
  const label=()=>{$('#tuglog').textContent=k==='rows'?'"rows": [ … ]':`"key": "${k}"`};
  const land=()=>{wet('.pick [data-k]',n);$('#note').textContent=notes[n]};
  if(!go||still.matches){label();wet('.json [data-k]',n);return land()}
  wet('.json [data-k]','');wet('.pick [data-k]','');
  setTimeout(()=>{if(t===trip)wet('.json [data-k]',n)},500);
  /* down where he is with the last line, up on the left with this one, and across */
  while(busy)await busy;
  if(t!==trip)return;
  if(tug.dataset.k!==n)await ferry(label);
  await swim?.finished.catch(()=>{});if(t===trip){land();tug.dataset.k=''}
}
async function ferry(label){
  pool.classList.add('deep');if(swim){swim.commitStyles();swim.cancel()}
  const down=await surf(dive(tug));
  label();tug.dataset.k=k;tug.style.transform='';swim=tug.animate([{transform:'translateX(var(--trip))'},{transform:'none'}],{duration:1900,easing:'cubic-bezier(.5,.05,.4,1)'});
  down.forEach(a=>a.cancel());surf(rise(tug)).then(up=>{up.forEach(a=>a.cancel());pool.classList.remove('deep')});
}
$$('.src button').forEach(b=>b.onclick=()=>{held=true;$('#note').setAttribute('aria-live','polite');pick(b.dataset.k)});
pick('name',false);
let auto=0;
setInterval(()=>{if(three.live&&!held&&!still.matches&&!document.hidden&&auto<4&&!how.contains(document.activeElement)){auto++;pick(keys[(keys.indexOf(k)+1)%4])}},4600);
watch.observe(three);

/* Table replica */
const people=[['Hedy Lamarr','admin','Jan 9, 2026'],['Olive Owner','admin','Nov 13, 2025'],['Ada Lovelace','admin','Feb 6, 2026'],['Alan Turing','member','Aug 28, 2026'],['Macey Walter','member','Apr 15, 2026'],['Grace Hopper','admin','May 3, 2026']];
const roles=$$('#fpop input'),q=$('#q'),pop=$('#fpop'),fbtn=$('#fbtn');
function users(){
  const on=roles.filter(r=>r.checked).map(r=>r.value),s=q.value.trim().toLowerCase();
  const list=people.filter(p=>(!on.length||on.includes(p[1]))&&p[0].toLowerCase().includes(s));
  const shown=Math.min(list.length,4);$('#total').textContent=shown?`Showing 1 to ${shown} of ${list.length} results`:'0 results';
  $('#users').innerHTML=list.length?list.slice(0,4).map(p=>`<tr><td>${p[0]}</td><td><span class="badge">${p[1]}</span></td><td>${p[2]}</td></tr>`).join(''):'<tr><td colspan="3" class="muted">No records match</td></tr>';
  $('#fcount').hidden=!on.length;
  $('#chips').innerHTML=on.length?`<span class="chip">Role: ${on.map(r=>r[0].toUpperCase()+r.slice(1)).join(', ')} ${ico('i-x')}</span><button type="button">Clear filters</button>`:'<span class="muted">Showing everyone</span>';
  const c=$('#chips button');if(c)c.onclick=()=>{roles.forEach(r=>r.checked=false);users();fbtn.focus()};
}
const show=v=>{pop.hidden=!v;fbtn.setAttribute('aria-expanded',v)};
fbtn.onclick=()=>show(pop.hidden);
document.addEventListener('click',e=>{if(!e.target.closest('.filter'))show(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!pop.hidden){show(false);fbtn.focus()}});
roles.forEach(r=>r.onchange=users);q.oninput=users;users();

/* Form replica */
const form=$('#contact'),mail=$('#c-email'),err=$('#c-err'),sent=$('#sent');
const check=m=>{err.textContent=m;err.hidden=!m;mail.closest('.field').classList.toggle('bad',!!m);mail.setAttribute('aria-invalid',!!m)};
mail.setAttribute('aria-invalid',true);
mail.oninput=()=>{sent.hidden=true;check('')};
form.onsubmit=e=>{e.preventDefault();const v=mail.value.trim(),m=!v?'The email address field is required.':mail.validity.valid?'':'The email address field must be a valid email address.';check(m);sent.hidden=!!m;if(m)mail.focus();else form.reset()};

/* Modal replica */
const ask=$('#ask'),steps={
  open:ask.innerHTML,
  shut:'<button type="button" class="ub red" data-go="open">Reset demo data</button>',
  done:`<div class="done"><p class="ok" role="status">${ico('i-ok')}Demo data reset</p><button type="button" class="ub out" data-go="open">Ask again</button></div>`};
ask.onclick=e=>{const b=e.target.closest('[data-go]');if(!b)return;ask.innerHTML=steps[b.dataset.go];$('button',ask).focus()};

/* Generators */
const R='app/Resources',Q='app/Http/Requests';
/* The files each command in the page writes, in the same order. */
const files=[
  [['PostResource',R],['ListPosts',R+'/Pages'],['CreatePost',R+'/Pages'],['EditPost',R+'/Pages'],['StorePostRequest',Q],['UpdatePostRequest',Q]],
  [['CommentsRelationManager',R+'/RelationManagers'],['StorePostCommentRequest',Q],['UpdatePostCommentRequest',Q]],
  [['Settings','app/Pages']],
  [['Settings','app/Clusters']],
  [['PostExporter','app/Exports']],
  [['PostImporter','app/Imports']],
];
const box=$('#cmds'),pile=$('#pile'),gnaw=$('#tree .hd');
function cut(i,go=true){
  $$('button',box).forEach(b=>b.setAttribute('aria-pressed',+b.dataset.i===i));
  pile.innerHTML=files[i].map(([n,p])=>`<li class="log"><span>${n}<small>${p}</small></span></li>`).join('');
  if(!go||still.matches)return;
  gnaw.animate([rot(0),rot(-6),rot(0)],{duration:170,iterations:4,easing:'ease-in-out'});
  $$('li',pile).forEach((l,n)=>l.animate([{transform:'translateX(140px) translateY(-60px)',opacity:0},{transform:'translateX(0) translateY(-24px)',opacity:1,offset:.7},{transform:'none',opacity:1}],{duration:460,delay:350+n*130,fill:'backwards',easing:'ease-in'}));
}
box.onclick=e=>{const b=e.target.closest('button');if(b)cut(+b.dataset.i)};
cut(0,false);
const once=new IntersectionObserver(es=>{if(es[0].isIntersecting){once.disconnect();cut(0)}},{threshold:.6});once.observe($('.yard'));

/* Copy */
const copy=$('#copy'),PROMPT=$$('#prompt li').map(l=>l.textContent).join(' ').replace(/\s+/g,' ').trim();
copy.onclick=async()=>{let ok=true;try{await navigator.clipboard.writeText(PROMPT)}catch{ok=false;getSelection().selectAllChildren($('#prompt'))}
  copy.textContent=ok?'Copied':'Selected. Now copy it';$('#copied').textContent=ok?'Prompt copied':'The browser blocked copying. The prompt is selected, so you can copy it yourself.';setTimeout(()=>copy.textContent='Copy the prompt',2400)};
}
