(function(){var E=document.getElementById("entry");if(!E)return;var L=E.dataset.lang,K=E.dataset.kind,LOC={en:"en-GB",pt:"pt-BR",tl:"fil"}[L]||L,NR=L==="tl"||L==="hr"||L==="uk";/* tl/hr/uk: só o calendário geral */
function iso(d){return d.getFullYear()+"-"+("0"+(d.getMonth()+1)).slice(-2)+"-"+("0"+d.getDate()).slice(-2)}
function add(p,t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;p.appendChild(e);return e}
var ds=[];for(var i=0;i<7;i++){var d=new Date();d.setHours(12);d.setDate(d.getDate()+i);ds.push(d)}
var ms={};ds.forEach(function(d){ms[iso(d).slice(0,7)]=1});
var RG=K==="office"||NR?Promise.resolve():new Promise(function(ok){if(window.C2CR)return ok();var j=document.createElement("script");j.src="/js/reg.js?v=2";j.onload=j.onerror=function(){ok()};document.head.appendChild(j)});
function go(){return Promise.all(Object.keys(ms).map(function(m){return fetch("/mass/cal/"+L+"/"+m+".json?v=5").then(function(r){return r.ok?r.json():{}}).catch(function(){return{}})})).then(function(a){return RG.then(function(){return window.C2CR&&!NR?C2CR.load(L):{}}).then(function(g){
var c=Object.assign.apply(null,[{}].concat(a)),x;Object.keys(g||{}).forEach(function(d){if(c[d]&&g[d].c)c[d]=Object.assign({},c[d],{OF:g[d].c})});x=c[iso(ds[0])];if(!x)return;
E.querySelectorAll(".e-n,.e-r").forEach(function(e){e.remove()});document.getElementById("entry-week").textContent="";
if(window.C2CR&&!NR&&!E.querySelector(".e-c")){var lb=document.createElement("label");lb.className="e-c";lb.style.cssText="display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;margin:0 0 16px;font-size:16px";
 lb.innerHTML="<span>"+C2CR.label(L)+"</span><select style=\"font:inherit;min-height:46px;max-width:100%;padding:6px 10px;border:1px solid #C9B9A0;border-radius:8px;background:#FBF4EA;color:#2A1810\">"+C2CR.opts(L)+"</select>";
 E.querySelector(".e-date").insertAdjacentElement("afterend",lb);lb.lastChild.onchange=function(){C2CR.set(this.value);go()}}
E.querySelector(".e-date").textContent=ds[0].toLocaleDateString(LOC,{weekday:"long",day:"numeric",month:"long",year:"numeric"});
E.querySelectorAll("[data-f]").forEach(function(a){var v=x[a.dataset.f];if(!v)return;add(a,"span","e-n",v[0]);var r=v[3]||[];if(K==="lectio")r=r.slice(-1);if(K!=="office"&&r.length)add(a,"span","e-r",r.join(" · "))});
if(K==="office"&&x.EF)E.querySelector(".e-feast").textContent=x.EF[0];
var u=document.getElementById("entry-week"),F=K==="office"?"EF":"OF";ds.slice(1).forEach(function(d){var v=c[iso(d)];if(!v||!v[F])return;var li=add(u,"li"),a=add(li,"a");a.href=E.dataset.href+"#"+iso(d);add(a,"span","e-d",d.toLocaleDateString(LOC,{weekday:"short",day:"numeric",month:"short"}));add(a,"span","e-n",v[F][0]);var r=v[F][3]||[];if(K!=="office"&&r.length)add(a,"span","e-r",r[r.length-1])});
if(u.children.length)document.getElementById("entry-w").hidden=false})})}
go()})();
