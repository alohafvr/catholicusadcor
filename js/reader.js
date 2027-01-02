/* C2C: barra de leitura (onde estamos, letra, claro/escuro) */
(function(){
var D=document,R=D.documentElement,out=D.getElementById("out"),chips=D.getElementById("chips");if(!out||!chips)return;
var T={
pt:["Parte anterior","Próxima parte","Partes da Missa","Letra e cores","Tamanho da letra","Diminuir a letra","Aumentar a letra","Fundo","Automático","Claro","Escuro","Voltar ao topo"],
en:["Previous part","Next part","Parts of the Mass","Text and colours","Text size","Smaller text","Larger text","Background","Automatic","Light","Dark","Back to top"],
es:["Parte anterior","Parte siguiente","Partes de la Misa","Letra y colores","Tamaño de la letra","Reducir la letra","Aumentar la letra","Fondo","Automático","Claro","Oscuro","Volver arriba"],
it:["Parte precedente","Parte successiva","Parti della Messa","Testo e colori","Dimensione del testo","Riduci il testo","Ingrandisci il testo","Sfondo","Automatico","Chiaro","Scuro","Torna all’inizio"],
fr:["Partie précédente","Partie suivante","Parties de la messe","Texte et couleurs","Taille du texte","Réduire le texte","Agrandir le texte","Fond","Automatique","Clair","Sombre","Retour en haut"],
de:["Vorheriger Teil","Nächster Teil","Teile der Messe","Schrift und Farben","Schriftgröße","Schrift verkleinern","Schrift vergrößern","Hintergrund","Automatisch","Hell","Dunkel","Nach oben"],
pl:["Poprzednia część","Następna część","Części Mszy","Tekst i kolory","Wielkość liter","Zmniejsz litery","Powiększ litery","Tło","Automatyczne","Jasne","Ciemne","Wróć na górę"],
tl:["Nakaraang bahagi","Susunod na bahagi","Mga bahagi ng Misa","Teksto at kulay","Laki ng titik","Paliitin ang titik","Palakihin ang titik","Likuran","Awtomatiko","Maliwanag","Madilim","Bumalik sa itaas"],
hr:["Prethodni dio","Sljedeći dio","Dijelovi mise","Tekst i boje","Veličina slova","Smanji slova","Povećaj slova","Pozadina","Automatski","Svijetlo","Tamno","Natrag na vrh"],
vi:["Phần trước","Phần sau","Các phần Thánh Lễ","Chữ và màu","Cỡ chữ","Giảm cỡ chữ","Tăng cỡ chữ","Nền","Tự động","Sáng","Tối","Lên đầu trang"],
ja:["前の部分","次の部分","ミサの各部分","文字と色","文字の大きさ","文字を小さく","文字を大きく","背景","自動","明るい","暗い","上へ戻る"],
ko:["이전 부분","다음 부분","미사의 부분","글자와 색","글자 크기","글자 작게","글자 크게","배경","자동","밝게","어둡게","맨 위로"],
uk:["Попередня частина","Наступна частина","Частини Меси","Текст і кольори","Розмір літер","Зменшити літери","Збільшити літери","Тло","Автоматично","Світле","Темне","Угору"],
la:["Pars prior","Pars sequens","Partes Missæ","Litteræ et colores","Magnitudo litterarum","Litteras minue","Litteras auge","Color paginæ","Sponte","Clarus","Obscurus","Ad summam paginam"],
el:["Προηγούμενο μέρος","Επόμενο μέρος","Μέρη","Γράμματα και χρώματα","Μέγεθος γραμμάτων","Μικρότερα γράμματα","Μεγαλύτερα γράμματα","Φόντο","Αυτόματο","Φωτεινό","Σκούρο","Επιστροφή στην κορυφή"]};
var FS=[.9,1,1.15,1.3,1.5,1.75,2],cfg={fs:1,th:""};
try{var o=JSON.parse(localStorage.getItem("c2c-ler")||"{}");if(FS.indexOf(o.fs)>=0)cfg.fs=o.fs;if(o.th==="light"||o.th==="dark")cfg.th=o.th}catch(e){}
function E(t,c,p){var e=D.createElement(t);if(t==="button")e.type="button";if(c)e.className=c;if(p)p.appendChild(e);return e}
var bar=E("div","rb");bar.hidden=true;bar.setAttribute("role","region");
var pl=E("div","rb-pn",bar),ls=E("ul","rb-ls",pl);pl.hidden=true;pl.id="rb-ls";
var pt=E("div","rb-pn",bar);pt.hidden=true;pt.id="rb-pt";
var r1=E("div","rb-r",pt),l1=E("span","",r1),g1=E("div","rb-g",r1),mn=E("button","",g1),val=E("output","",g1),mx=E("button","",g1);mn.textContent="A−";mx.textContent="A+";g1.setAttribute("role","group");val.setAttribute("aria-live","polite");
var r2=E("div","rb-r",pt),l2=E("span","",r2),g2=E("div","rb-g",r2);g2.setAttribute("role","group");
var th=["","light","dark"].map(function(v){var b=E("button","",g2);b.onclick=function(){cfg.th=v;apply();save()};b.v=v;return b});
var row=E("div","rb-in",bar),pv=E("button","rb-a",row),wh=E("button","rb-w",row),nx=E("button","rb-a",row),aa=E("button","rb-t",row);
pv.textContent="‹";nx.textContent="›";aa.textContent="Aa";var nm=E("b","",wh),ct=E("span","",wh);
wh.setAttribute("aria-controls","rb-ls");aa.setAttribute("aria-controls","rb-pt");D.body.appendChild(bar);
var S=[],H=[],cur=0,sub=-1,lock=null,raf=0;
function save(){try{localStorage.setItem("c2c-ler",JSON.stringify(cfg))}catch(e){}}
function apply(){R.style.setProperty("--fs",cfg.fs);if(cfg.th)R.dataset.theme=cfg.th;else delete R.dataset.theme;
 val.textContent=Math.round(cfg.fs*100)+" %";mn.disabled=cfg.fs===FS[0];mx.disabled=cfg.fs===FS[FS.length-1];th.forEach(function(b){b.setAttribute("aria-pressed",b.v===cfg.th)})}
/* a linha que se lê fica no mesmo lugar quando a letra muda */
function size(n){var i=FS.indexOf(cfg.fs)+n;if(i<0||i>=FS.length)return;var a=null,t=0,q=out.querySelectorAll("p,h2,h3");
 if(out.getBoundingClientRect().top<0)for(var k=0;k<q.length;k++){var r=q[k].getBoundingClientRect();if(r.height&&r.bottom>0){a=q[k];t=r.top;break}}
 cfg.fs=FS[i];apply();save();if(a)scrollBy({top:a.getBoundingClientRect().top-t,behavior:"instant"});tick()}
mn.onclick=function(){size(-1)};mx.onclick=function(){size(1)};
function paint(){if(!S.length)return;nm.textContent=S[cur].n;var hn=sub<0?"":H[sub].n!==S[cur].n?H[sub].n:H[sub].r;ct.textContent=(cur+1)+" / "+S.length+(hn?" · "+hn:"");pv.disabled=cur===0;nx.disabled=cur===S.length-1;
 ls.querySelectorAll("button:not(.rb-top)").forEach(function(b,i){if(i===cur)b.setAttribute("aria-current","true");else b.removeAttribute("aria-current")})}
/* a parte pedida pelos botões vale até a página sair daquele ponto, seja como for que ela role */
function tick(){raf=0;if(!S.length)return;if(lock!==null){if(Math.abs(scrollY-lock)<6)return;lock=null}
 /* perto do fim da página a linha de leitura desce, para os últimos títulos também chegarem a ela */
 var h=innerHeight,z=h*.6,left=Math.max(0,R.scrollHeight-h-scrollY),y=h*.35+z*Math.max(0,1-left/z),c=0,d=-1,i;
 for(i=0;i<S.length;i++)if(S[i].e.getBoundingClientRect().top<=y)c=i;
 for(i=0;i<H.length;i++)if(H[i].s<=c&&H[i].e.offsetParent&&H[i].e.getBoundingClientRect().top<=y+34)d=i;
 if(d>=0&&H[d].s<c)d=-1;
 if(c!==cur||d!==sub){cur=c;sub=d;paint()}}
function go(i){if(i<0||i>=S.length)return;cur=i;sub=H.findIndex(function(h){return h.s===i});paint();S[i].e.scrollIntoView({behavior:"instant",block:"start"});lock=scrollY}
function top(){open(null);lock=null;scrollTo({top:0,behavior:"instant"});tick()}
addEventListener("scroll",function(){if(!raf)raf=requestAnimationFrame(tick)},{passive:true,capture:true});addEventListener("scrollend",tick,{capture:true});addEventListener("resize",tick);
pv.onclick=function(){go(cur-1)};nx.onclick=function(){go(cur+1)};
function open(p){[[pl,wh],[pt,aa]].forEach(function(x){var s=x[0]===p&&x[0].hidden;x[0].hidden=!s;x[1].setAttribute("aria-expanded",s)});
 if(p===pl&&!pl.hidden){var c=ls.querySelector("[aria-current]");if(c)pl.scrollTop=c.offsetTop-pl.offsetTop-80}}
wh.onclick=function(){open(pl)};aa.onclick=function(){open(pt)};
D.addEventListener("click",function(e){if(!bar.contains(e.target))open(null)});
D.addEventListener("keydown",function(e){if(e.key==="Escape"&&(!pl.hidden||!pt.hidden)){var b=pl.hidden?aa:wh;open(null);b.focus()}});
function build(){var t=T[R.lang.slice(0,2)]||T.en,pn=chips.getAttribute("aria-label")||t[2];S=[];ls.textContent="";
 var hs=[].slice.call(out.querySelectorAll("h2"));out.querySelectorAll(".blk,.step").forEach(function(k){if(k.querySelector("h2"))return;var h=k.querySelector("h3")||(k.id&&k.firstElementChild);if(h)hs.push(h)});
 hs.forEach(function(h){if(h.previousElementSibling&&h.previousElementSibling.className==="rb-up")return;var b=D.createElement("button");b.type="button";b.className="rb-up";b.textContent="↑";b.title=t[11];b.setAttribute("aria-label",t[11]);b.onclick=top;h.before(b)});
 var ub=E("button","rb-top",E("li","",ls));ub.textContent="↑ "+t[11];ub.onclick=top;
 chips.querySelectorAll('a[href^="#"]').forEach(function(a){var e=D.getElementById(a.getAttribute("href").slice(1));if(!e)return;var i=S.length;S.push({e:e,n:a.textContent});
  var b=E("button","",E("li","",ls));b.textContent=a.textContent;b.onclick=function(){open(null);go(i);wh.focus({preventScroll:true})}});
 bar.hidden=!S.length;R.classList.toggle("has-rb",!!S.length);if(!S.length)return;
 bar.setAttribute("aria-label",pn);pv.setAttribute("aria-label",t[0]);nx.setAttribute("aria-label",t[1]);wh.title=pn;aa.setAttribute("aria-label",t[3]);aa.title=t[3];
 l1.textContent=t[4];g1.setAttribute("aria-label",t[4]);mn.setAttribute("aria-label",t[5]);mx.setAttribute("aria-label",t[6]);l2.textContent=t[7];g2.setAttribute("aria-label",t[7]);th.forEach(function(b,i){b.textContent=t[8+i]});
 var q=-1;H=[].slice.call(out.querySelectorAll("h2,h3")).map(function(h){while(q+1<S.length&&(S[q+1].e.contains(h)||S[q+1].e.compareDocumentPosition(h)&4))q++;var f=h.parentNode.querySelector(".ref");return{e:h,s:q,n:h.textContent,r:f?f.textContent:""}});
 cur=0;sub=-1;lock=null;tick();paint()}
new MutationObserver(function(){setTimeout(build,0)}).observe(chips,{childList:true});
apply();open(null);build()})();
