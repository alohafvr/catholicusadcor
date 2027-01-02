/* C2C: botão para enviar a Missa do dia pelo WhatsApp (home, páginas de entrada e Missa) */
(function(){
var D=document,L=D.documentElement.lang.slice(0,2);
/* 0 botão nas páginas, 1 botão na Missa aberta, 2 nome, 3 frase */
var T={
en:["Share on WhatsApp","Share this Mass on WhatsApp","Mass","the readings, the Gospel and the whole Mass, line by line"],
pt:["Enviar pelo WhatsApp","Enviar esta Missa no WhatsApp","Missa","as leituras, o Evangelho e toda a Missa, linha a linha"],
es:["Enviar por WhatsApp","Enviar esta Misa por WhatsApp","Misa","las lecturas, el Evangelio y toda la Misa, línea por línea"],
it:["Invia su WhatsApp","Invia questa Messa su WhatsApp","Messa","le letture, il Vangelo e tutta la Messa, riga per riga"],
fr:["Envoyer par WhatsApp","Envoyer cette messe par WhatsApp","Messe","les lectures, l’Évangile et toute la messe, ligne par ligne"],
de:["Per WhatsApp senden","Diese Messe per WhatsApp senden","Messe","die Lesungen, das Evangelium und die ganze Messe, Zeile für Zeile"],
pl:["Wyślij przez WhatsApp","Wyślij tę Mszę przez WhatsApp","Msza","czytania, Ewangelia i cała Msza, wers po wersie"],
tl:["Ibahagi sa WhatsApp","Ibahagi sa WhatsApp ang Misang ito","Misa","ang mga pagbasa, ang Ebanghelyo at ang buong Misa, linya por linya"],
hr:["Pošalji WhatsAppom","Pošalji ovu misu preko WhatsAppa","Misa","čitanja, evanđelje i cijela misa, redak po redak"],
vi:["Gửi qua WhatsApp","Gửi Thánh Lễ này qua WhatsApp","Thánh Lễ","các bài đọc, Tin Mừng và trọn Thánh Lễ, từng dòng một"],
ja:["WhatsAppで送る","このミサをWhatsAppで送る","ミサ","朗読、福音、ミサ全体を一行ずつ"],
ko:["WhatsApp으로 보내기","이 미사를 WhatsApp으로 보내기","미사","독서와 복음, 미사 전체를 한 줄씩"],
uk:["Надіслати у WhatsApp","Надіслати цю Месу у WhatsApp","Меса","читання, Євангеліє і вся Меса, рядок за рядком"]};
var LOC={en:"en-GB",pt:"pt-BR",tl:"fil"};
function val(i){var e=D.getElementById(i);return e&&e.value||""}
function iso(d){return d.getFullYear()+"-"+("0"+(d.getMonth()+1)).slice(-2)+"-"+("0"+d.getDate()).slice(-2)}
var app=/^\/mass\/?$/.test(location.pathname);
function link(){
 var h=/^#\d{4}-\d\d-\d\d$/.test(location.hash)&&app?location.hash.slice(1):iso(new Date()),l=app?val("main")||L:L,t=T[l]||T.en,s=T[l]?l:"en",q=new URLSearchParams(),f="OF",p=l,r="";
 if(app){["EF","BYZ"].forEach(function(x){var b=D.getElementById("f"+x);if(b&&b.getAttribute("aria-pressed")==="true")f=x});r=val("tr")}
 else{var e=D.getElementById("entry");if(e)try{var u=new URL(e.dataset.href,location.origin).searchParams;p=u.get("p")||L;r=u.get("t")||""}catch(x){}}
 q.set("form",f);q.set("p",p);if(r)q.set("t",r);
 var m=app&&new URLSearchParams(location.search).get("m");if(m)q.set("m",m);
 var d=new Date(h+"T12:00:00").toLocaleDateString(LOC[s]||s,{day:"numeric",month:"long"});
 return"https://wa.me/?text="+encodeURIComponent(t[2]+" · "+d+(s==="fr"?"\u00a0: ":": ")+t[3]+".\n"+"https://catholicusadcor.com/s/"+s+"/?"+q+"#"+h)}
var css=D.createElement("style");css.textContent='.c2c-wa,.c2c .c2c-wa{display:inline-flex;align-items:center;justify-content:center;gap:10px;box-sizing:border-box;min-height:48px;padding:12px 18px;border:1.5px solid #1B6B3A;border-radius:8px;background:#fff;color:#1B6B3A;font:600 19px/1.2 "EB Garamond",Georgia,serif;text-decoration:none}.c2c-wa:hover,.c2c .c2c-wa:hover{background:#1B6B3A;color:#fff}.c2c-wa:focus-visible{outline:3px solid #EAB674;outline-offset:2px}.c2c-wa svg{flex:none}.c2c-wab{margin-top:18px}@media(max-width:640px){.c2c-wa{width:100%}}'+
/* botões da home: mesma largura, altura e letra */
'.c2c .hero .c2c-bt{display:grid!important;grid-template-columns:max-content;gap:12px}.c2c .hero .c2c-bt>*{display:flex;align-items:center;justify-content:center;box-sizing:border-box;width:100%;min-height:60px!important;margin:0;padding:14px 26px!important;border-radius:8px;font-size:19px!important;line-height:1.2;text-align:center}.c2c .hero .c2c-bt>[hidden]{display:none}@media(max-width:640px){.c2c .hero .c2c-bt{grid-template-columns:minmax(0,1fr)}.c2c .hero .c2c-bt>*{padding:14px 16px!important;font-size:19px!important}}';
D.head.appendChild(css);
var a=D.createElement("a");a.className="c2c-wa";a.target="_blank";a.rel="noopener";
a.innerHTML='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.500 20.500l1.300-4.300A8.600 8.600 0 1 1 8 19.300z"/><path d="M8.500 12h.01M12 12h.01M15.500 12h.01" stroke-width="2.400"/></svg><span></span>';
function upd(){var l=app?val("main")||L:L;a.lastChild.textContent=(T[l]||T.en)[app?1:0];a.href=link()}
/* o endereço é refeito no toque: a página pode ter ficado aberta de um dia para o outro */
["pointerdown","click","focus"].forEach(function(e){a.addEventListener(e,upd)});
var x=D.createElement("div");
if(app){var n=D.getElementById("near-wrap");if(!n)return;x.className="wrap";x.style.cssText="padding-top:8px;padding-bottom:28px";x.appendChild(a);n.insertAdjacentElement("beforebegin",x);
 var o=D.getElementById("out");if(o)new MutationObserver(function(){setTimeout(upd,0)}).observe(o,{childList:true})}
else{var b=D.querySelector(".c2c .hero .btn");if(b){b.parentNode.classList.add("c2c-bt");b.insertAdjacentElement("afterend",a)}else{var g=D.querySelector("#entry .e-l");if(!g)return;x.className="c2c-wab";x.appendChild(a);g.insertAdjacentElement("afterend",x)}}
upd()})();
