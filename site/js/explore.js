/* Atlas of Life — Explore mode (#explore, opened from the Index): a grid of genus cards to browse.
   Owner, 2026-12-12: each card shows the picture, the genus name, the group it belongs to, the time it lived and the
   short description of its entry (`summary`). Only genera with a full entry and at least one image are shown.
   Order: weighted draw like the Genus spotlight (fame and singularity, `sp` from scripts/spotlight.py), so famous and
   unusual genera come first, with no more than 3 cards of one parent clade in a row of the first batch.
   Filters: broad group, living/extinct, geological period; cards are added in batches ("Show more", or on scrolling). */
let EXP={grp:"",life:"all",per:"",list:null,key:null,n:0};const EXPN=24;
// broad group of a genus: its spotlight group (data/spotlight.yaml); raw volume ids such as "eutheria1" become the clade name
function expGroup(n){let g=(D.spot_groups||[])[n.sg];if(g==null)g=n.vol||"";
  if(/^[a-z]+\d*$/.test(g)){const b=g.replace(/\d+$/,"");g=byId[b]?byId[b].name:b.charAt(0).toUpperCase()+b.slice(1)}return g}
const expImg=n=>spotImg(n)||repImg(n);
// when it lived: the ICS units named in the entry as small swatches in their chart colours (as on the Timeline), then the ages
function expAge(n){const liv=n.status==="v"||n.lad===0;if(n.fad==null)return liv?"Living":"Age not yet known";
  if(liv&&n.fad<0.02)return"Living";
  const unit=nm=>{const t=TS().find(x=>x.name===nm);return t?`<span class="exs" style="background:${esc(t.color)}">${esc(nm)}</span>`:esc(nm)};
  const iv=[n.early,n.late&&n.late!==n.early?n.late:""].filter(Boolean),p=era(n.fad);
  const names=iv.length?iv.map(unit).join(`<span class="exdash">–</span>`):unit(p[0]);
  const ma=`${fmtMa(n.fad).replace(" Ma","")}–${n.lad===0?"0":fmtMa(n.lad??n.fad).replace(" Ma","")} Ma`;
  return `${names} <span class="exma">${ma}${liv?", still living":""}</span>`}
function expPool(){const per=EXP.per&&TS().find(t=>t.type==="period"&&t.name===EXP.per);
  return ALL.filter(n=>n.type==="genus"&&n.ficha&&expImg(n)&&n.sp!==0&&(!EXP.grp||expGroup(n)===EXP.grp)
    &&(EXP.life==="all"||(EXP.life==="living"?n.status==="v":n.status!=="v"))
    &&(!per||(n.fad!=null&&n.fad>per.top&&(n.lad??n.fad)<per.base)))}
function expShuffle(){const keyed=expPool().map(n=>[Math.pow(Math.random(),1/(n.sp||1)),n]).sort((a,b)=>b[0]-a[0]).map(x=>x[1]);
  // spread the first batches: at most 3 cards of one parent clade per batch, the rest move further down
  const out=[],later=[];let cnt={};
  for(const n of keyed){if(out.length%EXPN===0)cnt={};if((cnt[n.parent]||0)<3){out.push(n);cnt[n.parent]=(cnt[n.parent]||0)+1}else later.push(n)}
  EXP.list=out.concat(later);EXP.n=0}
const EXKIND={photo:"Photograph",life:"Life restoration",fossil:"Fossil",skeletal:"Skeletal reconstruction"};
function expCard(n){const im=expImg(n),p=byId[n.parent],g=expGroup(n);
  return `<a class="exc" onclick="go('${n.id}')" title="Open the entry of ${esc(n.name)}">
    <div class="exi" style="background-image:url('${esc(thumbSrc(n.name,im))}')"></div>
    <div class="exk">${esc(EXKIND[im.kind]||im.kind)}</div>
    <div class="exb"><h4><i>${esc(n.name)}</i></h4>
      <div class="exg">${[g,p&&p.name!==g?p.name:""].filter(Boolean).map(esc).join(" · ")}</div>
      <div class="exa">${expAge(n)}</div>
      <p>${esc(n.sum||"")}</p></div></a>`}
function expMore(){const el=$("#exgrid");if(!el)return;const L=EXP.list,next=L.slice(EXP.n,EXP.n+EXPN);EXP.n+=next.length;
  el.insertAdjacentHTML("beforeend",next.map(expCard).join(""));
  $("#exn").textContent=`${EXP.n} of ${L.length} genera`;
  $("#exmore").style.display=EXP.n<L.length?"":"none";
  if(!L.length)el.innerHTML=`<p class="note">No genus with a picture matches these filters.</p>`}
function renderExplore(){
  const all=ALL.filter(n=>n.type==="genus"&&n.ficha&&expImg(n)&&n.sp!==0);
  const groups=[...new Set(all.map(expGroup).filter(Boolean))].sort();
  const pers=TS().filter(t=>t.type==="period"&&all.some(n=>n.fad!=null&&n.fad>t.top&&(n.lad??n.fad)<t.base)).sort((a,b)=>b.base-a.base);
  $("#view").innerHTML=`<div class="xl exwrap"><div class="crumbs"><a href="#index">Index</a> › Explore</div>
    <h2>Explore</h2><p class="note">Genera with a full entry and a picture, with their group, age and the opening line of the entry. The order is drawn at random each time, weighted towards well-known and unusual genera.</p>
    <div class="ixbar"><label class="note" for="exgrp">Group</label><select id="exgrp"><option value="">All groups</option>${groups.map(g=>`<option${g===EXP.grp?" selected":""}>${esc(g)}</option>`).join("")}</select>
      <label class="note" for="exper">Period</label><select id="exper"><option value="">Any time</option>${pers.map(t=>`<option${t.name===EXP.per?" selected":""}>${esc(t.name)}</option>`).join("")}</select>
      <span class="seg">${[["all","All"],["extinct","Extinct"],["living","Living"]].map(([k,l])=>`<button data-l="${k}" class="${EXP.life===k?"on":""}">${l}</button>`).join("")}</span>
      <button id="exshuf" class="ixbtn" title="Draw a new order">Shuffle</button><span id="exn" class="note"></span></div>
    <div id="exgrid" class="exgrid"></div><div class="exfoot"><button id="exmore" class="ixbtn">Show more</button></div></div>`;
  const redo=()=>{EXP.key=[EXP.grp,EXP.per,EXP.life].join("|");expShuffle();$("#exgrid").innerHTML="";expMore()};
  $("#exgrp").onchange=e=>{EXP.grp=e.target.value;redo()};
  $("#exper").onchange=e=>{EXP.per=e.target.value;redo()};
  document.querySelectorAll(".exwrap [data-l]").forEach(b=>b.onclick=()=>{EXP.life=b.dataset.l;document.querySelectorAll(".exwrap [data-l]").forEach(x=>x.classList.toggle("on",x===b));redo()});
  $("#exshuf").onclick=redo;$("#exmore").onclick=expMore;
  // coming back from an entry keeps the same cards; otherwise deal a new hand
  const key=[EXP.grp,EXP.per,EXP.life].join("|");if(!EXP.list||EXP.key!==key){EXP.key=key;expShuffle()}
  const shown=Math.max(EXP.n,EXPN);EXP.n=0;while(EXP.n<shown&&EXP.n<EXP.list.length)expMore();if(!EXP.list.length)expMore();
  // load the next batch when the end of the grid comes into view
  const v=$("#view");v.onscroll=()=>{if(view!=="explore")return;const m=$("#exmore");if(m&&m.style.display!=="none"&&v.scrollTop+v.clientHeight>v.scrollHeight-400)expMore()};
}
