/* C2C: menu das páginas de leitura (Missa, Ofício, Lectio), data e língua no endereço */
(function(){
var D=document,H=D.querySelector("header.top");if(!H)return;
var W=location.pathname.split("/")[1],F={mass:"c2c-missa"};
var T={en:["Mass","Office","Lectio","Rites","Home","Go to","Choose a date"],pt:["Missa","Ofício","Lectio","Ritos","Início","Ir para","Escolher a data"],es:["Misa","Oficio","Lectio","Ritos","Inicio","Ir a","Elegir la fecha"],it:["Messa","Ufficio","Lectio","Riti","Home","Vai a","Scegli la data"],fr:["Messe","Office","Lectio","Rites","Accueil","Aller à","Choisir la date"],de:["Messe","Stundengebet","Lectio","Riten","Start","Gehe zu","Datum wählen"],pl:["Msza","Brewiarz","Lectio","Obrządki","Start","Przejdź do","Wybierz datę"],la:["Missa","Officium","Lectio","Ritus","Initium","I ad","Elige diem"],tl:["Misa","Opisyo","Lectio","Mga Ritu","Simula","Pumunta sa","Pumili ng petsa"],hr:["Misa","Časoslov","Lectio","Obredi","Početna","Idi na","Odaberi datum"],vi:["Thánh Lễ","Kinh Phụng Vụ","Lectio","Nghi lễ","Trang đầu","Đi tới","Chọn ngày"],ja:["ミサ","教会の祈り","Lectio","典礼様式","ホーム","移動","日付を選ぶ"],ko:["미사","성무일도","Lectio","예법","처음","이동","날짜 선택"],uk:["Меса","Часослов","Lectio","Обряди","Головна","Перейти до","Вибрати дату"],el:["Λειτουργία","Office","Lectio","Rites","Home","Go to","Choose a date"]};
var RT={en:"/rites/",pt:"/pt/ritos/",es:"/es/ritos/",it:"/it/riti/",fr:"/fr/rites/",de:"/de/riten/",pl:"/pl/obrzadki/"};
var LY={en:["Year","/liturgical-year/"],pt:["Ano","/pt/ano-liturgico/"],es:["Año"],it:["Anno"],fr:["Année"],de:["Jahr"],pl:["Rok"]};
var HM={en:"/",pt:"/pt/",es:"/es/misa-de-hoy/",it:"/it/messa-del-giorno/",fr:"/fr/messe-du-jour/",de:"/de/messe-des-tages/",pl:"/pl/msza-dnia/"};
var nv=(navigator.languages||["en"]).map(function(x){return String(x).slice(0,2).toLowerCase()}).filter(function(x){return RT[x]})[0]||"en";
function val(i){var e=D.getElementById(i);return e&&e.value||""}
function l2(v){return v==="none"?v:v.slice(0,2)}
function lang(){var p=l2(val("main"));if(p)return p;try{p=new URLSearchParams(location.search).get("p")}catch(e){}if(T[p])return p;try{p=JSON.parse(localStorage.getItem(F[W]||"")||"{}").p}catch(e){p=""}return T[p]?p:nv}
var top=D.createElement("nav"),foot=D.createElement("nav");top.className="an";foot.className="an an-f";H.insertAdjacentElement("afterend",top);
D.documentElement.classList.add("c2c-w");
function links(p,home){var L=RT[p]?p:nv,t=T[p]||T.en,q=p==="el"?"":"?p="+p,d=/^#\d{4}-\d\d-\d\d$/.test(location.hash)?location.hash:"";
 var x=RT[p]||p==="la"||p==="el"?"":" ("+nv.toUpperCase()+")";var mp=p;if(W!=="mass"&&p===nv)try{if(JSON.parse(localStorage.getItem("c2c-missa")||"{}").p==="el")mp="el"}catch(e){}
 var a=[["mass",t[0],"/mass/?p="+mp+(mp==="el"?"&form=BYZ":"")+d],["office",t[1]+x,"/office/"+q+d],["lectio",t[2]+x,"/lectio/"+q+d],["rites",t[3]+x,RT[L]]];if(LY[p])a.splice(3,0,["year",LY[p][0],LY[p][1]||"/liturgical-year/"]);if(home)a.push(["home",t[4],HM[L]]);
 return '<div class="wrap">'+a.map(function(x){return '<a href="'+x[2]+'"'+(x[0]===W?' aria-current="page"':"")+">"+x[1]+"</a>"}).join("")+"</div>"}
var inp;
function upd(){var p=lang(),L=RT[p]?p:nv,t=T[p]||T.en;top.setAttribute("aria-label",t[5]);foot.setAttribute("aria-label",t[5]);top.innerHTML=links(p);foot.innerHTML=links(p,1);
 var h=H.querySelector("a:not(#about)");if(h)h.setAttribute("href",HM[L]);
 if(inp){inp.setAttribute("aria-label",t[6]);inp.title=t[6];if(location.hash.length===11)inp.value=location.hash.slice(1)}
 try{var u=new URL(location.href),s=u.searchParams,c=0,v={p:l2(val("main")),t:l2(val("tr")),form:W==="mass"?["OF","EF","BYZ"].filter(function(f){var b=D.getElementById("f"+f);return b&&b.getAttribute("aria-pressed")==="true"})[0]:""};
  for(var k in v)if(v[k]&&s.has(k)&&s.get(k)!==v[k]){s.set(k,v[k]);c=1}if(c)history.replaceState(null,"",u)}catch(e){}}
top.innerHTML=links(lang());
D.addEventListener("DOMContentLoaded",function(){
 var ft=D.querySelector("body>footer");if(ft)ft.insertAdjacentElement("beforebegin",foot);
 var d=D.getElementById("dlabel");if(!d)return;
 var b=D.createElement("div");b.className="dp";d.parentNode.insertBefore(b,d);b.appendChild(d);
 inp=D.createElement("input");inp.type="date";inp.min="2026-01-01";inp.max="2028-12-31";b.appendChild(inp);
 inp.addEventListener("click",function(){try{inp.showPicker()}catch(e){}});
 var tm,kb=0;inp.addEventListener("keydown",function(){kb=Date.now()});
 function go(){var x=inp.value;if(/^\d{4}-\d\d-\d\d$/.test(x)&&x>=inp.min&&x<=inp.max&&"#"+x!==location.hash){var u=new URL(location.href);u.searchParams.delete("m");u.hash=x;history.replaceState(null,"",u);dispatchEvent(new Event("hashchange"))}}
 inp.addEventListener("change",function(){clearTimeout(tm);tm=setTimeout(go,Date.now()-kb<1500?900:0)});
 addEventListener("popstate",function(){dispatchEvent(new Event("hashchange"))});
 var out=D.getElementById("out"),n=0;
 function later(){setTimeout(upd,0);if(!n++)setTimeout(function(){D.documentElement.classList.remove("c2c-w")},420)}
 new MutationObserver(later).observe(d,{childList:true,characterData:true,subtree:true});
 if(out)new MutationObserver(function(){setTimeout(upd,0)}).observe(out,{childList:true});
 upd();if(d.firstChild)later();
 setTimeout(function(){D.documentElement.classList.remove("c2c-w")},5200)});
})();
