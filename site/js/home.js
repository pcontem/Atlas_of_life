/* Atlas of Life — start page (the root of the tree, "Life"): an introduction to life on Earth with
   pictures of very different groups. Content and credits come from entries/home.yaml (D.home).
   Group pages (entries/pages/<node>.yaml, D.pages) use the same layout for one group: they are drawn on top of
   that node's entry, which follows below with its classification, subgroups and genera. */
const hLic=i=>i.license_url?`<a href="${esc(i.license_url)}" target="_blank" rel="noopener">${esc(i.license)}</a>`:esc(i.license);
const hCredit=i=>`${esc(i.artist)}, ${hLic(i)}, <a href="${esc(i.page)}" target="_blank" rel="noopener">Wikimedia Commons</a>`;
const hHas=i=>i&&i.local;
function hCards(groups,count){return `<div class="hgroups">${groups.map(g=>{const ok=g.node&&byId[g.node],n=ok&&count(g.node);
  return `<div class="hg${ok?"":" nolink"}"${ok?` onclick="go('${g.node}')" title="Open ${esc(g.label)}"`:""}>
    ${hHas(g.image)?`<div class="hgi" style="background-image:url('${esc(thumbSrc("",g.image))}')"></div>`:`<div class="hgi"></div>`}
    <div class="hgt"><b>${esc(g.label)}</b>${n?`<span class="note">${n.toLocaleString("en")} ${n===1?"genus":"genera"} in the tree</span>`:""}${hHas(g.image)?`<small>${esc(g.image.caption)}</small>`:""}</div></div>`}).join("")}</div>`}
function hCreditsCard(h){const pics=[h.hero,...(h.groups||[]).map(g=>g.image)].filter(hHas);
  return `<div class="card" style="margin-top:22px"><h3>Sources</h3><ol class="src">${h.sources.map(s=>`<li><span class="kind">${esc(s.kind)}</span>${esc(s.text)}${s.url?` <a href="${esc(s.url)}" target="_blank" rel="noopener">link</a>`:""}</li>`).join("")}</ol>
      ${pics.length?`<h3 style="margin-top:14px">Picture credits</h3><ul class="hcred">${pics.map(i=>`<li><b>${esc(i.caption)}</b> — ${hCredit(i)}</li>`).join("")}</ul>`:""}</div>`}
function hHero(i){return hHas(i)?`<figure class="hhero"><img src="${esc(MB()+i.local)}" alt="${esc(i.caption)}"><figcaption>${esc(i.caption)}. ${hCredit(i)}.</figcaption></figure>`:"<div></div>"}
function renderHome(){const h=D.home;
  const ng=D.genera.length,nf=(D.formations||[]).length,nt=Object.keys(byId).length;
  const count=id=>byId[id]&&byId[id].stat?byId[id].stat.g:0;
  const hero=hHas(h.hero)?`<img src="${esc(MB()+h.hero.local)}" alt="${esc(h.hero.caption)}"><p class="hcap">${esc(h.hero.caption)} · ${hCredit(h.hero)}</p>`:"";
  const cards=(h.groups||[]).map(g=>{const ok=g.node&&byId[g.node],n=ok&&count(g.node);
    return `<a class="hg2${ok?"":" nolink"}"${ok?` onclick="go('${g.node}')" title="Open ${esc(g.label)}"`:""}>${hHas(g.image)?`<img src="${esc(thumbSrc("",g.image))}" alt="${esc(g.image.caption)}" loading="lazy">`:""}
      <span class="t"><b>${esc(g.label)}</b><small>${n?`${n.toLocaleString("en")} ${n===1?"genus":"genera"} in the tree`:hHas(g.image)?esc(g.image.caption):""}</small></span></a>`}).join("");
  $("#view").innerHTML=`<div class="home2">
    <section class="hhero2">${hero}<div class="hpanel"><p class="hkick">${esc(h.kicker||"An encyclopedia of life through deep time")}</p><h2>${esc(h.title)}</h2><p class="lead">${esc(h.lead)}</p>
      <button class="hbtn pri" onclick="location.hash='explore'">Start exploring</button><button class="hbtn" onclick="location.hash='tree-of-life'">Tree of life</button><button class="hbtn" onclick="location.hash='biota'">Travel through time</button></div></section>
    <div class="hbody"><div class="hstats"><div><b>${nt.toLocaleString("en")}</b><span>taxa in the tree</span></div><div><b>${ng.toLocaleString("en")}</b><span>genera with full entries</span></div><div><b>${nf.toLocaleString("en")}</b><span>geological formations</span></div>
      <div style="flex:1 1 380px">${h.intro.map(t=>`<p style="margin:0 0 10px;color:var(--ink2)">${esc(t)}</p>`).join("")}</div></div>
    <h3 class="hsec">The diversity of life</h3><div class="hgroups2">${cards}</div>
    ${hCreditsCard(h)}</div></div>`}
// group page on top of the entry of `id` (called by renderFicha after the entry is drawn)
function groupPage(id){const h=D.pages&&D.pages[id],v=$("#view");if(!h||!v)return;
  let taxa=0,full=0,gen=0;(function r(k){(children[k]||[]).forEach(c=>{taxa++;const n=byId[c];if(n.type==="genus"){gen++;if(n.ficha)full++}r(c)})})(id);
  const count=k=>byId[k]&&byId[k].stat?byId[k].stat.g:0;
  const entry=v.innerHTML;
  v.innerHTML=`<div class="home gpage">${crumbs(id)}
    <h2>${esc(h.title)}</h2>${curBadge(h.cur)}<p class="lead">${esc(h.lead)}</p>
    <div class="hgrid"><div>${h.intro.map(t=>`<p>${esc(t)}</p>`).join("")}
      <div class="hgo"><button onclick="document.getElementById('gentry').scrollIntoView({behavior:'smooth'})">Classification and genera</button><button onclick="location.hash='tree-of-life'">Open in the tree of life</button><button onclick="location.hash='tree-of-life/time'">Through time</button></div>
      ${taxa?`<div class="stat hstat"><div><b>${taxa.toLocaleString("en")}</b><span>taxa below it in the tree</span></div><div><b>${gen.toLocaleString("en")}</b><span>genera in the tree</span></div><div><b>${full.toLocaleString("en")}</b><span>genera with full entries</span></div></div>`:""}</div>
      ${hHero(h.hero)}</div>
    ${(h.groups||[]).length?`<h3 class="hsec">Inside ${esc(h.title)}</h3>${hCards(h.groups,count)}`:""}
    </div><div id="gentry" class="under-page">${entry}</div>
    <div class="home gpage gfoot">${hCreditsCard(h)}</div>`}
