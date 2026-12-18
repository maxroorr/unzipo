const $=s=>document.querySelector(s),still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const h=$('header');if(!h.hasAttribute('data-fixed')){const f=()=>h.classList.toggle('s',scrollY>30);addEventListener('scroll',f,{passive:true});f()}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const svg=$('#zs');if(svg){
 // the folder front is two flaps that meet at the zipper; t = how far it is open
 const X=300,T=170,B=520,NS='http://www.w3.org/2000/svg',teeth=[];for(let i=0;i<22;i++){const r=document.createElementNS(NS,'rect');r.setAttribute('width',24);r.setAttribute('height',9);r.setAttribute('rx',4.5);$('#T').append(r);teeth.push(r)}
 const tiles=[...document.querySelectorAll('.tile')];let t=0,goal=0,drag=false,raf=0;
 const draw=()=>{const py=T+24+t*250,top=t*118,gap=y=>y>=py?0:top*Math.pow((py-y)/(py-T),1.35),steps=14;let l='',r='';
  for(let i=0;i<=steps;i++){const y=T+(py-T)*i/steps,g=gap(y);l+=`L${X-g} ${y+g*.1}`;r=`L${X+g} ${y+g*.1}`+r}
  $('#L').setAttribute('d',`M92 ${T}${l}L${X} ${B}L92 ${B}Q40 ${B} 40 ${B-52}L40 ${T+52}Q40 ${T} 92 ${T}Z`);$('#R').setAttribute('d',`M508 ${T}Q560 ${T} 560 ${T+52}L560 ${B-52}Q560 ${B} 508 ${B}L${X} ${B}L${X} ${py}${r}L508 ${T}Z`);
  teeth.forEach((e,i)=>{const y=T+12+i*15.4,g=gap(y),s=i%2?1:-1;e.setAttribute('x',X+s*(g+(g?3:-5))-(s<0?24:0));e.setAttribute('y',y+g*.1);e.style.opacity=y>B-14?0:1});
  $('#P').setAttribute('transform',`translate(${X} ${py})`);
  const k=1-Math.pow(1-Math.min(1,Math.max(0,(t-.12)/.88)),2);tiles.forEach(e=>{e.style.transform=`translate(${e.dataset.x*k}%,${12+e.dataset.y*k}%) rotate(${e.dataset.r*k}deg) scale(${.8+.2*k})`});
  svg.setAttribute('aria-valuenow',Math.round(t*100))};
 const loop=()=>{t+=(goal-t)*.14;if(Math.abs(goal-t)<.001){t=goal;raf=0}else raf=requestAnimationFrame(loop);draw()},to=v=>{goal=Math.max(0,Math.min(1,v));if(still){t=goal;draw()}else if(!raf)raf=requestAnimationFrame(loop)};
 const at=e=>{const b=svg.getBoundingClientRect();return((e.clientY-b.top)/b.height*552-T-60)/250};
 $('#P').addEventListener('pointerdown',e=>{drag=true;$('#P').setPointerCapture(e.pointerId);$('#tip').style.opacity=0;e.preventDefault()});$('#P').addEventListener('pointermove',e=>drag&&to(at(e)));['pointerup','pointercancel'].forEach(n=>$('#P').addEventListener(n,()=>drag=false));
 svg.addEventListener('keydown',e=>{const d={ArrowDown:.1,ArrowRight:.1,ArrowUp:-.1,ArrowLeft:-.1}[e.key];if(d){e.preventDefault();to(goal+d);$('#tip').style.opacity=0}});
 draw();setTimeout(()=>to(.78),still?0:650)}
const c=$('#cmp');if(c)c.querySelector('input').oninput=e=>c.style.setProperty('--x',e.target.value+'%');
const pr=$('#pr');if(pr){const b=[...pr.querySelectorAll('button')],pick=x=>{b.forEach(y=>y.classList.toggle('on',y==x));$('#pn').textContent=`A 7.56 MB Test Folder Became ${x.dataset.v} MB In ${x.dataset.s}. Your Own Files Will Differ.`};b.forEach(x=>x.onclick=()=>pick(x));pick(b[1]);new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){b.forEach(x=>x.querySelector('i').style.width=x.dataset.v/1.34*100+'%');o.disconnect()}}).observe(pr)}
