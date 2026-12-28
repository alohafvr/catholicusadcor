(function(){var r=document.getElementById("explaining-the-mass");if(!r)return;var cur=0,
q=function(s){return[].slice.call(r.querySelectorAll(s))},tb=q(".xm-tabs button"),pn=q(".xm-pan"),mv=q(".xm-mv"),pv=q(".xm-pv")[0],nx=q(".xm-nx")[0];
r.classList.add("xm-js");
function go(i,s){cur=i;tb.forEach(function(b,k){b.setAttribute("aria-selected",k===i);b.tabIndex=k===i?0:-1});
pn.forEach(function(p,k){p.classList.toggle("on",k===i)});mv.forEach(function(p,k){p.classList.toggle("on",k===i)});
pv.disabled=i===0;nx.disabled=i===4;pv.textContent=i?"\u2190 "+pn[i-1].dataset.n:"";nx.textContent=i<4?pn[i+1].dataset.n+" \u2192":"";
if(s)window.scrollTo(0,pn[i].getBoundingClientRect().top+window.pageYOffset-24)}
tb.forEach(function(b,k){b.onclick=function(){go(k)};b.onkeydown=function(e){var d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(d){e.preventDefault();go((k+d+5)%5);tb[cur].focus()}}});
mv.forEach(function(g,k){g.addEventListener("click",function(){go(k,1)})});
pv.onclick=function(){go(cur-1,1)};nx.onclick=function(){go(cur+1,1)};go(0)})();
/* pv: exploded chalice, pieces spread apart when first seen */
(function(){var s=document.querySelector('.pv-xa svg');if(!s||!('IntersectionObserver' in window))return;if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;s.classList.add('pre');var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){o.disconnect();requestAnimationFrame(function(){requestAnimationFrame(function(){s.classList.remove('pre')})})}},{threshold:.25});o.observe(s)})();
