(()=>{
const D=window.DATA,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const rnd=a=>a[Math.floor(Math.random()*a.length)];
const bag=a=>{let q=[],last=null;return()=>{if(!q.length){q=[...a].sort(()=>Math.random()-.5);if(q.length>1&&q[q.length-1]===last)q.unshift(q.pop())}return last=q.pop()}};
const cen=el=>{const r=el.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]};
const go=id=>$('#'+id).scrollIntoView({behavior:'smooth'});

/* pose: pakai aset asli kalau ada, kalau tidak SVG placeholder */
function setPose(el,pose,ms=2800){
  if(!el)return;el.dataset.pose=pose;
  const img=$('.nl-img',el),svg=$('.nl-svg',el),a=D.assets[pose];
  if(a){img.src=a;img.style.display='block';svg.style.display='none'}
  else{img.style.display='none';svg.style.display='block'}
  clearTimeout(el._t);if(ms&&pose!=='idle')el._t=setTimeout(()=>setPose(el,'idle',0),ms);
}
$$('.nl').forEach(n=>setPose(n,n.dataset.pose||'idle',0));

/* split text */
$$('.split').forEach(el=>{el.innerHTML=[...el.textContent].map((c,i)=>`<span style="animation-delay:${i*45}ms">${c===' '?'&nbsp;':c}</span>`).join('')});

/* confetti canvas */
const cv=$('#fx'),cx=cv.getContext('2d');let P=[],on=false;
const fit=()=>{cv.width=innerWidth;cv.height=innerHeight};fit();addEventListener('resize',fit);
function confetti(n=110,x=innerWidth/2,y=innerHeight*.55){
  const C=['#FFD95A','#FF9EC4','#8FD3FF','#B8F2C8','#ffffff','#C9A8FF'];
  for(let i=0;i<n&&P.length<450;i++)P.push({x,y,vx:(Math.random()-.5)*15,vy:-Math.random()*14-3,s:5+Math.random()*7,c:rnd(C),r:Math.random()*6,vr:(Math.random()-.5)*.4,l:110+Math.random()*60});
  if(!on){on=true;requestAnimationFrame(loop)}
}
function loop(){
  cx.clearRect(0,0,cv.width,cv.height);P=P.filter(p=>p.l>0&&p.y<cv.height+20);
  for(const p of P){p.vy+=.35;p.vx*=.99;p.x+=p.vx;p.y+=p.vy;p.r+=p.vr;p.l--;cx.save();cx.translate(p.x,p.y);cx.rotate(p.r);cx.fillStyle=p.c;cx.fillRect(-p.s/2,-p.s/4,p.s,p.s/2);cx.restore()}
  if(P.length)requestAnimationFrame(loop);else{on=false;cx.clearRect(0,0,cv.width,cv.height)}
}
function hearts(n=12,x,y){
  const E=['💛','💗','💖','🩷','✨','💕'];
  for(let i=0;i<n;i++){const e=document.createElement('span');e.className='fh';e.textContent=rnd(E);
    const px=x??Math.random()*innerWidth,py=y??innerHeight*(.5+Math.random()*.4);
    e.style.cssText=`left:${px+(Math.random()-.5)*90}px;top:${py}px;font-size:${16+Math.random()*22}px;animation-delay:${Math.random()*.5}s;--dx:${(Math.random()-.5)*120}px`;
    document.body.appendChild(e);setTimeout(()=>e.remove(),3300)}
}

/* ambient background + sparkle mouse trail */
const bg=$('#bg');
function amb(cls='',em){if(document.hidden||bg.children.length>18)return;
  const e=document.createElement('span');e.className='amb '+cls;e.textContent=em||rnd(['💛','🫧','💗','⭐','🫧','🌸']);
  const d=9+Math.random()*8;e.style.cssText=`left:${Math.random()*100}%;font-size:${14+Math.random()*22}px;animation-duration:${d}s`;
  bg.appendChild(e);setTimeout(()=>e.remove(),d*1000)}
setInterval(amb,1100);
let lt=0;addEventListener('pointermove',e=>{if(e.pointerType!=='mouse'||Date.now()-lt<70)return;lt=Date.now();
  const s=document.createElement('span');s.className='sp';s.textContent='✨';s.style.left=e.clientX+'px';s.style.top=e.clientY+'px';document.body.appendChild(s);setTimeout(()=>s.remove(),700)});

/* reveal on scroll */
$$('#special .ln').forEach((e,i)=>e.dataset.d=i*450);
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const t=e.target;setTimeout(()=>t.classList.add('in'),+t.dataset.d||0);io.unobserve(t)}}),{threshold:.2});
$$('.rv,.ln').forEach(e=>io.observe(e));

/* loader */
const hide=()=>$('#loader').classList.add('done');
addEventListener('load',()=>setTimeout(hide,1100));setTimeout(hide,3000);

/* HERO */
$('#hero-btn').onclick=()=>{setPose($('#hero-nl'),'jump',1500);confetti(170);hearts(22);setTimeout(()=>go('motivasi'),1000)};

/* MOTIVASI */
const nm=bag(D.motivations);
function motivate(text){const o=$('#mot-out'),t=$('#mot-text');o.classList.remove('swap');void o.offsetWidth;o.classList.add('swap');t.textContent=text;
  setPose($('#mot-nl'),rnd(['cheer','jump','dance','wave','hug','happy']),2800);hearts(10);confetti(55,innerWidth/2,innerHeight*.5)}
$('#mot-btn').onclick=()=>motivate(nm());
$$('.mcard').forEach(c=>c.onclick=()=>{motivate(c.textContent);go('motivasi')});

/* ENTERTAINMENT */
const EN=$('#ent-nl'),cap=$('#ent-cap');
const say=t=>{cap.textContent=t;cap.classList.remove('pop');void cap.offsetWidth;cap.classList.add('pop')};
let happy=false,rain;
function happyMode(){happy=!happy;document.body.classList.toggle('rainbow',happy);
  $('#happy-btn').textContent=happy?'Mode Bahagia: ON 🌈':'Mode Bahagia! 🌈';
  clearInterval(rain);
  if(happy){confetti(200);hearts(25);setPose(EN,'cheer',0);say('MODE BAHAGIA AKTIF! Bintang-bintang turun! 🌈⭐');rain=setInterval(()=>amb('fall','⭐'),350)}
  else{setPose(EN,'idle',0);say('Mode bahagia dimatikan. Tapi senyumnya jangan! 😊')}}
const ACT={
 dance:()=>{setPose(EN,'dance',4500);say('Joget dulu biar bad mood kabur! 💃');hearts(8)},
 hug:()=>{setPose(EN,'hug',3500);say('Pelukkk eratttt! 🤗');const[x,y]=cen(EN);hearts(14,x,y)},
 love:()=>{setPose(EN,'cheer',3000);say('Love buat kamu, banyak banget! ❤️');hearts(45)},
 cry:()=>{setPose(EN,'cry',3500);say('Hiks... jangan ngambek yaa, nanti Nailong beliin es krim 🥺🍦')},
 happy:happyMode};
$$('[data-ent]').forEach(b=>b.onclick=()=>ACT[b.dataset.ent]());
const CAP={dance:'Dancing time! 🎶',jump:'Hup hup hup! 🦘',spin:'Muter-muter sampai pusing 🌀',sleep:'Zzz... jangan dibangunin 😴',happy:'Nailong lagi happy banget! 😊',cheer:'Hati-hati, banyak love terbang! 💗',funny:'Bleee 🤪'};
$$('[data-chip]').forEach(b=>b.onclick=()=>{const p=b.dataset.chip;setPose(EN,p,p==='sleep'?0:4500);say(CAP[p]);if(p==='cheer')hearts(25);if(p==='happy')confetti(70)});

/* SURPRISE modal */
const M=$('#modal'),MN=$('.nl',M);
function openM(t,h,p='happy'){$('#m-title').textContent=t;$('#m-body').innerHTML=h;setPose(MN,p,0);M.classList.remove('closing');M.classList.add('open')}
function closeAll(){$$('.modal.open').forEach(m=>{m.classList.add('closing');setTimeout(()=>m.classList.remove('open','closing'),260)})}
$('#m-close').onclick=closeAll;$('#hug-x').onclick=closeAll;
$$('.modal').forEach(m=>m.addEventListener('click',e=>{if(e.target===m)closeAll()}));
addEventListener('keydown',e=>{if(e.key==='Escape')closeAll()});
const NX={letter:bag(D.letters),compliment:bag(D.compliments),fortune:bag(D.fortunes),joke:bag(D.jokes)};
const TT={letter:['Surat Rahasia 💌','flower'],compliment:['Pujian Hari Ini 🌷','happy'],fortune:['Ramalan Nailong 🔮','funny'],joke:['Receh Time 😂','funny']};
$$('[data-s]').forEach(b=>b.onclick=()=>{const k=b.dataset.s;
  if(k==='hug'){openM('Peluk Virtual 🤗','<p class="big">*peluuuk* 🤗</p><p>Peluk virtual sudah diterima. Hangat, kan? 💛</p>','hug');hearts(18);return}
  const[t,p]=TT[k];openM(t,`<p class="big">${NX[k]().replace(/\n/g,'<br>')}</p>`,p);
  k==='joke'?hearts(6):confetti(60,innerWidth/2,innerHeight/3)});

/* SPECIAL */
$('#hug-btn').onclick=()=>{$('#hugov').classList.add('open');setPose($('.nl',$('#hugov')),'hug',0);hearts(30);confetti(110)};

/* MUSIC PLAYER (mp3 kalau ada, kalau tidak musik sintetis bawaan) */
const A=$('#aud'),pp=$('#pp'),eq=$('#eq'),tn=$('#tname');
const SY=[{name:'Nailong Lullaby 🎼',bpm:90,root:261.63,scale:[0,2,4,7,9],pat:[0,2,4,2,3,1,2,0,4,5,6,5,4,2,3,1]},
 {name:'Pink Cloud Waltz ☁️',bpm:110,root:293.66,scale:[0,2,4,7,9],pat:[0,4,2,5,4,2,0,2,3,5,7,5,4,3,2,1]},
 {name:'Sunny Pocket 🌻',bpm:128,root:329.63,scale:[0,2,4,7,9],pat:[2,4,5,4,2,0,2,4,5,6,5,4,3,2,0,0]}];
const tracks=D.music.length?D.music:SY.map(s=>({name:s.name,synth:s}));
let ti=0,playing=false,vol=.6,ac,mg,tm,st=0;
const ui=()=>{pp.textContent=playing?'⏸':'▶';eq.classList.toggle('on',playing);tn.textContent='🎵 '+tracks[ti].name};
function note(f,t,d,type='triangle',g=.22){const o=ac.createOscillator(),e=ac.createGain();o.type=type;o.frequency.value=f;
  e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(g,t+.02);e.gain.exponentialRampToValueAtTime(.001,t+d);
  o.connect(e);e.connect(mg);o.start(t);o.stop(t+d+.05)}
function synth(s){ac=ac||new(window.AudioContext||window.webkitAudioContext)();
  if(!mg){mg=ac.createGain();mg.connect(ac.destination)}mg.gain.value=vol;ac.resume();clearInterval(tm);st=0;
  const beat=60/s.bpm/2;
  tm=setInterval(()=>{const k=s.pat[st%s.pat.length],f=s.root*Math.pow(2,(s.scale[k%5]+12*Math.floor(k/5))/12);
    note(f,ac.currentTime,beat*3);if(st%8===0)note(s.root/2,ac.currentTime,beat*7,'sine',.3);if(st%8===4)note(s.root*.75,ac.currentTime,beat*7,'sine',.25);st++},beat*1000)}
function play(){const t=tracks[ti];
  if(t.src){clearInterval(tm);if(A._ti!==ti){A.src=t.src;A._ti=ti}A.volume=vol;A.play().catch(()=>{})}
  else{A.pause();synth(t.synth)}playing=true;ui()}
function pause(){A.pause();clearInterval(tm);playing=false;ui()}
pp.onclick=()=>playing?pause():play();
$('#nx').onclick=()=>{ti=(ti+1)%tracks.length;A._ti=-1;playing?play():ui()};
$('#vol').oninput=e=>{vol=e.target.value/100;A.volume=vol;if(mg)mg.gain.value=vol};
A.onended=()=>{ti=(ti+1)%tracks.length;play()};
})();
