/* C2C: estatística de visitas, sem cookies e sem nada visível na página (GoatCounter; explicado em /privacy/) */
(function(){
var D=document,L=location,E="https://faverosantos.goatcounter.com/count",W=L.pathname.split("/")[1];
function off(){try{return localStorage.getItem("skipgc")==="t"}catch(e){return false}}
window.c2cVisitas={off:off,set:function(v){try{v?localStorage.setItem("skipgc","t"):localStorage.removeItem("skipgc")}catch(e){}}};
/* link de privacidade no rodapé do app, na língua da página */
var P={en:"Privacy",pt:"Privacidade",es:"Privacidad",it:"Privacy",fr:"Confidentialité",de:"Datenschutz",pl:"Prywatność",tl:"Privacy",hr:"Privatnost",uk:"Конфіденційність",vi:"Quyền riêng tư",ja:"プライバシー",ko:"개인정보"},a=D.getElementById("pv");
function pv(){var l=(D.documentElement.lang||"en").slice(0,2);if(!P[l])l="en";a.textContent=P[l];a.setAttribute("href","/privacy/#"+l)}
if(a){pv();new MutationObserver(pv).observe(D.documentElement,{attributes:true,attributeFilter:["lang"]})}
if(L.hostname!=="catholicusadcor.com"||navigator.webdriver||window.top!==window.self)return;
var IN="C2C-navegacao-interna",ref=D.referrer,m=ref.match(/^https?:\/\/(?:www\.)?catholicusadcor\.com(\/s\/)?/),sa=false;
try{sa=matchMedia("(display-mode: standalone)").matches||navigator.standalone===true}catch(e){}
if(m)ref=m[1]?"C2C-link-compartilhado":IN;else if(!ref&&sa)ref="C2C-icone-no-aparelho";
function send(p,t,ev){if(off())return;
 var o={p:p,t:t,r:ev?IN:ref,s:screen.width,rnd:Math.random().toString(36).slice(2,7)},u=[];if(ev)o.e="true";
 if(/[?&](utm_\w+|ref|source)=/.test(L.search))o.q=L.search;
 for(var k in o)if(o[k])u.push(k+"="+encodeURIComponent(o[k]));
 u=E+"?"+u.join("&");try{if(navigator.sendBeacon&&navigator.sendBeacon(u))return}catch(e){}new Image().src=u}
var A={mass:"Missa",office:"Ofício",lectio:"Lectio"}[W];if(!/^\/\w+\/?$/.test(L.pathname))A=0;
function start(){
 var c=D.querySelector('link[rel="canonical"]'),p=L.pathname;
 if(c)try{p=new URL(c.href).pathname}catch(e){}else if(D.querySelector('meta[name="robots"][content*="noindex"]'))p="/404"+p;
 send(p,A?A+" (app)":D.title);if(A)uso()}
/* dentro do app: a forma e o par de línguas em uso por ao menos 5 segundos */
function uso(){
 var N={la:"latim",pt:"português",en:"inglês",es:"espanhol",it:"italiano",fr:"francês",de:"alemão",pl:"polonês",tl:"tagalo",hr:"croata",uk:"ucraniano",vi:"vietnamita",ja:"japonês",ko:"coreano",el:"grego"},
  F={OF:"forma ordinária",EF:"1962",BYZ:"rito bizantino",LAU:"Laudes",VES:"Vésperas",COM:"Completas"},last="",tm;
 function v(i){var e=D.getElementById(i);return e?N[String(e.value||"").slice(0,2)]||"":""}
 function now(){var f="";for(var k in F){var b=D.getElementById("f"+k);if(b&&b.getAttribute("aria-pressed")==="true")f=F[k]}
  var x=v("main"),y=v("tr");return x?A+(f?" · "+f:"")+" · "+x+(y&&y!==x?" + "+y:""):""}
 function later(){clearTimeout(tm);tm=setTimeout(function(){if(D.visibilityState==="hidden")return;var k=now();if(k&&k!==last){last=k;send(k,"Línguas usadas no app",1)}},5000)}
 later();D.addEventListener("change",later);D.addEventListener("click",later);D.addEventListener("visibilitychange",later)}
if(D.visibilityState==="hidden"){var f=function(){if(D.visibilityState!=="hidden"){D.removeEventListener("visibilitychange",f);start()}};D.addEventListener("visibilitychange",f)}else start();
})();
