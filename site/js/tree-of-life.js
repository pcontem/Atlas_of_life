/* Atlas of Life — Tree of life view (D3). An outline of the classification, not a cladogram.
   Two layouts (owner, 2026-12-19), same selection and open groups:
   - "grow": the tree grows from the ground up, in levels (one level per rank of nesting); every branch is as thick as the
     number of genera it carries, so the trunk is the group at the root and the twigs are single genera; genera with an
     entry show their picture in a round medallion, names slanted above the tips; each first subdivision keeps one colour.
   - "time": rows like the outline, the horizontal axis is geological time (ICS chart): every genus is a bar from its first
     to its last record, every group's node sits just before its oldest member; the axis fits the open groups; genera
     without dates keep their row, marked "undated". */
const CL=(()=>{let svg,g,zoom,t=null,sel=null,layout="grow",vroot="vida";
  const PAL=["#8fc7b5","#d39a6a","#c9b98a","#9fb4e0","#d78fb0","#a6d84a","#e0c35a","#b9a0e8","#7fc9d9","#e39a8f"];
  const GX=62,GY=200,RH=26;           // grow: horizontal spacing of tips, height of a level; time: row height
  const visTree=id=>{const n=byId[id];if(!(n.type==="clade"&&open.has(id)))return{id,children:null};return{id,children:children[id].map(visTree)}};
  const pic=n=>{if(!n.ficha||!n.images||!n.images.length)return null;const im=typeof repImg==="function"?repImg(n):n.images[0];return im?thumbSrc(n.name,im):null};
  const gcount=n=>n.type==="genus"?1:(n.stat&&n.stat.g)||1;
  const ages=n=>n.type==="genus"?[n.fad??null,n.lad??null]:n.stat?[n.stat.fad,n.stat.lad]:[null,null];
  function render(focusId){
    $("#view").innerHTML=`<div id="cwrap"><svg id="csvg"><defs><clipPath id="cc" clipPathUnits="objectBoundingBox"><circle cx=".5" cy=".5" r=".5"/></clipPath></defs><g id="cg"></g></svg>
      <div class="ctools"><span class="cbox"><input id="csearch" type="search" placeholder="Search a clade or genus…" autocomplete="off" aria-label="Search the tree"><div id="cres"></div></span>
        <span class="lay" role="group" aria-label="Layout"><button data-l="time">Through time</button><button data-l="grow">Growing tree</button></span>
        <button data-a="show" title="Open the selected clade three levels down and collapse the rest">Show</button><button data-a="prune" title="Close every node except the path to the selected one">Prune</button><button data-a="up" title="Widen the view to the parent group">↑ Parent group</button><button data-a="root">Root</button><button data-a="collapse">Collapse all</button></div>
      <div class="chint">Click: select · Double-click: open / close a group · Search or Show: open a clade three levels down · Drag and scroll to move and zoom · Double-click the card to read the entry</div><div id="cinfo"></div></div>`;
    svg=d3.select("#csvg");g=d3.select("#cg");
    zoom=d3.zoom().scaleExtent([0.05,3]).on("zoom",e=>{t=e.transform;g.attr("transform",t)});
    svg.call(zoom).on("dblclick.zoom",null);
    const inp=$("#csearch"),res=$("#cres");let hits=[],hi=0;
    const rank=q=>matches(q,40).sort((x,y)=>{const k=n=>(n.name.toLowerCase().startsWith(q.trim().toLowerCase())?0:2)+(n.type==="clade"?0:1);return k(x)-k(y)}).slice(0,12);
    const show=()=>{const q=inp.value;hits=rank(q);hi=0;
      res.innerHTML=hits.map((n,i)=>`<div class="sr${i===hi?" on":""}" data-id="${n.id}">${n.type==="genus"?"<i>"+esc(n.name)+"</i>":esc(n.name)}${n.ficha?' <span class="fb">entry</span>':""}<small>${n.type==="clade"?"clade · "+n.stat.g+" genera":"genus"} · in ${esc(parentName(n))}</small></div>`).join("")
        ||(q.trim().length>=2?`<div class="sr none">No clade or genus matches “${esc(q.trim())}”</div>`:"");
      res.querySelectorAll(".sr[data-id]").forEach(d=>d.onmousedown=e=>{e.preventDefault();pick(d.dataset.id)})};
    const pick=id=>{inp.value=byId[id].name;res.innerHTML="";inp.blur();isolate(id)};
    inp.addEventListener("input",show);inp.addEventListener("blur",()=>setTimeout(()=>res.innerHTML="",150));
    inp.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();const q=inp.value.trim();if(q.length<2)return;const id=hits.length?hits[hi].id:(rank(q)[0]||{}).id;if(id)pick(id);return}
      if(e.key==="Escape"){res.innerHTML="";return}if(!hits.length)return;
      if(e.key==="ArrowDown")hi=Math.min(hi+1,hits.length-1);else if(e.key==="ArrowUp")hi=Math.max(hi-1,0);else return;
      e.preventDefault();res.querySelectorAll(".sr[data-id]").forEach((d,i)=>d.classList.toggle("on",i===hi))});
    const setLay=()=>document.querySelectorAll(".lay button").forEach(b=>b.classList.toggle("on",b.dataset.l===layout));setLay();
    document.querySelectorAll(".lay button").forEach(b=>b.onclick=()=>{if(layout===b.dataset.l)return;layout=b.dataset.l;setLay();draw();fit(viewRoot())});
    document.querySelectorAll(".ctools button[data-a]").forEach(b=>b.onclick=()=>{const a=b.dataset.a,id=sel||cur||"vida";
      if(a==="collapse"){open=new Set(["vida"]);vroot="vida";draw();fit("vida")}else if(a==="root"){vroot="vida";draw();fit("vida")}
      else if(a==="prune")prune();else if(a==="show"){if(byId[id])isolate(id)}
      else if(a==="up"){const p=byId[vroot]&&byId[vroot].parent;if(p){vroot=p;sel=p;cur=p;draw();fit(p);info(p)}}});
    if(focusId&&byId[focusId]&&(focusId!=="vida"||open.size<=1)){isolate(focusId)}else{draw();if(t)svg.call(zoom.transform,t);else fit(vroot);if(sel)info(sel)}
  }
  // the tree is drawn from one group (the searched or shown clade; "↑ Parent" widens it; Root shows the whole tree),
  // so the screen is the group and its branches, not a long trunk of ancestors
  function viewRoot(){if(!byId[vroot])vroot="vida";open.add(vroot);return vroot}
  let pos={};
  function draw(){g.selectAll("*").remove();pos={};
    const rootId=viewRoot(),root=d3.hierarchy(visTree(rootId));
    // colour: the first subdivision below the root carries one colour down to its tips
    root.children&&root.children.forEach((c,i)=>c.each(d=>d.col=PAL[i%PAL.length]));root.col="#ece7dc";
    layout==="grow"?drawGrow(root):drawTime(root)}
  function drawGrow(root){
    d3.tree().nodeSize([GX,GY]).separation((a,b)=>a.parent===b.parent?1:1.4)(root);
    root.each(d=>{d.px=d.x;d.py=-d.depth*GY});
    const W=n=>Math.max(2,Math.min(30,1.6+Math.sqrt(gcount(byId[n.data.id]))*1.5));
    const lk=g.append("g"),nd=g.append("g"),lb=g.append("g");
    // trunk below the root
    const rw=W(root);lk.append("path").attr("d",`M${-rw*0.9},${GY*0.55}C${-rw*0.6},${GY*0.3} ${-rw/2},${GY*0.12} ${-rw/2},0L${rw/2},0C${rw/2},${GY*0.12} ${rw*0.6},${GY*0.3} ${rw*0.9},${GY*0.55}Z`).attr("fill","#8a6f57");
    root.links().forEach(l=>{const s=l.source,c=l.target,w0=W(c),w1=Math.max(1.6,w0*0.72),ym=(s.py+c.py)/2,ty=c.py+(c.children||!pic(byId[c.data.id])?0:22);
      lk.append("path").attr("class","gb").attr("fill",c.col).attr("d",`M${s.px-w0/2},${s.py}C${s.px-w0/2},${ym} ${c.px-w1/2},${ym} ${c.px-w1/2},${ty}L${c.px+w1/2},${ty}C${c.px+w1/2},${ym} ${s.px+w0/2},${ym} ${s.px+w0/2},${s.py}Z`)});
    root.each(d=>{const n=byId[d.data.id],isC=n.type==="clade",closed=isC&&!open.has(n.id)&&children[n.id].length,img=!isC?pic(n):null,tip=!d.children;
      pos[n.id]=[d.px,d.py];
      const el=nd.append("g").attr("class","nd"+(n.id===sel?" sel":"")).attr("transform",`translate(${d.px},${d.py})`).datum(d);
      if(img){el.append("circle").attr("class","c").attr("r",23).attr("fill",n.id===sel?"#e8b04b":d.col);
        el.append("image").attr("href",img).attr("x",-20).attr("y",-20).attr("width",40).attr("height",40).attr("preserveAspectRatio","xMidYMid slice").attr("clip-path","url(#cc)")}
      else el.append("circle").attr("class","c").attr("r",isC?(closed?8:6):4.5).attr("fill",closed||!isC?d.col:"#0f1318").attr("stroke",d.col).attr("stroke-width",2.5);
      el.append("title").text(n.name+(isC?` — ${n.stat.g} genera`:"")+(n.ficha?" — entry available":""));
      const name=(n.status==="e"&&!isC&&!n.ficha?"† ":"")+(n.name.length>30?n.name.slice(0,28)+"…":n.name);
      if(tip){const r=img?28:10;lb.append("text").attr("class","tx"+(isC?" cl":" gn")+(n.id===sel?" on":"")).attr("transform",`translate(${d.px+4},${d.py-r}) rotate(-55)`).text(name+(closed?`  (${n.stat.g})`:""))}
      else lb.append("text").attr("class","tx cl in"+(n.id===sel?" on":"")).attr("x",d.px-12).attr("y",d.py+22).attr("text-anchor","end").text(name+`  ${n.stat.g}`)});
    bind(nd.selectAll("g.nd"))}
  function drawTime(root){
    const leaves=root.leaves();let i=0;root.eachAfter(d=>{if(!d.children){d.row=i++;d.py=d.row*RH}else d.py=(d.children[0].py+d.children[d.children.length-1].py)/2});
    const all=root.descendants(),ag=all.map(d=>ages(byId[d.data.id]));
    const fads=ag.map(a=>a[0]).filter(v=>v!=null),lads=ag.map(a=>a[1]).filter(v=>v!=null);
    let A=fads.length?Math.max(...fads):100,B=lads.length?Math.min(...lads):0;const pad=(A-B||10)*0.06;A+=pad;B=Math.max(0,B-pad*0.3);
    const WT=Math.max(900,Math.min(2400,leaves.length*8+700)),x=v=>(A-v)/(A-B)*WT,H=Math.max(1,leaves.length)*RH;
    const bg=g.append("g"),lk=g.append("g"),nd=g.append("g");
    const top=tsRows(A,B,x,-58,20,1.4);bg.html(top.svg);
    (top.fine||[]).forEach((u,k)=>{const a=x(Math.min(u.base,A)),b=x(Math.max(u.top,B));bg.append("rect").attr("x",a).attr("y",-16).attr("width",b-a).attr("height",H+16).attr("fill",u.color).attr("opacity",k%2?0.08:0.14)});
    if(A>66&&B<66)bg.append("line").attr("x1",x(66)).attr("x2",x(66)).attr("y1",-16).attr("y2",H).attr("stroke","#ff8a7a").attr("stroke-dasharray","4 3");
    bg.append("g").html(tsTicks(A,B,x,H+18,-16,H,1.2));
    // node x: a group sits just before its oldest member; a genus starts at its first record (undated: at its parent)
    root.eachBefore(d=>{const [f]=ages(byId[d.data.id]);d.px=f!=null?x(f)-(d.children?6:0):(d.parent?d.parent.px+8:0)});
    root.links().forEach(l=>lk.append("path").attr("class","lk").attr("stroke",l.target.col).attr("d",`M${l.source.px},${l.source.py}V${l.target.py}H${l.target.px}`));
    all.forEach(d=>{const n=byId[d.data.id],isC=n.type==="clade",closed=isC&&!open.has(n.id)&&children[n.id].length,[f,la]=ages(n);
      pos[n.id]=[d.px,d.py];
      const el=nd.append("g").attr("class","nd"+(n.id===sel?" sel":"")).attr("transform",`translate(${d.px},${d.py})`).datum(d);
      if(d.children){el.append("circle").attr("class","c").attr("r",4).attr("fill",d.col);
        el.append("text").attr("class","tx cl in").attr("x",-7).attr("y",-6).attr("text-anchor","end").text(n.name)}
      else{const w=f!=null&&la!=null?Math.max(4,x(la)-x(f)):0;
        if(w)el.append("rect").attr("class","bar").attr("y",-5).attr("height",10).attr("rx",5).attr("width",w).attr("fill",n.id===sel?"#e8b04b":closed?d.col:"#ece7dc").attr("opacity",closed?0.75:0.9);
        else el.append("circle").attr("class","c").attr("r",4).attr("fill","none").attr("stroke",d.col);
        el.append("text").attr("class","tx"+(isC?" cl":" gn")+(n.id===sel?" on":"")).attr("x",(w||4)+7).attr("y",4.5)
          .text((n.status==="e"&&!isC&&!n.ficha?"† ":"")+n.name+(closed?`  (${n.stat.g})`:"")+(f==null?"  · undated":""))}
      el.append("title").text(n.name+(f!=null?` · ${fmtMa(f)}–${fmtMa(la)}`:" · undated"))});
    bind(nd.selectAll("g.nd"))}
  function bind(sel_){sel_.on("click",(e,d)=>{e.stopPropagation();const id=d.data.id;if(sel===id)return;sel=id;cur=id;keep(()=>draw());info(id)})
    .on("dblclick",(e,d)=>{e.stopPropagation();const id=d.data.id;sel=id;cur=id;
      if(byId[id].type==="clade"&&children[id].length){open.has(id)?open.delete(id):open.add(id)}keep(()=>draw(),id);info(id)})}
  // redraw without the view jumping: the clicked node stays where it was on screen
  function keep(f,id){const k=id||sel,old=k&&pos[k]?pos[k].slice():null;f();if(old&&pos[k]&&t){svg.call(zoom.translateBy,(old[0]-pos[k][0]),(old[1]-pos[k][1]))}}
  function fit(id){const ids=[];(function r(k){if(!pos[k])return;ids.push(k);if(byId[k].type==="clade"&&open.has(k))children[k].forEach(r)})(id);if(!ids.length)return;
    const xs=ids.map(k=>pos[k][0]),ys=ids.map(k=>pos[k][1]),gr=layout==="grow";
    const x0=Math.min(...xs)-(gr?60:200),x1=Math.max(...xs)+(gr?140:260),y0=Math.min(...ys)-(gr?190:80),y1=Math.max(...ys)+(gr?130:40);
    const r=$("#csvg").getBoundingClientRect(),top=64,W=r.width-40,H=r.height-top-40;
    const k=Math.max(0.05,Math.min(1.1,Math.min(W/(x1-x0||1),H/(y1-y0||1))));
    svg.call(zoom.transform,d3.zoomIdentity.translate(20+(W-(x1-x0)*k)/2-x0*k,top+(H-(y1-y0)*k)/2-y0*k).scale(k))}
  const SHOW_DEPTH=3;
  function isolate(id){const n=byId[id];open=new Set(["vida"]);let p=byId[n.parent];while(p){open.add(p.id);p=byId[p.parent]}
    // open the clade and its subgroups down to SHOW_DEPTH levels below it (owner, 2026-12-04), the rest stays closed
    if(n.type==="clade")(function r(k,d){if(byId[k].type!=="clade"||d>=SHOW_DEPTH)return;open.add(k);children[k].forEach(c=>r(c,d+1))})(id,0);
    vroot=n.type==="clade"?id:(n.parent||"vida");sel=id;cur=id;draw();fit(vroot);info(id)}
  function prune(){const id=sel||cur||"vida";const keep_=new Set(["vida"]);let p=byId[byId[id].parent];while(p){keep_.add(p.id);p=byId[p.parent]}
    if(open.has(id))keep_.add(id);open=keep_;if(!path(id).some(m=>m.id===vroot))vroot="vida";sel=id;cur=id;draw();fit(vroot);info(id)}
  function focus(id){isolate(id)}
  function info(id){const n=byId[id];if(!n)return;const path_=(()=>{const p=[];let m=byId[n.parent];while(m&&p.length<4){p.unshift(m.name);m=byId[m.parent]}return p.join(" › ")})();
    const im=n.ficha&&n.images&&n.images.length?pic(n):null;
    $("#cinfo").innerHTML=`<div class="ci">${im?`<img src="${im}" alt="">`:""}<div><div class="cpath">${esc(path_)}</div><div class="cname">${n.type==="genus"?"<i>":""}${esc(n.name)}${n.type==="genus"?"</i>":""}</div>
      <div class="note">${n.type==="clade"?n.stat.g+" genera":""}${n.ficha&&n.type==="genus"?esc(n.early||"")+" · "+sizeLabel(n):""}${!n.ficha&&n.status?(n.status==="e"?" · extinct":" · living"):""}</div>
      ${n.ficha?`<p style="margin:6px 0 0;font-size:13px">${esc(n.sum)}</p>`:n.note?`<p style="margin:6px 0 0;font-size:13px">${esc(n.note)}</p>`:""}
      <button class="cbtn" onclick="location.hash='${esc(id)}'">Open ${n.ficha?"entry":"page"}</button></div></div>`;
    const card=$("#cinfo .ci");card.title="Double-click to open in the encyclopedia";card.ondblclick=()=>{location.hash=id}}
  function show(id){location.hash="tree-of-life";setTimeout(()=>isolate(id),30)}
  return{render,focus,show,isolate};
})();
