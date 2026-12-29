(function(){var b=document.body,m=document.querySelector('.menuknop'),s=document.querySelector('.met-sub'),k=s.querySelector('button');
function menu(o){b.classList.toggle('menu-open',o);m.setAttribute('aria-expanded',o)}function sub(o){s.classList.toggle('open',o);k.setAttribute('aria-expanded',o)}
m.addEventListener('click',function(){menu(!b.classList.contains('menu-open'))});k.addEventListener('click',function(){sub(!s.classList.contains('open'))});
document.addEventListener('click',function(e){if(!s.contains(e.target))sub(false)});document.addEventListener('keydown',function(e){if(e.key==='Escape'){sub(false);menu(false)}});
document.querySelectorAll('#menu a').forEach(function(a){a.addEventListener('click',function(){menu(false);sub(false)})});
document.querySelector('form').addEventListener('submit',function(e){e.preventDefault();this.querySelector('.melding').hidden=false})})();
(function(){var av=document.querySelector('.avoro-pill');if(!av)return;var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function B(){var m=innerWidth<821,w=av.offsetWidth,h=av.offsetHeight;return{x0:8,x1:Math.max(8,innerWidth-w-8),y0:m?74:96,y1:Math.max(m?74:96,innerHeight-h-(m?130:96))}}
var b=B(),x=b.x0+12,y=b.y0+(b.y1-b.y0)*.35,a=0.62,vx=Math.cos(a),vy=Math.sin(a),hold=false,last=0;
function put(){av.style.setProperty('--ax',x.toFixed(1)+'px');av.style.setProperty('--ay',y.toFixed(1)+'px')}
if(reduce){x=b.x1;y=b.y0;put();return}
['pointerenter','focus'].forEach(function(e){av.addEventListener(e,function(){hold=true})});['pointerleave','blur'].forEach(function(e){av.addEventListener(e,function(){hold=false})});
addEventListener('resize',function(){b=B();x=Math.min(Math.max(x,b.x0),b.x1);y=Math.min(Math.max(y,b.y0),b.y1)});
function step(t){var dt=last?Math.min(.05,(t-last)/1000):0;last=t;if(!hold){var sp=innerWidth<821?36:48;b=B();x+=vx*sp*dt;y+=vy*sp*dt;if(x<=b.x0){x=b.x0;vx=Math.abs(vx)}else if(x>=b.x1){x=b.x1;vx=-Math.abs(vx)}if(y<=b.y0){y=b.y0;vy=Math.abs(vy)}else if(y>=b.y1){y=b.y1;vy=-Math.abs(vy)}put()}requestAnimationFrame(step)}
put();requestAnimationFrame(step)})();