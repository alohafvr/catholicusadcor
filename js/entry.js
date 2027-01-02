/* C2C: páginas de entrada. Data, festa, texto de hoje (leituras, Evangelho com os Padres ou a hora do Ofício) e os próximos dias */
(function(){var E=document.getElementById("entry");if(!E)return;var L=E.dataset.lang,K=E.dataset.kind,LOC={en:"en-GB",pt:"pt-BR",tl:"fil"}[L]||L,NR=L==="hr"||L==="uk";/* hr/uk: só o calendário geral; tl: geral e Filipinas */
var HP=new URL(E.dataset.href,location.origin).searchParams,P=HP.get("p")||L,TR=HP.get("t");if(TR===P)TR=null;
var U={
en:{mass:"Today’s readings",lectio:"Today’s Gospel",pad:"The Fathers of the Church on this Gospel",ho:{LAU:"Lauds",VES:"Vespers",COM:"Compline"},all:"Show the full text",om:"Follow the whole Mass, line by line →",ol:"Go on with the Lectio divina →",oo:"Open in the reader, with the Latin →",own:"C2C’s own translation, not official.",off:"Official text:",R:"R."},
pt:{mass:"As leituras de hoje",lectio:"O Evangelho de hoje",pad:"Os Padres da Igreja sobre este Evangelho",ho:{LAU:"Laudes",VES:"Vésperas",COM:"Completas"},all:"Mostrar o texto todo",om:"Acompanhar a Missa inteira, linha a linha →",ol:"Continuar a Lectio divina →",oo:"Abrir no leitor, com o latim →",own:"Tradução própria do C2C, não oficial.",off:"Texto oficial:",R:"R."},
es:{mass:"Las lecturas de hoy",lectio:"El Evangelio de hoy",pad:"Los Padres de la Iglesia sobre este Evangelio",ho:{LAU:"Laudes",VES:"Vísperas",COM:"Completas"},all:"Mostrar todo el texto",om:"Seguir toda la Misa, línea por línea →",ol:"Continuar la Lectio divina →",oo:"Abrir en el lector, con el latín →",own:"Traducción propia del C2C, no oficial.",off:"Texto oficial:",R:"R."},
it:{mass:"Le letture di oggi",lectio:"Il Vangelo di oggi",pad:"I Padri della Chiesa su questo Vangelo",ho:{LAU:"Lodi",VES:"Vespri",COM:"Compieta"},all:"Mostra tutto il testo",om:"Segui tutta la Messa, riga per riga →",ol:"Continua la Lectio divina →",oo:"Apri nel lettore, con il latino →",own:"Traduzione propria di C2C, non ufficiale.",off:"Testo ufficiale:",R:"R."},
fr:{mass:"Les lectures du jour",lectio:"L’Évangile du jour",pad:"Les Pères de l’Église sur cet Évangile",ho:{LAU:"Laudes",VES:"Vêpres",COM:"Complies"},all:"Afficher tout le texte",om:"Suivre toute la messe, ligne par ligne →",ol:"Continuer la Lectio divina →",oo:"Ouvrir dans le lecteur, avec le latin →",own:"Traduction propre au C2C, non officielle.",off:"Texte officiel :",R:"R."},
de:{mass:"Die Lesungen von heute",lectio:"Das Evangelium von heute",pad:"Die Kirchenväter zu diesem Evangelium",ho:{LAU:"Laudes",VES:"Vesper",COM:"Komplet"},all:"Ganzen Text zeigen",om:"Die ganze Messe Zeile für Zeile verfolgen →",ol:"Weiter mit der Lectio divina →",oo:"Im Leser öffnen, mit dem Latein →",own:"Eigene Übersetzung von C2C, nicht offiziell.",off:"Offizieller Text:",R:"R."},
pl:{mass:"Czytania na dziś",lectio:"Ewangelia na dziś",pad:"Ojcowie Kościoła o tej Ewangelii",ho:{LAU:"Laudesy",VES:"Nieszpory",COM:"Kompleta"},all:"Pokaż cały tekst",om:"Śledź całą Mszę, wers po wersie →",ol:"Przejdź dalej w Lectio divina →",oo:"Otwórz w czytniku, z łaciną →",own:"Tłumaczenie własne C2C, nieoficjalne.",off:"Tekst oficjalny:",R:"R."},
tl:{mass:"Ang mga pagbasa ngayon",all:"Ipakita ang buong teksto",om:"Sundan ang buong Misa, linya bawat linya →",own:"Sariling salin ng C2C, hindi opisyal.",R:"T."},
hr:{mass:"Današnja čitanja",all:"Prikaži cijeli tekst",om:"Pratite cijelu misu, redak po redak →",own:"Vlastiti prijevod C2C-a, nije služben.",R:"O."},
vi:{mass:"Bài đọc hôm nay",all:"Xem toàn văn",om:"Theo dõi trọn Thánh Lễ, từng dòng một →",own:"Bản dịch riêng của C2C, không chính thức.",R:"Đ."},
ja:{mass:"今日の朗読",all:"全文を表示",om:"ミサ全体を一行ずつ →",own:"C2Cによる非公式の翻訳です。",R:"答"},
ko:{mass:"오늘의 독서",all:"전체 본문 보기",om:"미사 전체를 한 줄씩 따라가기 →",own:"C2C의 비공식 번역입니다.",R:"◎"},
uk:{mass:"Читання на сьогодні",all:"Показати весь текст",om:"Стежити за всією Месою, рядок за рядком →",own:"Власний переклад C2C, неофіційний.",R:"В."}}[L];
function iso(d){return d.getFullYear()+"-"+("0"+(d.getMonth()+1)).slice(-2)+"-"+("0"+d.getDate()).slice(-2)}
function add(p,t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;p.appendChild(e);return e}
function X(l,s){return window.C2CR&&C2CR.pt?C2CR.pt(l,s):s}
var ds=[];for(var i=0;i<7;i++){var d=new Date();d.setHours(12);d.setDate(d.getDate()+i);ds.push(d)}
var D0=iso(ds[0]),ms={};ds.forEach(function(d){ms[iso(d).slice(0,7)]=1});
var RG=NR?Promise.resolve():new Promise(function(ok){if(window.C2CR)return ok();var j=document.createElement("script");j.src="/js/reg.js?v=c0fe6f03";j.onload=j.onerror=function(){ok()};document.head.appendChild(j)});
/* a pintura da festa, acima dos cartões de hoje */
var AG=new Promise(function(ok){if(window.C2CA)return ok();var j=document.createElement("script");j.src="/js/arte.js?v=9af153c2";j.onload=j.onerror=function(){ok()};document.head.appendChild(j)});
function art(x){AG.then(function(){if(!window.C2CA)return;var f=K==="office"?"EF":"OF",k=C2CA.id(D0,f,window.C2CR&&!NR&&K!=="office"&&C2CR.list(L).indexOf(C2CR.cc())>=0?C2CR.cc():""),e=document.getElementById("arte");if(!e){if(!k)return;e=document.createElement("section");e.id="arte";E.insertAdjacentElement("beforebegin",e)}C2CA.put(e,k,{l:L,date:ds[0].toLocaleDateString(LOC,{day:"numeric",month:"long"}),name:X(L,x[f][0]),txt:!NR&&L!=="tl"})})}
var mem={};function get(u){if(!mem[u]){mem[u]=fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()});mem[u].catch(function(){delete mem[u]})}return mem[u]}
/* --- texto de hoje --- */
var T0=document.createElement("section");T0.id="e-today";T0.className="wrap";T0.hidden=true;E.insertAdjacentElement("afterend",T0);
var W0=document.getElementById("entry-w");if(W0){var s0=document.createElement("section");s0.className="wrap e-nx";s0.hidden=true;T0.insertAdjacentElement("afterend",s0);var b0=add(s0,"div","e-box");W0.style.marginTop="0";W0.hidden=false;b0.appendChild(W0)}
function pool(k,l,ids,own){var ym={};var core=0;ids.forEach(function(h){if(h.length>9)ym["20"+h.slice(0,2)+"-"+h.slice(2,4)]=1;else core=1});
 return Promise.all([own||{},k==="office"&&core?get("/office/data/"+l+"/core.json?v="+VO):{}].concat(Object.keys(ym).map(function(m){return get("/"+k+"/data/"+l+"/"+m+".json?v="+(k==="office"?VO:VM)).then(function(j){return j.blocks})}))).then(function(a){return Object.assign.apply(null,[{}].concat(a))})}
var VM="341becc7c8",VO="6b4dbf48dc",VL="aa40613ddc";
function txt(l,r){return(r.s||[]).filter(function(g){return!g.r}).map(function(g){return X(l,g.t)}).join(" ")}
function head(b,t,c,r){var h=add(b,"h3","e-th",t);if(r)add(h,"span","e-tr",r);return h}
function fold(box){if(box.scrollHeight<1150)return;box.classList.add("fold");var b=add(box.parentNode,"button","e-more",U.all);b.type="button";box.insertAdjacentElement("afterend",b);b.onclick=function(){box.classList.remove("fold");b.remove()}}
function foot(box,href,label,of){var f=add(box,"div","e-ft"),a=add(f,"a","btn",label);a.href=href;var p=add(f,"p","e-own",U.own);if(of&&U.off){p.appendChild(document.createTextNode(" "+U.off+" "));var o=add(p,"a","",of[0]);o.href=of[1];o.rel="noopener"}}
function jump(t){var b=document.querySelector(".btn.gold"),a=document.querySelector(".e-jump");if(!b||b.closest("#entry"))return;if(!a){a=document.createElement("a");a.className="e-jump";a.href="#e-today";b.insertAdjacentElement("afterend",a)}a.textContent=t+" ↓"}
function start(h){T0.textContent="";var box=add(T0,"div","e-box e-tb");add(box,"h2","e-h",h);return box}
/* arquivo pequeno do dia (d/AAAA-MM-DD.json), usado só se o carimbo d.json tiver a versão desta página; senão, o mês */
function dayF(k,l,d){var v=k==="office"?VO:VM,b="/"+k+"/data/"+l+"/";return get(b+"d.json?v="+v).then(function(m){if(m.v!==v)throw 0;return get(b+"d/"+d+".json?v="+v)}).then(function(x){return{days:(function(o){o[d]=x.r;return o})({}),own:x.b}},function(){return get(b+d.slice(0,7)+".json?v="+v).then(function(j){return{days:j.days,own:j.blocks}})})}
function massDay(l,d,g){return dayF("mass",l,d).then(function(j){var o=g&&g[d]&&g[d].r||(j.days[d]||{}).OF;if(!o)throw 0;return pool("mass",l,o.b.filter(function(h){return h.length>9&&!(h in j.own)}),j.own).then(function(p){return{q:o.q||{},b:o.b.map(function(h){return p[h]})}})})}
function mass(g){return Promise.all([massDay(P,D0,g),TR?massDay(TR,D0,g):null]).then(function(a){jump(U.mass);var m=a[0],n=a[1],box=start(U.mass),t=add(box,"div","e-tx"),any=0;t.lang=P;
 m.b.forEach(function(b,i){if(!b||(b.sec!=="word"&&b.sec!=="gospel"))return;var R=b.rows,ref=null,hd="",vs=[],alt=0,o=n&&n.b[i]?new Map(n.b[i].rows):null;
  R.forEach(function(r){var x=r[1];if(x.k==="head"&&!hd)hd=x.t;if(x.k==="ref"){if(ref)alt=1;else ref=x.t}else if(x.k==="txt"&&x.v&&!alt)vs.push([x,o&&o.get(r[0])])});
  if(!ref||!vs.length)return;any++;head(t,hd,0,ref);var q=m.q[i];if(q){add(t,"p","e-q",U.R+" "+X(P,q));if(n&&n.q[i])add(t,"p","e-t2",n.q[i]).lang=TR}
  if(q||o)vs.forEach(function(v){add(t,"p",q?"e-ps":"",txt(P,v[0]));if(v[1])add(t,"p","e-t2",txt(TR,v[1])).lang=TR});else add(t,"p","",vs.map(function(v){return txt(P,v[0])}).join(" "))});
 if(!any)throw 0;foot(box,E.dataset.href+"#"+D0,U.om,window.C2CR&&!NR&&C2CR.link(D0,L));T0.hidden=false;fold(t)})}
function lectio(g){var u=function(d){return get("/lectio/data/"+L+"/"+d+".json?v="+VL)},x=g&&g[D0]&&g[D0].l;return u(x?x[0]:D0).then(function(j){var o=j[x?x[1]:"OF"],G=x&&x[2]||o.g;if(!G.length)throw 0;jump(U.lectio);var box=start(U.lectio),t=add(box,"div","e-tx");
 G.forEach(function(q){add(t,"p","e-ref",q.ref);add(t,"p","",q.v.map(function(v){return X(L,v[1])}).join(" "))});
 var F=(o.x||[]).slice(0,3);if(F.length){head(t,U.pad);F.forEach(function(f){var b=add(t,"blockquote","e-fa");add(b,"b","",X(L,f.a));if(f.w)add(b,"i","",f.w);add(b,"p","",X(L,f.t))})}
 foot(box,E.dataset.href+"#"+D0,U.ol,window.C2CR&&C2CR.link(D0,L));T0.hidden=false;fold(t)})}
/* Ofício: a hora de hoje numa língua; o latim vai embaixo de cada linha (botão "Latim" liga e desliga) */
function hourF(l){return dayF("office",l,D0).then(function(j){var o=j.days[D0][HR];return pool("office",l,o.b.filter(function(h){return!(h in j.own)}),j.own).then(function(p){return{o:o,p:p}})})}
var LT=true;try{LT=localStorage.getItem("c2c-latim")!=="0"}catch(e){}
var HR=null;function office(){var h=new Date().getHours();if(!HR)HR=h>=20||h<4?"COM":h>=14?"VES":"LAU";return Promise.all([hourF(L),hourF("la").catch(function(){return null})]).then(function(a){var o=a[0].o,p=a[0].p,A=a[1];return Promise.resolve().then(function(){
 jump(U.ho[HR]);var box=start(U.ho[HR]+" · "+ds[0].toLocaleDateString(LOC,{day:"numeric",month:"long"})),tb=add(box,"div","e-tabs"),t=add(box,"div","e-tx");["LAU","VES","COM"].forEach(function(k){var b=add(tb,"button","",U.ho[k]);b.type="button";b.setAttribute("aria-pressed",k===HR);b.onclick=function(){HR=k;office().then(function(){var n=T0.querySelector('.e-tabs [aria-pressed="true"]');if(n)n.focus({preventScroll:true})})}});
 if(A){var lb=add(box,"button","e-lat",{en:"Latin",pt:"Latim",es:"Latín",it:"Latino",fr:"Latin",de:"Latein",pl:"Łacina"}[L]);lb.type="button";box.insertBefore(lb,t);var sw=function(){lb.setAttribute("aria-pressed",LT);t.classList.toggle("nolat",!LT)};sw();lb.onclick=function(){LT=!LT;try{localStorage.setItem("c2c-latim",LT?"1":"0")}catch(e){}sw()}}
 o.b.forEach(function(i,n){var b=p[i],q0=A&&A.p[A.o.b[n]],Q=q0&&q0.rows?new Map(q0.rows):null;if(b)b.rows.forEach(function(r){var x=r[1];if(x.k==="head")head(t,X(L,x.t));else if(x.k==="sub")add(t,"p","e-ref",X(L,x.t));else if(x.k==="rub")add(t,"p","e-rub",X(L,x.t));else if(x.k==="txt"){var q=add(t,"p",x.v?"e-ps":"");if(x.p)add(q,"b","e-w",x.p+" ");(x.s||[]).forEach(function(g){if(g.r)add(q,"i","e-ri","("+X(L,g.t)+") ");else q.appendChild(document.createTextNode(X(L,g.t)+" "))});var y=Q&&Q.get(r[0]);if(y&&y.k==="txt"){var z=(y.s||[]).filter(function(g){return!g.r}).map(function(g){return g.t}).join(" ");if(z)add(t,"p","e-t2 e-la"+(x.v?" e-lp":""),z).lang="la"}}})});
 foot(box,"/office/?hora="+HR+"&p="+L+"#"+D0,U.oo);T0.hidden=false;fold(t)})})}
function today(g){return(K==="office"?office():K==="lectio"?lectio(g):mass(g)).catch(function(){T0.hidden=true})}
/* --- hoje e os próximos dias --- */
function go(){return Promise.all(Object.keys(ms).map(function(m){return get("/mass/cal/"+L+"/"+m+".json?v=02e7f50f").catch(function(){return{}})})).then(function(a){return RG.then(function(){return window.C2CR&&!NR&&K!=="office"?C2CR.load(L):{}}).then(function(g){
var c=Object.assign.apply(null,[{}].concat(a)),x;Object.keys(g||{}).forEach(function(d){if(c[d]&&g[d].c)c[d]=Object.assign({},c[d],{OF:g[d].c})});x=c[D0];if(!x)return;var lt=(x[K==="office"?"EF":"OF"]||[])[2];if(lt)document.documentElement.style.setProperty("--lit",lt);art(x);
E.querySelectorAll(".e-n,.e-r").forEach(function(e){e.remove()});var u=document.getElementById("entry-week");if(u)u.textContent="";
if(window.C2CR&&!NR&&K!=="office"&&!E.querySelector(".e-c")){var lb=document.createElement("label");lb.className="e-c";lb.style.cssText="display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;margin:0 0 16px;font-size:17px";
 lb.innerHTML="<span>"+C2CR.label(L)+"</span><select style=\"font:inherit;min-height:46px;max-width:100%;padding:6px 10px;border:1px solid #C9B9A0;border-radius:8px;background:#FBF4EA;color:#2A1810\">"+C2CR.opts(L)+"</select>";
 E.querySelector(".e-date").insertAdjacentElement("afterend",lb);lb.lastChild.onchange=function(){C2CR.set(this.value);go()}}
E.querySelector(".e-date").textContent=ds[0].toLocaleDateString(LOC,{weekday:"long",day:"numeric",month:"long",year:"numeric"});
E.querySelectorAll("[data-f]").forEach(function(a){var v=x[a.dataset.f];if(!v)return;add(a,"span","e-n",X(L,v[0]));var r=v[3]||[];if(K==="lectio")r=r.slice(-1);if(K!=="office"&&r.length)add(a,"span","e-r",r.join(" · "))});
if(K==="office"&&x.EF)E.querySelector(".e-feast").textContent=X(L,x.EF[0]);
if(u){var F=K==="office"?"EF":"OF";ds.slice(1).forEach(function(d){var v=c[iso(d)];if(!v||!v[F])return;var li=add(u,"li"),a=add(li,"a");a.href=E.dataset.href+"#"+iso(d);add(a,"span","e-d",d.toLocaleDateString(LOC,{weekday:"short",day:"numeric",month:"short"}));add(a,"span","e-n",X(L,v[F][0]));var r=v[F][3]||[];if(K!=="office"&&r.length)add(a,"span","e-r",r[r.length-1])});
 if(u.children.length)u.closest("section").hidden=false}
return P===L||!window.C2CR||NR?today(g):C2CR.load(P).then(today)})})}
go()})();
