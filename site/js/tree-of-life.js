/* Atlas of Life — Tree of life view (D3). An outline of the classification, not a cladogram.
   Three layouts (owner, 2026-12-19; Timeline view folded into "time", owner, 2026-12-20), same selection and open groups:
   - "grow": the tree grows from the ground up, in levels (one level per rank of nesting); every branch is as thick as the
     number of genera it carries; the genera placed directly in a group stand in one row on a low base branch (a fan,
     slanted names) on its left, and its sub-groups stand higher, stacked in tiers up a central leader (owner, 2026-12-20);
     genera with an entry show their picture in a round medallion; each first subdivision keeps one colour. Below the
     group shown, its ancestors form the trunk down to Life.
   - "time": the outline of the tree as rows (indented names on the left) beside a horizontal ICS time axis fitted to the
     open groups; every genus is a bar from its first to its last record, every group a thinner bar spanning its members;
     the axis stays at the top while the rows scroll; genera without dates keep their row, marked "undated". Two modes
     (owner, 2026-12-21): "Tree + ranges" adds the tree scaled to time (each open group a node at its oldest record, branches
     to its members' first records); "Diversity" shows groups only, as spindles on a vertical time axis, as wide as the number
     of their genera alive at each time, branching from their parent group at their oldest record.
   - "radial" (back by owner's request, 2026-12-20, same scheme as before the redesign): the group drawn sits at the
     centre, one dashed ring per level of nesting, every branch leaves its parent's ring along an arc and runs straight out;
     the tips lie evenly on the outer circle with their names pointing outwards, over coloured sectors, one per open group,
     labelled with the group's name and its number of genera.
   All layouts draw from one group (vroot): the searched or shown clade. The path from Life to it is shown above the
   view, every step clickable, so the root is never lost. */
const CL=(()=>{let svg,g,zoom,t=null,sel=null,layout="grow",vroot="vida",tmode="tree";
  const PAL=["#8fc7b5","#d39a6a","#c9b98a","#9fb4e0","#d78fb0","#a6d84a","#e0c35a","#b9a0e8","#7fc9d9","#e39a8f"];
  const RH=24,LW=340;      // time: row height, width of the name column
  const DX=28,RING=100,RF=22;  // radial: largest name size (tree units), set by the spacing of the tips                  // radial: spacing of the tips on the outer circle, least distance between rings
  // radial order puts open sub-groups first, so the tips that sit directly in each group are contiguous on the circle
  const visTree=id=>{const n=byId[id];if(!(n.type==="clade"&&open.has(id)))return{id,children:null};let ks=children[id];
    if(layout==="radial"){const o=k=>byId[k].type==="clade"&&open.has(k)&&children[k].length;ks=[...ks.filter(o),...ks.filter(k=>!o(k))]}
    // Tree + ranges (owner, 2026-12-21): sub-groups ordered by age, oldest first record at the top, then the genera placed
    // directly in the group, also by age; undated ones last
    if(layout==="time"&&tmode==="tree"){const f=k=>ages(byId[k])[0],l=k=>ages(byId[k])[1],c=k=>byId[k].type==="clade"?0:1;
      ks=[...ks].sort((a,b)=>c(a)-c(b)||(f(a)==null)-(f(b)==null)||(f(b)??0)-(f(a)??0)||(l(b)??0)-(l(a)??0))}
    return{id,children:ks.map(visTree)}};
  const pic=n=>{if(!n.ficha||!n.images||!n.images.length)return null;const im=typeof repImg==="function"?repImg(n):n.images[0];return im?thumbSrc(n.name,im):null};
  const gcount=n=>n.type==="genus"?1:(n.stat&&n.stat.g)||1;
  const ages=n=>n.type==="genus"?[n.fad??null,n.lad??null]:n.stat?[n.stat.fad??null,n.stat.lad??null]:[null,null];
  const label=n=>(n.status==="e"&&n.type==="genus"&&!n.ficha?"† ":"")+n.name;
  function render(focusId){
    $("#view").innerHTML=`<div id="cwrap">
      <div class="ctools"><span class="cbox"><input id="csearch" type="search" placeholder="Search a clade or genus…" autocomplete="off" aria-label="Search the tree"><div id="cres"></div></span>
        <span class="lay" role="group" aria-label="Layout"><button data-l="grow">Growing tree</button><button data-l="radial">Radial</button><button data-l="time">Through time</button></span>
        <span class="lay tmodes" role="group" aria-label="Through time mode"><button data-t="tree" title="The outline as rows, each genus a bar from its first to its last record, joined to its group by time-scaled branches">Tree + ranges</button><button data-t="div" title="Groups only: each a spindle as wide as the number of its genera alive at each time, time running upwards">Diversity</button></span>
        <button data-a="show" title="Open the selected clade three levels down; everything already open stays open">Show</button><button data-a="prune" title="Close every node except the path to the selected one">Prune</button><button data-a="up" title="Widen the view to the parent group">↑ Parent group</button><button data-a="root" title="Show the whole tree from Life">Root</button><button data-a="collapse">Collapse all</button></div>
      <div id="cpath" aria-label="Path from the root"></div>
      <div id="cstage"></div>
      <div class="chint"></div><div id="cinfo"></div></div>`;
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
    document.querySelectorAll(".lay button[data-l]").forEach(b=>b.onclick=()=>{if(layout===b.dataset.l)return;layout=b.dataset.l;t=null;draw(true)});
    document.querySelectorAll(".tmodes button").forEach(b=>b.onclick=()=>{if(tmode===b.dataset.t)return;tmode=b.dataset.t;draw(true)});
    document.querySelectorAll(".ctools button[data-a]").forEach(b=>b.onclick=()=>{const a=b.dataset.a,id=sel||cur||"vida";
      if(a==="collapse"){open=new Set(["vida"]);vroot="vida";grown=false;draw(true)}else if(a==="root"){vroot="vida";grown=true;draw(true)}
      else if(a==="prune")prune();else if(a==="show"){if(byId[id])isolate(id)}
      else if(a==="up"){const p=byId[vroot]&&byId[vroot].parent;if(p)widen(p)}});
    // back from a page with the same selection: the tree as it was left; another selection is added to it
    if(focusId&&byId[focusId]&&!(grown&&(focusId===sel||focusId==="vida"))&&(focusId!=="vida"||open.size<=1)){isolate(focusId)}else{draw(!t);if(sel)info(sel)}
  }
  function viewRoot(){if(!byId[vroot])vroot="vida";open.add(vroot);return vroot}
  function widen(id){crumbAll=false;grown=true;vroot=id;open.add(id);sel=id;cur=id;draw(true);info(id)}
  // path from Life to the group drawn, every step clickable
  let crumbAll=false;
  function crumbs(){const full=path(vroot),cut=!crumbAll&&full.length>10;
    const p=cut?[full[0],null,...full.slice(-7)]:full;
    $("#cpath").innerHTML=p.map((n,i)=>!n?`<a class="more" title="Show the whole path">… ${full.length-8} more</a>`:i===p.length-1?`<b>${esc(n.name)}</b>`:`<a data-id="${n.id}">${esc(n.name)}</a>`).join('<span>›</span>')
      +(p.length>1?"":` <small>the whole tree</small>`);
    $("#cpath").querySelectorAll("a[data-id]").forEach(a=>a.onclick=()=>widen(a.dataset.id));
    const m=$("#cpath a.more");if(m)m.onclick=()=>{crumbAll=true;crumbs()}}
  function draw(refit){viewRoot();crumbs();
    $("#cwrap").classList.toggle("timemode",layout==="time");$("#cwrap").classList.toggle("divmode",layout==="time"&&tmode==="div");
    document.querySelectorAll(".lay button[data-l]").forEach(b=>b.classList.toggle("on",b.dataset.l===layout));
    $(".tmodes").style.display=layout==="time"?"":"none";document.querySelectorAll(".tmodes button").forEach(b=>b.classList.toggle("on",b.dataset.t===tmode));
    $(".chint").textContent=layout==="grow"?"Click: select · Double-click: open / close a group · Drag and scroll to move and zoom · The trunk below leads back to Life"
      :layout==="radial"?"Centred on the group shown · Click: select · Double-click: open / close a group · ↑ Parent group widens the view · Drag and scroll to move and zoom"
      :tmode==="div"?"Groups only, time running upwards · Width = genera alive at each time · Click: select · Double-click: open / close a group"
      :"Click: select · Double-click a group (or click its ▸) to open / close it · Scroll to move along the rows";
    const root=d3.hierarchy(visTree(vroot));
    // colour: the first subdivision below the group drawn carries one colour down to its tips
    root.children&&root.children.forEach((c,i)=>c.each(d=>d.col=PAL[i%PAL.length]));root.col="#ece7dc";
    layout==="grow"?drawGrow(root,refit):layout==="radial"?drawRadial(root,refit):tmode==="div"?drawDiv(root,refit):drawTime(root,refit)}

  /* ---------- growing tree ---------- */
  let pos={};
  // the zoomable SVG shared by the growing tree and the radial tree; true when it had to be (re)made
  function stage(){if($("#csvg"))return false;
    $("#cstage").innerHTML=`<svg id="csvg"><defs><clipPath id="cc" clipPathUnits="objectBoundingBox"><circle cx=".5" cy=".5" r=".5"/></clipPath></defs><g id="cg"></g></svg>`;
    svg=d3.select("#csvg");g=d3.select("#cg");zoom=d3.zoom().scaleExtent([0.05,3]).on("zoom",e=>{t=e.transform;g.attr("transform",t);labelSize()});
    svg.call(zoom).on("dblclick.zoom",null);return true}
  // names stay readable when the view is zoomed out: below the zoom where they would shrink under ~12.5 px on screen they grow
  // in tree units, up to what the spacing of the tips allows (CSS: --tf for names, --ts for the radial sector labels)
  function labelSize(){if(!g||!t)return;const k=t.k,[b,c]=layout==="radial"?[14,RF]:[13,TCAP];
    g.style("--tf",Math.max(b,Math.min(c,12.5/k)).toFixed(1)+"px").style("--ts",Math.max(16,Math.min(24,14/k)).toFixed(1)+"px")}
  // growing tree geometry: level height between nested groups; the tips of a group fan out side by side above it, with
  // slanted names (level height, tip spacing, rise of the fan, largest name size in tree units, height of the base branch,
  // band height of the outlines)
  const GY=340,GX=58,FAN=100,TCAP=20,FB=20,BH=20;
  // a branch with a real thickness: the curve from (x0,y0) to (x1,y1), vertical at both ends, widened along its normal
  // (a ribbon widened sideways thins to a hairline where it runs flat and seems cut off from the root)
  function rib(x0,y0,x1,y1,w0,w1){const ym=(y0+y1)/2,N=18,L=[],R=[];
    for(let i=0;i<=N;i++){const t=i/N,u=1-t,x=(u*u*u+3*u*u*t)*x0+(3*u*t*t+t*t*t)*x1,y=u*u*u*y0+3*u*u*t*ym+3*u*t*t*ym+t*t*t*y1;
      let dx=6*u*t*(x1-x0),dy=3*u*u*(ym-y0)+3*t*t*(y1-ym);const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;
      const w=(w0+(w1-w0)*Math.pow(t,0.8))/2;L.push([x-dy*w,y+dx*w]);R.push([x+dy*w,y-dx*w])}
    const f=p=>p[0].toFixed(1)+","+p[1].toFixed(1);return"M"+L.map(f).join("L")+"L"+R.reverse().map(f).join("L")+"Z"}
  const nameOf=n=>{const l=label(n);return l.length>28?l.slice(0,26)+"…":l};
  const tipText=n=>nameOf(n)+(n.type==="clade"&&!open.has(n.id)&&children[n.id].length?`  (${n.stat.g})`:"");
  // layout (owner, 2026-12-20): all genera placed directly in a group stand in ONE row, at one height: a fan with slanted
  // names on a low side branch at the group's base (on the left). Its sub-groups always stand higher than that row and lead
  // the tree; they may stand at different heights: they are stacked in tiers up the group's central leader, choosing the
  // number of tiers that keeps the block nearest ASP times as tall as it is wide. Blocks are packed against each other's
  // outline (bands of BH units), so the low base branch can tuck under a neighbour. y grows downwards, a block's node at (0,0).
  const GAP=26,LG=36,TIER=40,ASP=0.75;
  const C={add(c,x0,x1,y0,y1){for(let b=Math.floor(y0/BH);b<=Math.floor(y1/BH);b++){const e=c.get(b);if(e){if(x0<e[0])e[0]=x0;if(x1>e[1])e[1]=x1}else c.set(b,[x0,x1])}},
    put(c,o,dx,db){o.forEach(([l,r],b)=>{const k=b+db,e=c.get(k);if(e){if(l+dx<e[0])e[0]=l+dx;if(r+dx>e[1])e[1]=r+dx}else c.set(k,[l+dx,r+dx])})},
    // smallest shift that puts outline o (moved db bands) clear to the right of c, or (left) the largest that puts it to the left
    fitR(c,o,db){let dx=-Infinity;o.forEach(([l],b)=>{const e=c.get(b+db);if(e)dx=Math.max(dx,e[1]+GAP-l)});return dx},
    fitL(c,o,db){let dx=Infinity;o.forEach(([,r],b)=>{const e=c.get(b+db);if(e)dx=Math.min(dx,e[0]-GAP-r)});return dx},
    span(c){let l=Infinity,r=-Infinity,t=0;c.forEach(([a,b],k)=>{l=Math.min(l,a);r=Math.max(r,b);t=Math.min(t,k)});return{w:r-l,h:-t*BH}}};
  function growLayout(root){
    // the base branch: one row of tips, centred over its origin; every slanted name outlined along its slant
    // the genera placed directly in a group: one row of tips at one height (FB+FAN above the node), every tip on its own
    // branch from the group's node; with sub-groups present the row is split in two halves, one on each side of them, so
    // the genera do not look like a group of their own (owner, 2026-12-21). Slanted names outlined along their slant.
    const rowOf=(tips,centre)=>{const o=new Map(),xs=tips.map((t,i)=>centre?(i-(tips.length-1)/2)*GX:i*GX);
      tips.forEach((t,i)=>{const L=tipText(byId[t.data.id]).length*0.52*TCAP,x=xs[i];C.add(o,x-24,x+24,-24,24);
        for(let v=0;v<=L*0.82;v+=BH){const x0=x+v/0.82*0.57;C.add(o,x0-6,x0+26,-24-v-BH,-24-v)}});return{tips,xs,o}};
    const fanOf=d=>{const n=d.lf.length;if(!n)return null;
      if(!d.br.length)return{parts:[{...rowOf(d.lf,true),side:0}]};
      const h=Math.ceil(n/2),parts=[{...rowOf(d.lf.slice(0,h)),side:-1}];if(n>h)parts.push({...rowOf(d.lf.slice(h)),side:1});return{parts}};
    // one arrangement: the sub-groups split into tiers (bottom first), each tier packed left and right of the leader
    function plan(d,tiers){const acc=new Map(),out=new Map(),T=[];let top=0;
      // the leader's lane is kept free over the whole height the tiers can reach (acc: for packing; out: the real outline)
      const H=tiers.length>1?tiers.reduce((a,cs)=>a+GY+TIER+Math.max(...cs.map(c=>c.h)),0):GY;
      C.add(acc,-LG/2,LG/2,-H,0);
      tiers.forEach((cs,r)=>{const a=r?top+TIER:0,h=a+GY,last=r===tiers.length-1;
        // deepest sub-groups (ties: more genera) nearest the leader, shallower ones further out; in the top tier the deepest one stands on the
        // leader itself, continuing the tree's axis
        const byDp=[...cs].sort((p,q)=>q.dp-p.dp||q.ng-p.ng),axis=last?byDp.shift():null,nearR=[],nearL=[];
        if(!axis&&byDp.length===1)(r%2?nearL:nearR).push(byDp[0]);else byDp.forEach((c,i)=>(i%2?nearL:nearR).push(c));
        const right=nearR,left=[...nearL].reverse();
        const ps=[],db=-h/BH;
        const one=(c,side,px)=>{const o=new Map();C.put(o,c.o,0,0);C.add(o,-12,12,0,GY);
          let x=side>0?C.fitR(acc,o,db):C.fitL(acc,o,db);if(!isFinite(x))x=px+40*side;x=side>0?Math.max(x,px+40):Math.min(x,px-40);
          C.put(acc,o,x,db);C.put(out,o,x,db);return x};
        if(axis){const o=new Map();C.put(o,axis.o,0,0);C.add(o,-12,12,0,GY);C.put(acc,o,0,db);C.put(out,o,0,db);ps.push({c:axis,x:0})}
        let px=LG/2-40;right.forEach(c=>{px=one(c,1,px);ps.push({c,x:px})});
        px=-LG/2+40;[...left].reverse().forEach(c=>{px=one(c,-1,px);ps.unshift({c,x:px})});
        T.push({a,h,kids:ps});top=C.span(out).h});
      if(d.fan){const db=-(FB+FAN)/BH;d.fan.parts.forEach(p=>{let x=0;
        if(p.side<0){x=C.fitL(acc,p.o,db);x=Math.min(isFinite(x)?x:-40,-40-p.xs[p.xs.length-1]-30)}
        else if(p.side>0){x=C.fitR(acc,p.o,db);x=Math.max(isFinite(x)?x:40,40)}
        p.x=x;C.put(acc,p.o,x,db);C.put(out,p.o,x,db)})}
      if(T.length>1){const t=T[T.length-1];C.add(out,-LG/2,LG/2,-t.a,0)}
      return{T,acc:out}}
    // closed sub-groups count as sub-groups (they stand with them, above the genera), only genera go in the base row
    const isClade=c=>byId[c.data.id].type==="clade";
    function size(d){const kids=d.children||[];d.br=kids.filter(c=>c.children||isClade(c));d.lf=kids.filter(c=>!c.children&&!isClade(c));
      d.br.forEach(size);d.fan=fanOf(d);
      d.dp=Math.max(d.lf.length?1:0,...d.br.map(c=>c.dp+1));
      // shallow sub-groups in the lower tiers, the deepest at the top, on the axis
      d.ng=gcount(byId[d.data.id]);d.br.sort((p,q)=>p.dp-q.dp||p.ng-q.ng);
      let best=null;
      // closed sub-groups all stand together in the first tier; only open ones are spread over tiers
      const shut=d.br.filter(c=>!c.children),opn=d.br.filter(c=>c.children),no=opn.length,maxT=no>=2?Math.min(6,no):1;
      for(let k=1;k<=maxT;k++){if(!no&&k>1)break;
        const tot=opn.reduce((a,c)=>a+c.w,0),tiers=no?[[]]:[];let acc=0;
        opn.forEach(c=>{if(acc>=tot/k*tiers.length&&tiers.length<k&&tiers[tiers.length-1].length)tiers.push([]);tiers[tiers.length-1].push(c);acc+=c.w});
        if(shut.length){if(tiers.length)tiers[0]=[...shut,...tiers[0]];else tiers.push([...shut])}
        const P=plan(d,tiers),sp=C.span(P.acc),sc=Math.abs(Math.log((sp.h/Math.max(1,sp.w))/ASP))+(k-1)*0.08;
        if(!best||sc<best.sc)best={P,sc,sp}}
      d.L=best.P;d.o=best.P.acc;
      if(d.children){const L=(nameOf(byId[d.data.id]).length+6)*0.55*TCAP;C.add(d.o,-12-L,4,0,40)}
      else{const L=tipText(byId[d.data.id]).length*0.55*TCAP;for(let v=0;v<=L*0.82;v+=BH){const x0=v/0.82*0.57;C.add(d.o,x0-6,x0+26,-10-v-BH,-10-v)}}
      C.add(d.o,-12,12,-12,12);
      const sp=C.span(d.o);d.w=sp.w;d.h=sp.h}
    function place(d,x,y){d.px=x;d.py=y;
      d.L.T.forEach(t=>{t.y=y-t.a;t.kids.forEach(k=>place(k.c,x+k.x,y-t.h))});
      if(d.fan)d.fan.parts.forEach(p=>p.tips.forEach((t,i)=>{t.px=x+p.x+p.xs[i];t.py=y-FB-FAN}))}
    size(root);place(root,0,0)}
  function drawGrow(root,refit){
    refit=stage()||refit;g.selectAll("*").remove();pos={};
    growLayout(root);
    const W=n=>Math.max(2,Math.min(30,1.6+Math.sqrt(gcount(byId[n.data.id]))*1.5));
    const lk=g.append("g"),nd=g.append("g"),lb=g.append("g");
    // trunk: the ancestors of the group drawn, down to Life (the last four, then "…", then Life)
    const anc=path(vroot).slice(0,-1).reverse(),rw=W(root),AY=46;
    let shown=anc.length>6?[...anc.slice(0,4),null,anc[anc.length-1]]:anc;
    const tb=GY*0.35+Math.max(1,shown.length)*AY;
    lk.append("path").attr("d",`M${-rw/2},0L${rw/2},0L${rw*0.8},${tb}L${-rw*0.8},${tb}Z`).attr("fill","#8a6f57");
    lk.append("path").attr("d",`M${-rw*1.6},${tb+14}C${-rw},${tb} ${-rw*0.8},${tb} ${-rw*0.8},${tb-6}L${rw*0.8},${tb-6}C${rw*0.8},${tb} ${rw},${tb} ${rw*1.6},${tb+14}Z`).attr("fill","#8a6f57");
    shown.forEach((n,k)=>{const y=GY*0.35+k*AY,xx=rw*0.7+6;
      const el=nd.append("g").attr("class","anc").attr("transform",`translate(0,${y})`);
      if(!n){el.append("text").attr("class","tx anc").attr("x",xx+6).attr("y",4).text("…");return}
      el.append("circle").attr("r",5).attr("fill","#0f1318").attr("stroke","#c9a77f").attr("stroke-width",2);
      el.append("text").attr("class","tx anc").attr("x",xx+6).attr("y",4).text(n.name);
      el.append("title").text(`${n.name} — ${n.stat?n.stat.g+" genera · ":""}click to widen the view to this group`);
      el.style("cursor","pointer").on("click",e=>{e.stopPropagation();widen(n.id)})});
    pos.__trunk=[0,tb];
    // branches: from each group to its sub-groups (one level up) and up its twigs to the tips; every branch starts with a
    // round joint inside its parent's node, so nothing floats free of the root
    const joint=(x,y,w,col)=>lk.append("circle").attr("cx",x).attr("cy",y).attr("r",w/2).attr("fill",col);
    const Wg=k=>Math.max(2,Math.min(30,1.6+Math.sqrt(k)*1.5)),gsum=a=>a.reduce((s,t)=>s+gcount(byId[t.data.id]),0);
    root.each(d=>{if(!d.children)return;const F=d.fan,T=d.L.T,stemCol=d.col==="#ece7dc"?"#cbb89a":d.col;
      // the leader: straight up from the node to each higher tier of sub-groups, thinner above each tier
      T.forEach((t,r)=>{if(!r)return;const above=gsum(T.slice(r).flatMap(q=>q.kids.map(k=>k.c)));
        lk.append("path").attr("class","gb").attr("fill",stemCol).attr("d",rib(d.px,T[r-1].y,d.px,t.y,Wg(above),Wg(above)*0.9))});
      T.forEach(t=>t.kids.forEach(({c})=>{const w0=W(c),w1=Math.max(1.6,w0*0.72);joint(d.px,t.y,w0,c.col);
        lk.append("path").attr("class","gb").attr("fill",c.col).attr("d",rib(d.px,t.y,c.px,c.py,w0,w1))}));
      if(!F)return;
      // the genera placed directly here: each on its own branch from the node, half on each side of the sub-groups
      F.parts.forEach(p=>p.tips.forEach(t=>{const w0=W(t),w1=Math.max(1.6,w0*0.72),ty=t.py+(pic(byId[t.data.id])?22:0);joint(d.px,d.py,w0,t.col);
        lk.append("path").attr("class","gb").attr("fill",t.col).attr("d",rib(d.px,d.py,t.px,ty,w0,w1))}))});
    root.each(d=>{const n=byId[d.data.id],isC=n.type==="clade",closed=isC&&!open.has(n.id)&&children[n.id].length,img=!isC?pic(n):null,tip=!d.children;
      pos[n.id]=[d.px,d.py];
      const el=nd.append("g").attr("class","nd"+(n.id===sel?" sel":"")).attr("transform",`translate(${d.px},${d.py})`).datum(d);
      if(img){el.append("circle").attr("class","c").attr("r",23).attr("fill",n.id===sel?"#e8b04b":d.col);
        el.append("image").attr("href",img).attr("x",-20).attr("y",-20).attr("width",40).attr("height",40).attr("preserveAspectRatio","xMidYMid slice").attr("clip-path","url(#cc)")}
      else el.append("circle").attr("class","c").attr("r",isC?(closed?8:6):4.5).attr("fill",closed||!isC?d.col:"#0f1318").attr("stroke",d.col).attr("stroke-width",2.5);
      el.append("title").text(n.name+(isC?` — ${n.stat.g} genera`:"")+(n.ficha?" — entry available":""));
      if(tip){const r=img?28:10;lb.append("text").attr("class","tx"+(isC?" cl":" gn")+(n.id===sel?" on":"")).attr("transform",`translate(${d.px+4},${d.py-r}) rotate(-55)`).text(tipText(n))}
      else lb.append("text").attr("class","tx cl in"+(n.id===sel?" on":"")).attr("x",d.px-12).attr("y",d.py+22).attr("text-anchor","end").text(nameOf(n)+`  ${n.stat.g}`)});
    nd.selectAll("g.nd").on("click",(e,d)=>{e.stopPropagation();const id=d.data.id;if(sel===id)return;sel=id;cur=id;keep(()=>draw());info(id)})
      .on("dblclick",(e,d)=>{e.stopPropagation();const id=d.data.id;sel=id;cur=id;
        if(byId[id].type==="clade"&&children[id].length){toggle(id)}keep(()=>draw(),id);info(id)});
    if(refit||!t)fit(vroot);else svg.call(zoom.transform,t)}
  // redraw without the view jumping: the clicked node stays where it was on screen
  function keep(f,id){const k=id||sel,old=k&&pos[k]?pos[k].slice():null;f();if(layout!=="time"&&old&&pos[k]&&t){svg.call(zoom.translateBy,(old[0]-pos[k][0]),(old[1]-pos[k][1]))}}
  function fit(id){const ids=[];(function r(k){if(!pos[k])return;ids.push(k);if(byId[k].type==="clade"&&open.has(k))children[k].forEach(r)})(id);if(!ids.length)return;
    const xs=ids.map(k=>pos[k][0]),ys=ids.map(k=>pos[k][1]);
    const rad=layout==="radial",P=radPad;
    const x0=Math.min(...xs)-(rad?P:220),x1=Math.max(...xs)+(rad?P:300),y0=Math.min(...ys)-(rad?P:200),y1=Math.max(...ys)+(rad?P:Math.min(pos.__trunk[1],GY*0.35+2*46)+30);
    const r=$("#csvg").getBoundingClientRect(),W=r.width-40,H=r.height-40;
    const k=Math.max(0.05,Math.min(1.1,Math.min(W/(x1-x0||1),H/(y1-y0||1))));
    svg.call(zoom.transform,d3.zoomIdentity.translate(20+(W-(x1-x0)*k)/2-x0*k,20+(H-(y1-y0)*k)/2-y0*k).scale(k))}

  /* ---------- radial tree ---------- */
  let radPad=400;
  function drawRadial(root,refit){
    refit=stage()||refit;g.selectAll("*").remove();pos={};
    // circular tree: tips evenly spaced on the outer circle, each internal group on the ring of its level
    const H=Math.max(1,root.height),nl=root.leaves().length,step=Math.max(RING*0.6,nl*DX*1.1/(2*Math.PI)/H),R=H*step;
    d3.cluster().size([2*Math.PI*(nl>1?1-1/nl:1),1]).separation((a,b)=>a.parent===b.parent?1:1.6)(root);
    root.each(d=>{d.y=d.children?d.depth*step:R;d.px=d.y*Math.sin(d.x);d.py=-d.y*Math.cos(d.x);pos[d.data.id]=[d.px,d.py]});
    const P=(a,r)=>`${(r*Math.sin(a)).toFixed(1)},${(-r*Math.cos(a)).toFixed(1)}`;
    // each child's branch leaves its parent's ring along an arc, then runs straight out to its own ring;
    // SVG arcs need the large-arc flag when parent and child are more than half a turn apart
    const elbow=l=>{const s=l.source,c=l.target,da=c.x-s.x;return `M${P(s.x,s.y)}A${s.y},${s.y} 0 ${Math.abs(da)>Math.PI?1:0} ${da>0?1:0} ${P(c.x,s.y)}L${P(c.x,c.y)}`};
    // coloured sectors behind the tip labels: every tip takes the colour of the least inclusive open group that holds it
    const half=Math.PI/Math.max(1,nl);
    let secs=root.descendants().filter(d=>d.children).map(d=>{const tp=d.children.filter(c=>!c.children);if(!tp.length)return null;
      return{id:d.data.id,a0:Math.min(...tp.map(c=>c.x))-half,a1:Math.max(...tp.map(c=>c.x))+half}}).filter(Boolean).sort((a,b)=>a.a0-b.a0);
    if(secs.length<2)secs=[];
    const back=g.append("g"),lk=g.append("g"),nd=g.append("g");
    d3.range(1,H+1).forEach(i=>back.append("circle").attr("class","ring").attr("r",i*step));
    // the coloured band holds the longest tip name at its largest size; sector names sit just outside it
    const longest=d3.max(root.leaves(),d=>Math.min(28,label(byId[d.data.id]).length))||8,band=longest*0.56*RF+34;
    const secLong=d3.max(secs,sc=>byId[sc.id].name.length+5)||0;radPad=band+16+secLong*0.6*22+20;
    const arc=d3.arc().innerRadius(R-8).outerRadius(R+band);
    secs.forEach((sc,i)=>{back.append("path").attr("class","sec").attr("d",arc.startAngle(sc.a0).endAngle(sc.a1)()).attr("fill",PAL[i%PAL.length]).attr("fill-opacity",.3);
      const a=(sc.a0+sc.a1)/2,deg=a*180/Math.PI-90,flip=a>Math.PI,r=R+band+16,n=byId[sc.id];
      if((sc.a1-sc.a0)*r>=11)back.append("text").attr("class","secl").attr("transform",`rotate(${deg}) translate(${r},0)${flip?" rotate(180)":""}`)
        .attr("text-anchor",flip?"end":"start").attr("dy","0.35em").text(n.name+" ("+n.stat.g+")")});
    root.links().forEach(l=>lk.append("path").attr("d",elbow(l)).attr("fill","none").attr("stroke",l.target.col).attr("stroke-width",1.6).attr("stroke-opacity",.85));
    root.each(d=>{const n=byId[d.data.id],isC=n.type==="clade",closed=isC&&!open.has(n.id)&&children[n.id].length,img=!isC?pic(n):null,inner=isC&&open.has(n.id)&&children[n.id].length;
      const el=nd.append("g").attr("class","nd"+(n.id===sel?" sel":"")).attr("transform",`translate(${d.px},${d.py})`).datum(d);
      if(img){el.append("circle").attr("class","c").attr("r",12).attr("fill",d.col);
        el.append("image").attr("href",img).attr("x",-10).attr("y",-10).attr("width",20).attr("height",20).attr("preserveAspectRatio","xMidYMid slice").attr("clip-path","url(#cc)")}
      else el.append("circle").attr("class","c").attr("r",isC?5:3.5).attr("fill",closed||!isC?d.col:"#0f1318").attr("stroke",d.col).attr("stroke-width",isC?1.8:1.2);
      el.append("title").text(n.name+(isC?` — ${n.stat.g} genera`:"")+(n.ficha?" — entry available":""));
      // labels point outwards, never upside down
      const deg=d.x*180/Math.PI-90,flip=d.x>Math.PI,off=img?16:9,name=label(n).length>28?label(n).slice(0,26)+"…":label(n);
      if(inner&&d.depth){// open groups: the name runs along the group's ring, just outside it, over the arc of its branches
        const a=d.x*180/Math.PI,low=d.x>Math.PI/2&&d.x<Math.PI*1.5,span=d.y*(d3.max(d.children,c=>c.x)-d3.min(d.children,c=>c.x))+40,
          max=Math.floor(span/(0.55*RF)),nm=n.name.length>max?(max>=5?n.name.slice(0,max-1)+"…":""):n.name;
        el.append("text").attr("class","tx cl in"+(n.id===sel?" on":"")).attr("transform",`rotate(${low?a+180:a})`)
          .attr("text-anchor","middle").attr("dy",low?"1.15em":"-0.55em").text(nm);return}
      el.append("text").attr("class","tx"+(isC?" cl":" gn")+(n.id===sel?" on":""))
        .attr("transform",d.depth?`rotate(${flip?deg+180:deg})`:null).attr("x",d.depth?(flip?-off:off):-4)
        .attr("dy",!d.depth?"-0.9em":"0.32em").attr("text-anchor",d.depth&&flip?"end":"start")
        .text(name+(closed?`  (${n.stat.g})`:""))});
    nd.selectAll("g.nd").on("click",(e,d)=>{e.stopPropagation();const id=d.data.id;if(sel===id)return;sel=id;cur=id;keep(()=>draw());info(id)})
      .on("dblclick",(e,d)=>{e.stopPropagation();const id=d.data.id;sel=id;cur=id;
        if(byId[id].type==="clade"&&children[id].length){toggle(id)}keep(()=>draw(),id);info(id)});
    if(refit||!t)fit(vroot);else svg.call(zoom.transform,t)}

  /* ---------- through time ---------- */
  let tscroll=0;
  function drawTime(root,refit){
    const old=$("#ctime");if(old&&!refit)tscroll=old.scrollTop;
    svg=null;t=null;
    const rows=[];root.eachBefore(d=>rows.push(d));
    const ag=rows.map(d=>ages(byId[d.data.id])),fads=ag.map(a=>a[0]).filter(v=>v!=null),lads=ag.map(a=>a[1]).filter(v=>v!=null);
    let A=fads.length?Math.max(...fads):100,B=lads.length?Math.min(...lads):0;const pad=(A-B||10)*0.04;A+=pad;B=Math.max(0,B-pad);
    const box=$("#cstage").getBoundingClientRect(),W=Math.max(760,box.width-2),X0=LW+14,X1=W-24,x=v=>X0+(A-v)/(A-B)*(X1-X0);
    const H=rows.length*RH+8,lv=tsLevels(A-B),HH=lv.length*20+26;
    const top=tsRows(A,B,x,6,20,1,lv);
    let head=`<svg width="${W}" height="${HH}" class="tthead"><rect width="${W}" height="${HH}" fill="#0f1318"/>`+top.svg
      +`<text x="${LW}" y="20" text-anchor="end" font-size="12" fill="#a3acb7">${esc(byId[vroot].name)} · ${rows.length} rows</text>`
      +tsTicks(A,B,x,HH-5,HH-14,HH-10,1.05).replace(/<line[^>]*>/g,"")+`</svg>`;
    let s=`<svg width="${W}" height="${H}" class="ttbody">`;
    (top.fine||[]).forEach((u,k)=>{const a=x(Math.min(u.base,A)),b=x(Math.max(u.top,B));s+=`<rect x="${a}" y="0" width="${b-a}" height="${H}" fill="${u.color}" opacity="${k%2?0.07:0.12}"/>`});
    s+=tsTicks(A,B,x,-100,0,H,1).replace(/<text[^>]*>[^<]*<\/text>/g,"");
    if(A>66&&B<66)s+=`<line x1="${x(66)}" x2="${x(66)}" y1="0" y2="${H}" stroke="#ff8a7a" stroke-dasharray="4 3" opacity=".7"><title>End-Cretaceous extinction, 66 Ma</title></line>`;
    // the tree, scaled to time (owner, 2026-12-21): every open group is a node at its oldest record, on its own row; a vertical
    // line runs from it down past its members' rows and a thin branch leads from it to the first record of each member
    const ri=new Map(rows.map((d,i)=>[d,i])),cyOf=i=>i*RH+4+RH/2;
    rows.forEach(d=>{if(!d.children||!d.children.length)return;const fp=ages(byId[d.data.id])[0];if(fp==null)return;
      const kids=d.children.filter(c=>ages(byId[c.data.id])[0]!=null);if(!kids.length)return;
      const xp=x(fp),y0=cyOf(ri.get(d)),y1=cyOf(ri.get(kids[kids.length-1])),pc=d.col||"#ece7dc";
      s+=`<line x1="${xp}" x2="${xp}" y1="${y0}" y2="${y1}" stroke="${pc}" stroke-width="1.4" opacity=".6"/>`;
      kids.forEach(c=>{const yc=cyOf(ri.get(c)),xc=x(ages(byId[c.data.id])[0]);
        s+=`<line x1="${xp}" x2="${xc}" y1="${yc}" y2="${yc}" stroke="${c.col||pc}" stroke-width="1.4" opacity=".75"/>`});
      s+=`<circle cx="${xp}" cy="${y0}" r="3.5" fill="${pc}"/>`});
    rows.forEach((d,i)=>{const n=byId[d.data.id],isC=n.type==="clade",kids=isC&&children[n.id].length,isOpen=isC&&open.has(n.id),[f,la]=ages(n),y=i*RH+4,cy=y+RH/2;
      const on=n.id===sel,col=d.col||"#ece7dc",ind=Math.min(d.depth,10)*13+10;
      s+=`<g class="trow${on?" on":""}" data-id="${n.id}"><rect class="hit" x="0" y="${y}" width="${W}" height="${RH}"/>`;
      if(kids)s+=`<text class="tog" x="${ind}" y="${cy+4}">${isOpen?"▾":"▸"}</text>`;
      const nm=label(n),max=Math.max(8,Math.floor((LW-ind-20-(isC?44:0))/7));
      s+=`<text class="tx ${isC?"cl":"gn"}${on?" on":""}" x="${ind+14}" y="${cy+4}">${esc(nm.length>max?nm.slice(0,max-1)+"…":nm)}</text>`;
      if(isC)s+=`<text class="tcount" x="${LW}" y="${cy+4}" text-anchor="end">${n.stat.g}</text>`;
      if(f!=null&&la!=null){const a=x(f),b=Math.max(x(la),a+4),hgt=isC?(isOpen?3:9):10;
        s+=`<rect x="${a}" y="${cy-hgt/2}" width="${b-a}" height="${hgt}" rx="${hgt/2}" fill="${on?"#e8b04b":isC?col:"#ece7dc"}" opacity="${isC&&isOpen?0.4:0.9}"/>`;
        if(!isC&&d.parent)s+=`<rect x="${a}" y="${cy-5}" width="3" height="10" fill="${col}"/>`}
      else s+=`<text x="${X0+4}" y="${cy+4}" class="tund">undated</text>`;
      s+=`<title>${esc(n.name)}${isC?` — ${n.stat.g} genera`:""}${f!=null?` · ${fmtMa(f)}–${fmtMa(la)}`:" · undated"}</title></g>`});
    s+=`<line x1="${LW+8}" x2="${LW+8}" y1="0" y2="${H}" stroke="#2a313b"/></svg>`;
    $("#cstage").innerHTML=`<div id="ctime"><div class="tthwrap">${head}</div>${s}</div>`;
    const box_=$("#ctime");
    box_.querySelectorAll("g.trow").forEach(r=>{const id=r.dataset.id;
      const tog=()=>{if(byId[id].type==="clade"&&children[id].length){toggle(id)}};
      r.addEventListener("click",e=>{if(e.target.classList.contains("tog")){tog();sel=id;cur=id;draw();info(id);return}
        if(sel===id)return;sel=id;cur=id;box_.querySelectorAll("g.trow.on").forEach(o=>o.classList.remove("on"));r.classList.add("on");info(id)});
      r.addEventListener("dblclick",e=>{e.preventDefault();if(e.target.classList.contains("tog"))return;tog();sel=id;cur=id;draw();info(id)})});
    if(refit){const i=rows.findIndex(d=>d.data.id===sel);box_.scrollTop=i>8?(i-6)*RH:0}else box_.scrollTop=tscroll}

  /* ---------- through time: diversity ---------- */
  // groups only (owner, 2026-12-21): every group shown is a spindle on a vertical time axis (oldest at the bottom, the present
  // at the top), as wide at each time as the number of its genera alive then (a genus counts from its first to its last
  // record). An open group keeps only the genera placed directly in it; its sub-groups branch off it, a horizontal branch at
  // the age of each one's oldest record, joined by a thin stem from the group's own oldest record.
  const gcache=new Map();
  function gens(id){let r=gcache.get(id);if(r)return r;const n=byId[id];
    if(n.type==="genus")r=n.fad!=null&&n.lad!=null?[[n.fad,n.lad]]:[];else{r=[];for(const k of children[id])for(const v of gens(k))r.push(v)}
    gcache.set(id,r);return r}
  let dscroll=null,dscale="lin";
  function drawDiv(root,refit){
    const old=$("#ctime");if(old&&!refit)dscroll=[old.scrollLeft,old.scrollTop];
    svg=null;t=null;
    const isC=d=>byId[d.data.id].type==="clade";
    const units=root.descendants().filter(isC);
    units.forEach(d=>{const n=byId[d.data.id],gk=(d.children||[]).filter(c=>!isC(c));
      d.own=d.children?gk.flatMap(c=>gens(c.data.id)):gens(n.id);d.nown=d.children?gk.length:n.stat.g;
      d.sub=(d.children||[]).filter(isC)});
    // a group is drawn when something under it is dated
    const dated=d=>byId[d.data.id].stat.fad!=null,U=units.filter(dated),skipped=units.length-U.length;
    const box=$("#cstage").getBoundingClientRect();
    if(!U.length){$("#cstage").innerHTML=`<div id="ctime"><p class="note" style="padding:24px">No genus of ${esc(byId[vroot].name)} has a dated record.</p></div>`;return}
    let A=Math.max(...U.map(d=>byId[d.data.id].stat.fad)),B=Math.min(...U.map(d=>byId[d.data.id].stat.lad));
    const pad=(A-B||10)*0.02;A+=pad;B=Math.max(0,B-pad);
    // genera alive per time step (uniform steps, a genus counts in every step its range touches)
    const N=160,st=(A-B)/N;
    U.forEach(d=>{const c=new Float64Array(N+1);for(const [f,l] of d.own){const i0=Math.max(0,Math.min(N-1,Math.floor((l-B)/st))),i1=Math.max(i0,Math.min(N-1,Math.ceil((f-B)/st)-1));c[i0]++;c[i1+1]--}
      let a=0;d.cnt=[];for(let i=0;i<N;i++){a+=c[i];d.cnt.push(a)}d.peak=Math.max(0,...d.cnt);
      d.ofad=d.own.length?Math.max(...d.own.map(v=>v[0])):null;d.olad=d.own.length?Math.min(...d.own.map(v=>v[1])):null});
    // horizontal scale: genera → px, so the widest arrangement fits the view when it can
    // width: linear in genera (default), or by the square root, so a very large group does not flatten the rest
    const fw=dscale==="sqrt"?Math.sqrt:v=>v;
    const AX=96,LBL=18,GAPX=8,availW=Math.max(600,box.width-AX-30),tot=U.reduce((a,d)=>a+fw(d.peak),0);
    const kx=Math.max(0.02,Math.min(dscale==="sqrt"?14:6,(availW-U.length*(LBL+GAPX))/Math.max(1,tot)));
    U.forEach(d=>d.cw=Math.max(LBL,fw(d.peak)*kx+6));
    // arrangement: a group's own spindle in the middle, its sub-groups beside it, the larger ones nearest to it
    const inU=new Set(U);
    function lay(d){const subs=d.sub.filter(c=>inU.has(c)).sort((p,q)=>gcount(byId[q.data.id])-gcount(byId[p.data.id]));subs.forEach(lay);
      const L=[],R=[];subs.forEach((c,i)=>(i%2?L:R).push(c));
      const parts=[...L.reverse(),null,...R];let x=0;d.cols=[];
      parts.forEach(c=>{if(c===null){d.cx=x+d.cw/2;x+=d.cw+GAPX}else{c.cols.forEach(q=>d.cols.push({u:q.u,x:q.x+x}));x+=c.bw+GAPX}});
      d.cols.push({u:d,x:d.cx});d.bw=x-GAPX}
    lay(root);
    const xOf=new Map();root.cols.forEach(c=>xOf.set(c.u,c.x));
    const TOP=168,BOT=26,Hh=Math.max(520,box.height-4),y=v=>TOP+(v-B)/(A-B)*(Hh-TOP-BOT),W=Math.max(availW,root.bw)+24;
    const X=v=>12+v;
    // time axis (sticky on the left): coarse and fine ICS units as two vertical strips, then Ma ticks
    const lv=tsLevels(A-B);let ax=`<svg width="${AX}" height="${Hh}" class="dvaxis"><rect width="${AX}" height="${Hh}" fill="#0f1318"/>`;
    let fine=[];
    lv.forEach((type,r)=>{const us=TS().filter(u=>u.type===type&&u.base>B&&u.top<A);if(r===lv.length-1)fine=us;
      us.forEach(u=>{const a=y(Math.min(u.base,A)),b=y(Math.max(u.top,B)),hh=a-b,cx_=4+r*22,lab=hh>u.name.length*6.4+6?u.name:hh>26&&u.name.length>3?u.name.slice(0,3)+"…":"";
        ax+=`<rect x="${cx_}" y="${b}" width="20" height="${hh}" fill="${u.color}" stroke="#0f1318" stroke-width=".6"><title>${esc(u.name)} (${u.type}) ${fmtMa(u.base)}–${fmtMa(u.top)}</title></rect>`
          +(lab?`<text transform="translate(${cx_+14},${b+hh/2}) rotate(-90)" font-size="${r?9.5:10.5}" text-anchor="middle" fill="#2b2620" pointer-events="none">${esc(lab)}</text>`:"")})});
    const stp=TICKS.find(v=>(A-B)/v<=14)||1000,ticks=[];for(let v=Math.ceil(B/stp)*stp;v<=A+1e-9;v+=stp)ticks.push(+v.toFixed(3));
    ticks.forEach(v=>ax+=`<text x="${AX-4}" y="${y(v)+3.5}" font-size="10" text-anchor="end" fill="#a3acb7">${v?v+" Ma":"Present"}</text>`);
    ax+=`</svg>`;
    let s=`<svg width="${W}" height="${Hh}" class="dvbody">`;
    fine.forEach((u,k)=>{const a=y(Math.min(u.base,A)),b=y(Math.max(u.top,B));s+=`<rect x="0" y="${b}" width="${W}" height="${a-b}" fill="${u.color}" opacity="${k%2?0.06:0.1}"/>`});
    ticks.forEach(v=>s+=`<line x1="0" x2="${W}" y1="${y(v)}" y2="${y(v)}" stroke="#fff" opacity=".07"/>`);
    if(A>66&&B<66)s+=`<line x1="0" x2="${W}" y1="${y(66)}" y2="${y(66)}" stroke="#ff8a7a" stroke-dasharray="4 3" opacity=".7"><title>End-Cretaceous extinction, 66 Ma</title></line>`;
    // scale: a bar as wide as a round number of genera
    const gs=[1,2,5,10,20,50,100,200,500,1000,2000,5000].find(v=>fw(v)*kx>=36)||5000;
    s+=`<g class="dvscale"><rect x="14" y="14" width="${fw(gs)*kx}" height="8" fill="#ece7dc" opacity=".8"/><text x="${20+fw(gs)*kx}" y="22" font-size="11" fill="#a3acb7">= ${gs} genera alive at once${dscale==="sqrt"?" (width by the square root)":""}</text>`
      +`<text x="14" y="40" font-size="11" fill="#a3acb7">${esc(byId[vroot].name)} · ${U.length} groups${skipped?` · ${skipped} without dated genera not shown`:""}</text></g>`;
    // stems and branches under the spindles
    let br="",sp="",lb="";
    U.forEach(d=>{const n=byId[d.data.id],cx=X(xOf.get(d)),f=n.stat.fad,col=d.col||"#ece7dc";
      const subs=d.sub.filter(c=>inU.has(c)),tops=[...subs.map(c=>byId[c.data.id].stat.fad),...(d.ofad!=null?[d.ofad]:[])],stemTop=Math.min(...tops);
      if(tops.length&&stemTop<f)br+=`<line x1="${cx}" x2="${cx}" y1="${y(f)}" y2="${y(stemTop)}" stroke="${col}" stroke-width="1.6" opacity=".7"/>`;
      subs.forEach(c=>{const cf=byId[c.data.id].stat.fad,xc=X(xOf.get(c));br+=`<path d="M${cx},${y(cf)}H${xc}" fill="none" stroke="${c.col||col}" stroke-width="1.6" opacity=".8"/><circle cx="${cx}" cy="${y(cf)}" r="2.6" fill="${col}"/>`});
      // the spindle: a step outline, symmetric about the column's centre
      // one outline per run of time steps with genera alive; a thin line spans the own genera's whole range, across gaps
      let path="";for(let i=0;i<N;){if(!d.cnt[i]){i++;continue}const Lp=[],Rp=[];
        for(;i<N&&d.cnt[i];i++){const w=fw(d.cnt[i])*kx/2,ya=y(B+i*st),yb=y(B+(i+1)*st);Rp.push(`${(cx+w).toFixed(1)},${ya.toFixed(1)}`,`${(cx+w).toFixed(1)},${yb.toFixed(1)}`);Lp.push(`${(cx-w).toFixed(1)},${yb.toFixed(1)}`,`${(cx-w).toFixed(1)},${ya.toFixed(1)}`)}
        path+=`M${Rp.join("L")}L${Lp.reverse().join("L")}Z`}
      if(d.ofad!=null)br+=`<line x1="${cx}" x2="${cx}" y1="${y(d.ofad)}" y2="${y(d.olad)}" stroke="${col}" stroke-width="1.6" opacity=".7"/>`;
      const on=n.id===sel,pi=d.cnt.indexOf(d.peak),closed=!open.has(n.id)&&children[n.id].length;
      const tip=`${n.name} — ${n.stat.g} genera${d.children&&d.sub.length?` (${d.nown} placed directly here)`:""} · ${fmtMa(n.stat.fad)}–${fmtMa(n.stat.lad)}${d.peak?` · most: ${d.peak} genera at once, about ${fmtMa(B+(pi+0.5)*st)}`:""}${d.nown-d.own.length>0?` · ${d.nown-d.own.length} undated`:""}`;
      const topAge=d.olad!=null?Math.min(d.olad,tops.length?stemTop:d.olad):stemTop,ty=y(topAge)-6;
      sp+=`<g class="dvu${on?" on":""}" data-id="${n.id}"><rect class="hit" x="${cx-d.cw/2}" y="${y(f)-2}" width="${d.cw}" height="${Math.max(6,y(f)-ty+4)}"/>`
        +(path?`<path d="${path}" fill="${on?"#e8b04b":col}" fill-opacity="${on?0.95:0.78}" stroke="${on?"#e8b04b":col}" stroke-width=".8"/>`:"")+`<title>${esc(tip)}</title></g>`;
      const nm=n.name.length>24?n.name.slice(0,23)+"…":n.name;
      lb+=`<text class="dvl${on?" on":""}${closed?"":" op"}" data-id="${n.id}" transform="translate(${cx+4},${ty}) rotate(-90)">${esc(nm)}${!closed&&d.sub.length&&!d.nown?"":`<tspan class="dvn"> ${closed?n.stat.g:d.sub.length?d.nown+" here":n.stat.g}</tspan>`}</text>`});
    s+=br+sp+lb+`</svg>`;
    $("#cstage").innerHTML=`<div id="ctime" class="dvmode"><div class="dvwrap">${ax}${s}</div></div>`
      +`<div class="dvopt" role="group" aria-label="Width"><span>Width</span><button data-s="lin" class="${dscale==="lin"?"on":""}" title="Width proportional to the number of genera">Linear</button><button data-s="sqrt" class="${dscale==="sqrt"?"on":""}" title="Width by the square root of the number of genera: small groups stay visible beside very large ones">√ Square root</button></div>`;
    document.querySelectorAll(".dvopt button").forEach(b=>b.onclick=()=>{if(dscale===b.dataset.s)return;dscale=b.dataset.s;draw(true)});
    const box_=$("#ctime");
    box_.querySelectorAll(".dvu,.dvl").forEach(el=>{const id=el.dataset.id;
      el.addEventListener("click",()=>{if(sel===id)return;sel=id;cur=id;draw();info(id)});
      el.addEventListener("dblclick",e=>{e.preventDefault();if(children[id].length){toggle(id)}sel=id;cur=id;draw();info(id)})});
    if(!refit&&dscroll){box_.scrollLeft=dscroll[0];box_.scrollTop=dscroll[1]}
    else{const u=U.find(d=>d.data.id===sel);box_.scrollLeft=u?Math.max(0,X(xOf.get(u))-box_.clientWidth/2+AX):Math.max(0,(W+AX-box_.clientWidth)/2)}}

  const SHOW_DEPTH=3;
  // opening a clade never closes another one: the tree only grows (owner, 2026-12-21); only Prune, Collapse all and closing a
  // group by hand make it smaller. grown: something has been opened since the start or the last "Collapse all"
  let grown=false;
  function toggle(id){grown=true;open.has(id)?open.delete(id):open.add(id)}
  function isolate(id){const n=byId[id],top=n.type==="clade"?id:(n.parent||"vida");
    if(!grown){open=new Set(["vida"]);vroot=top}
    // a clade outside the group drawn: widen the view to the least inclusive group that holds both
    else{const a=path(vroot),b=path(top);let i=0;while(i+1<a.length&&i+1<b.length&&a[i+1].id===b[i+1].id)i++;
      // the groups between the new root and the old one are opened too, so what was drawn stays drawn
      a.slice(i).forEach(m=>open.add(m.id));vroot=a[i].id}
    grown=true;crumbAll=false;path(top).forEach(m=>open.add(m.id));
    // open the clade and its subgroups down to SHOW_DEPTH levels below it (owner, 2026-12-04)
    if(n.type==="clade")(function r(k,d){if(byId[k].type!=="clade"||d>=SHOW_DEPTH)return;open.add(k);children[k].forEach(c=>r(c,d+1))})(id,0);
    sel=id;cur=id;draw(true);if(layout!=="time"&&top!==vroot)fit(top);info(id)}
  function prune(){const id=sel||cur||"vida";const keep_=new Set(["vida"]);let p=byId[byId[id].parent];while(p){keep_.add(p.id);p=byId[p.parent]}
    if(open.has(id))keep_.add(id);open=keep_;if(!path(id).some(m=>m.id===vroot))vroot="vida";sel=id;cur=id;draw(true);info(id)}
  function info(id){const n=byId[id];if(!n)return;const path_=(()=>{const p=[];let m=byId[n.parent];while(m&&p.length<4){p.unshift(m.name);m=byId[m.parent]}return p.join(" › ")})();
    const im=n.ficha&&n.images&&n.images.length?pic(n):null,[f,la]=ages(n);
    $("#cinfo").innerHTML=`<div class="ci">${im?`<img src="${im}" alt="">`:""}<div><div class="cpath">${esc(path_)}</div><div class="cname">${n.type==="genus"?"<i>":""}${esc(n.name)}${n.type==="genus"?"</i>":""}</div>
      <div class="note">${n.type==="clade"?n.stat.g+" genera":""}${f!=null?` · ${fmtMa(f)}–${fmtMa(la)}`:""}${n.ficha&&n.type==="genus"?" · "+sizeLabel(n):""}${!n.ficha&&n.status?(n.status==="e"?" · extinct":" · living"):""}</div>
      ${n.ficha?`<p style="margin:6px 0 0;font-size:13px">${esc(n.sum)}</p>`:n.note?`<p style="margin:6px 0 0;font-size:13px">${esc(n.note)}</p>`:""}
      <button class="cbtn" onclick="location.hash='${esc(id)}'">Open ${n.ficha?"entry":"page"}</button></div></div>`;
    const card=$("#cinfo .ci");card.title="Double-click to open in the encyclopedia";card.ondblclick=()=>{location.hash=id}}
  function show(id,lay){if(lay)layout=lay;location.hash="tree-of-life";setTimeout(()=>isolate(id),30)}
  return{render,focus:isolate,show,isolate,layout:l=>{if(layout!==l)t=null;layout=l},tmode:m=>{tmode=m}};
})();
