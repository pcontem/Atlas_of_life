/* Atlas of Life — Shared state, helpers, routing between views. */
/* geological time: ICS chart v2024/12 (D.timescale, from PBDB), Hadean to Holocene */
const TS=()=>(D&&D.timescale)||[];
const ivAt=(ma,type)=>TS().find(t=>t.type===type&&ma<=t.base&&ma>t.top)||TS().find(t=>t.type===type&&ma<=t.base&&ma>=t.top);
const TICKS=[0.01,0.02,0.05,0.1,0.2,0.5,1,2,5,10,20,25,50,100,200,250,500,1000];
// the two rows of time units to draw for a window of `span` Myr (coarse above, fine below)
const tsLevels=span=>span>1500?["eon","era"]:span>400?["era","period"]:span>60?["period","epoch"]:["epoch","age"];
// SVG: two labelled rows of ICS units between A (older, Ma) and B (younger), x = Ma→px; returns {svg,fine}
function tsRows(A,B,x,y=0,h=18,fs=1,levels){let s="";const lv=levels||tsLevels(A-B),rows=[];
  lv.forEach((type,r)=>{const units=TS().filter(t=>t.type===type&&t.base>B&&t.top<A);rows.push(units);
    for(const t of units){const a=Math.min(t.base,A),b=Math.max(t.top,B),w=x(b)-x(a),yy=y+r*h,lab=w>t.name.length*6.2*fs+6?t.name:w>22*fs&&t.name.length>3?t.name.slice(0,3)+"…":"";
      s+=`<rect x="${x(a)}" y="${yy}" width="${w}" height="${h}" fill="${t.color}" stroke="#0f1318" stroke-width=".6"><title>${esc(t.name)} (${t.type}) ${fmtMa(t.base)}–${fmtMa(t.top)}</title></rect>`+
        (lab?`<text x="${x(a)+w/2}" y="${yy+h*0.68}" font-size="${(r?10:11)*fs}" text-anchor="middle" fill="#2b2620" pointer-events="none">${esc(lab)}</text>`:"")}});
  return{svg:s,fine:rows[rows.length-1]}}
function tsTicks(A,B,x,y,y0,y1,fs=1){const st=TICKS.find(v=>(A-B)/v<=12)||1000;let s="";
  for(let v=Math.ceil(B/st)*st;v<=A+1e-9;v+=st){const vv=+v.toFixed(3);s+=`<line x1="${x(vv)}" x2="${x(vv)}" y1="${y0}" y2="${y1}" stroke="#fff" opacity=".08"/><text x="${x(vv)}" y="${y}" font-size="${9.5*fs}" text-anchor="middle" fill="#a3acb7">${vv} Ma</text>`}
  return s}
let D,LIFE,byId={},byName={},children={},open=new Set(["vida"]),cur=null,view="tree";
const $=s=>document.querySelector(s);
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const fmtMa=v=>v==null?"?":(v>=10?v.toFixed(1).replace(/\.0$/,""):v.toFixed(2))+" Ma";
// [name, base, top, colour] of the period containing `ma` (colour used for genus bars)
const era=ma=>{const p=ivAt(ma,"period")||ivAt(ma,"era")||ivAt(ma,"eon");return p?[p.name,p.base,p.top,p.color]:["",0,0,"#9a9184"]};
const imgKey=(g,k)=>"img/"+g.replace(/[^A-Za-z]/g,"")+"_"+k+".webp";
// images live in the media store: D.media_base is "" (files served with the site) or the public
// address of the Cloudflare R2 bucket (media/config.json → build.py); "?localmedia" in the address forces the
// copies served with the site (tests, previews)
const LOCALMEDIA=/[?&]localmedia\b/.test(location.search);
const MB=()=>LOCALMEDIA?"":(D&&D.media_base)||"";
const imgPath=(g,im)=>im.local||imgKey(g,im.kind);
const imgSrc=(g,im)=>MB()+imgPath(g,im);
const thumbSrc=(g,im)=>MB()+"img/thumb/"+imgPath(g,im).slice(4);/* 240-px copy made by scripts/media.py, for lists, cards and maps *//* gallery images carry their own local path */
/* representative picture of a genus: a photograph (living genera) before a life restoration (owner, 2026-11-28) */
const repImg=g=>{const I=g.images||[];return I.find(i=>i.kind==="photo")||I.find(i=>i.kind==="life"&&i.review!=="outdated")||I.find(i=>i.kind==="life")||I[0]};
const silSrc=s=>s?MB()+"sil/"+s.page.split("/images/")[1]+".webp":null;


function init(){
  const cl={},gn={};D.clades.forEach(c=>cl[c.id]=c);D.genera.forEach(g=>gn[g.name]=g);
  for(const[id,name,parent,st,note,k,f]of LIFE){const n={id,name,parent:parent||null,status:st,note,type:k==="c"?"clade":"genus",ficha:!!f};
    if(f)Object.assign(n,k==="c"?cl[id]:gn[id]);n.parent=parent||null;n.id=id;byId[id]=n;children[id]=[]}
  for(const n of Object.values(byId))if(n.parent)children[n.parent].push(n.id);
  for(const k in children)children[k].sort((a,b)=>{const A=byId[a],B=byId[b];return (A.type===B.type?0:A.type==="clade"?-1:1)||A.name.localeCompare(B.name)});
  const stat=id=>{const n=byId[id];if(n.type==="genus")return{g:1,fad:n.fad??null,lad:n.lad??null,cc:n.formations?n.formations.map(f=>f.country):[],e:n.status==="e"?1:0};
    let s={g:0,fad:0,lad:999,cc:new Set(),e:0};for(const k of children[id]){const t=stat(k);s.g+=t.g;s.e+=t.e;if(t.fad!=null){s.fad=Math.max(s.fad,t.fad);s.lad=Math.min(s.lad,t.lad)}t.cc.forEach(c=>s.cc.add(c))}
    if(!s.fad){s.fad=null;s.lad=null}n.stat=s;return{...s,cc:[...s.cc]}};
  stat("vida");
  const names=new Map();Object.values(byId).forEach(n=>{const k=n.name.toLowerCase();if(!byName[k])byName[k]=n.id;names.set(n.name,1)});
  $("#names").innerHTML=[...names.keys()].map(n=>`<option value="${esc(n)}">`).join("");
  initSearch();
  // one navigation bar (owner, 2026-12-19): Home · Explore · Tree of life · Map · Timeline · Formations · Index · About
  document.querySelectorAll("nav.mainnav button").forEach(b=>b.onclick=()=>{const v=b.dataset.v;location.hash=v==="home"?"vida":v==="clado"?"tree-of-life":v});
  const bt=$('nav.mainnav [data-v="biota"]');if(bt&&!(D.formations||[]).length)bt.style.display="none";
  drawStrat();
  addEventListener("hashchange",route);route();
}
function drawStrat(){const el=$(".strat");if(!el)return;
  const ps=TS().filter(t=>t.type==="period"),pre=TS().filter(t=>t.type==="eon"&&t.base>538.9);
  el.innerHTML=[...pre.sort((a,b)=>b.base-a.base).map(t=>[t,14]),...ps.sort((a,b)=>b.base-a.base).map(t=>[t,Math.max(3,t.base-t.top)])]
    .map(([t,w])=>`<span style="flex:${w} 1 0;background:${t.color}" title="${esc(t.name)}"></span>`).join("")}
function route(){
  const h=decodeURIComponent(location.hash.slice(1));
  if(h==="time"||h==="tree-of-life/time"){view="clado";CL.layout("time");CL.tmode("tree")}else if(h==="tree-of-life/diversity"){view="clado";CL.layout("time");CL.tmode("div")}else if(["excluded","about","index","explore","biota","formations"].includes(h)){view=h}else if(h.startsWith("biota/")){view="biota";BT.focus(h.slice(6))}else if(h.startsWith("formation/")){view="formation";curF=h.slice(10)}else if(h==="tree-of-life"||h==="cladogram"){view="clado"}else{view="tree";cur=byId[h]?h:(cur||"vida");reveal(cur)}
  // entry pages keep the outline of the tree beside them; every other view uses the full width
  const entry=view==="tree"&&cur!=="vida",full=!entry;
  document.querySelector("main").classList.toggle("full",full);
  document.querySelector("main").classList.toggle("wide",view==="clado"||view==="biota");
  const tab=view==="tree"?(cur==="vida"?"home":""):{formation:"formations",excluded:"about",clado:"clado"}[view]||view;
  document.querySelectorAll("nav.mainnav button").forEach(b=>b.classList.toggle("on",b.dataset.v===tab));
  if(entry)renderSide();
  ({tree:()=>renderFicha(cur),clado:()=>CL.render(cur||"vida"),biota:renderBiota,formation:()=>renderFormation(curF),index:renderIndex,explore:renderExplore,formations:renderFormations,excluded:()=>{renderExcluded();aboutTabs("excluded")},about:()=>{renderAbout();aboutTabs("about")}})[view]();
  $("#view").scrollTop=0;
}
// full genus entries are loaded on demand (site/g/<Name>.json); the index in data.json has what lists and maps need
const GLOAD={};
function loadGenus(id){const n=byId[id];if(!n||n.type!=="genus"||!n.ficha||n.full)return Promise.resolve(n);
  return GLOAD[id]=GLOAD[id]||fetch(`g/${encodeURIComponent(id)}.json`).then(r=>{if(!r.ok)throw r.status;return r.json()})
    .then(d=>{Object.assign(n,d,{full:true});return n}).catch(e=>{delete GLOAD[id];throw e})}
// taxa of a place, grouped by volume (Pterosauria, Dinosauria…) and then by parent clade; collapsible <details>.
// Small lists (≤ 12 taxa) open fully; larger ones open the volumes but close the clade groups (counts shown).
// Taxa of a place (Biota card, formation entry) are grouped by the tree of life, not by the volume that brought them in
// (owner, 2026-12-13). The list is split into the subclades of the clade that holds them all, and every group of more
// than 12 taxa is split again the same way, so the groups nest like the tree (at most 4 levels: below that, the groups
// of up to 12 are listed side by side). Each group is named by the least inclusive clade holding its members; genera
// sitting directly in a clade that is split stay under that clade's name. A subclade holding nearly all the taxa of its
// group (95 %, or all but two) adds a level without telling much: its subgroups take its place inside the group.
function taxonTree(gs){
  const P=new Map(gs.map(g=>[g,path(g.id||g.name).slice(0,-1).map(n=>n.id)]));
  const lca=ms=>{let a=P.get(ms[0]);for(const g of ms){const b=P.get(g);let i=0;while(i<a.length&&i<b.length&&a[i]===b[i])i++;a=a.slice(0,i)}return a.length?a[a.length-1]:null};
  const subs=G=>{const d=P.get(G.ms[0]).indexOf(G.node),by={},here=[];
    for(const g of G.ms){const c=P.get(g)[d+1];c?(by[c]=by[c]||[]).push(g):here.push(g)}
    const out=Object.values(by).map(ms=>({node:lca(ms),ms,kids:[]}));if(here.length)out.push({node:G.node,ms:here,kids:[],here:1});return out};
  const most=(K,n)=>K.ms.length>=0.95*n||n-K.ms.length<=2;
  const grow=G=>{if(G.ms.length<=12||G.here)return G;let ks=subs(G);if(ks.length<2)return G;
    for(let k;(k=ks.find(K=>!K.here&&most(K,G.ms.length)));){const s=subs(k);if(s.length<2)break;ks.splice(ks.indexOf(k),1,...s)}
    G.kids=ks.map(grow);return G};
  const leaves=G=>G.kids.length?G.kids.flatMap(leaves):[G];
  const cap=(G,d)=>{if(d>=4)G.kids=G.kids.flatMap(leaves);else G.kids.forEach(K=>cap(K,d+1));return G};
  const T={node:lca(gs),ms:gs,kids:[]};if(gs.length<2)return T;
  let top=subs(T).map(grow);
  for(let k;(k=top.find(K=>K.kids.length&&most(K,gs.length)));)top.splice(top.indexOf(k),1,...k.kids);
  T.kids=top;T.kids.forEach(K=>cap(K,1));return T}
function taxaBlock(gs,tile,gridClass){const big=gs.length>12,nm=G=>byId[G.node]?byId[G.node].name:"—";
  const cnt=(a,b)=>b.ms.length-a.ms.length||nm(a).localeCompare(nm(b));
  const grid=ms=>`<div class="${gridClass}">${ms.slice().sort((a,b)=>a.name.localeCompare(b.name)).map(tile).join("")}</div>`;
  const peek=ms=>big?" · "+ms.slice(0,3).map(g=>"<i>"+esc(g.name)+"</i>").join(", ")+(ms.length>3?"…":""):"";
  const box=(cls,open,title,ms,body)=>`<details class="${cls}"${open?" open":""}><summary>${esc(title)} <span class="note">${ms.length}${open?"":peek(ms)}</span></summary>${body}</details>`;
  const leaf=G=>{const o={};for(const g of G.ms){const p=byId[g.parent],k=p?p.name:"—";(o[k]=o[k]||[]).push(g)}
    const ps=Object.entries(o).sort((a,b)=>b[1].length-a[1].length||a[0].localeCompare(b[0]));
    return ps.length===1&&ps[0][0]===nm(G)?grid(G.ms):ps.map(([k,v])=>box("tgrp",!big,k,v,grid(v))).join("")};
  const body=G=>G.kids.length?G.kids.slice().sort(cnt).map(K=>box("tgrp tsub",!big,nm(K),K.ms,body(K))).join(""):leaf(G);
  const T=taxonTree(gs);
  return T.kids.length?T.kids.slice().sort(cnt).map(K=>box("tvol",true,nm(K),K.ms,body(K))).join(""):leaf(T)}
/* ---------- review status and contributions (CONTRIBUTING.md) ---------- */
const REPO="https://github.com/pcontem/Atlas_of_life";
const issueUrl=(tpl,entry,title)=>`${REPO}/issues/new?template=${tpl}&entry=${encodeURIComponent(entry)}&title=${encodeURIComponent(title+entry)}`;
// header badge: checked (who reviewed and who confirmed), or draft (AI-drafted or human draft)
function curBadge(c){if(!c)return"";
  if(c.status==="checked"){const r=(c.reviews||[]).filter(r=>r.verdict==="accepted"&&(r.scope||[]).includes("all")).pop()||{};
    return `<span class="badge ok" title="Checked against its sources by ${esc(r.by)} on ${esc(r.on)}, confirmed by ${esc(r.confirmed_by)} on ${esc(r.confirmed_on)}">✓ Checked · ${esc(r.by)} &amp; ${esc(r.confirmed_by)}</span>`}
  return c.origin==="ai-draft"?`<span class="badge draft" title="Drafted with AI from the cited sources; not yet checked by a person. Reviews are welcome.">AI draft · not yet reviewed</span>`
    :`<span class="badge draft" title="Written by a contributor; not yet checked by a second person.">Draft · not yet reviewed</span>`}
// card at the end of an entry: review history + links to propose a correction / a review / an image
function curCard(c,entry,isGenus){c=c||{};const rv=c.reviews||[];
  const row=r=>`<li><b>${esc(r.by)}</b>, ${esc(r.on)} — ${esc(r.verdict)} <span class="note">(${esc((r.scope||[]).join(", "))})</span>${r.confirmed_by?` · confirmed by <b>${esc(r.confirmed_by)}</b>, ${esc(r.confirmed_on)}`:` · <span class="note">awaiting confirmation</span>`}${r.notes?`<div class="note">${esc(r.notes)}</div>`:""}${r.ref?` <a href="${esc(r.ref)}" target="_blank" rel="noopener">discussion</a>`:""}</li>`;
  return `<div class="card rvcard"><h3>Review &amp; contribute</h3>
    <p class="note" style="margin-top:0">${c.status==="checked"?"This entry was checked against its sources by one reviewer and confirmed by a second.":c.origin==="ai-draft"?"This entry was drafted with AI from the cited sources and has not yet been checked by a person.":"This entry has not yet been checked by a second person."}
    Anyone can propose a correction; reviewers record what they checked, and every review is confirmed by another reviewer.</p>
    ${rv.length?`<ul class="rvlist">${rv.map(row).join("")}</ul>`:`<p class="note">No reviews yet.</p>`}
    <div class="rvbtns"><a class="rvb" href="${issueUrl("correction.yml",entry,"Correction: ")}" target="_blank" rel="noopener">✎ Suggest a correction</a>
      <a class="rvb" href="${issueUrl("review.yml",entry,"Review: ")}" target="_blank" rel="noopener">☑ Submit a review</a>
      ${isGenus?`<a class="rvb" href="${issueUrl("image.yml",entry,"Image: ")}" target="_blank" rel="noopener">▣ Review or suggest an image</a>`:""}
      ${c.src?`<a class="rvb" href="${REPO}/edit/main/${c.src}" target="_blank" rel="noopener" title="Opens this entry's file in GitHub's editor; saving proposes the change as a pull request (needs a GitHub account)">✍ Edit this entry</a>`:""}
      <a class="rvb sub" href="${REPO}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">How reviewing works</a></div></div>`}
function go(id){if(view==="excluded"&&byId[id]){cur=id;renderExcluded();aboutTabs("excluded");renderSide()}else location.hash=id}
function path(id){const p=[];let n=byId[id];while(n){p.unshift(n);n=byId[n.parent]}return p}
function reveal(id){path(id).forEach(n=>{if(n.type==="clade")open.add(n.id)})}
