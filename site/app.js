const $=id=>document.getElementById(id);
const ns="http://www.w3.org/2000/svg";
let data=null, current=[];
const format=(v)=>v===null?"—":new Intl.NumberFormat("en-US",{maximumFractionDigits:3}).format(v);
function text(id,value){$(id).textContent=String(value);}
function elem(tag,attrs={},value){const e=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);if(value!==undefined)e.textContent=value;return e;}
function chart(points,unit){
  const svg=elem("svg",{viewBox:"0 0 720 300","aria-hidden":"true"});
  const values=points.filter(p=>p.value!==null).map(p=>p.value);
  if(!values.length){svg.append(elem("text",{x:360,y:150,fill:"#b5c5da","text-anchor":"middle"},"No observations"));$("chart").replaceChildren(svg);return;}
  let lo=Math.min(...values),hi=Math.max(...values);
  if(unit==="%"){lo=0;hi=100;}else if(unit==="sales units"){lo=0;if(hi===0)hi=1;}
  if(hi===lo){hi+=1;lo-=1;}
  const x=i=>62+i*630/Math.max(1,points.length-1),y=v=>250-(v-lo)*220/(hi-lo);
  for(let i=0;i<=4;i++){const v=lo+(hi-lo)*i/4;svg.append(elem("line",{x1:62,x2:692,y1:y(v),y2:y(v),stroke:"#35465f"}),elem("text",{x:54,y:y(v)+4,fill:"#b5c5da","font-size":11,"text-anchor":"end"},format(v)));}
  let prev=null;
  points.forEach((p,i)=>{
    if(i%Math.max(1,Math.ceil(points.length/6))===0||i===points.length-1)svg.append(elem("text",{x:x(i),y:272,fill:"#b5c5da","font-size":10,"text-anchor":"middle"},p.month));
    if(p.value===null){prev=null;return;}
    if(prev!==null)svg.append(elem("line",{x1:x(prev),y1:y(points[prev].value),x2:x(i),y2:y(p.value),stroke:"#38bdf8","stroke-width":2.5}));
    const dot=elem("circle",{cx:x(i),cy:y(p.value),r:3.5,fill:"#7dd3fc"});
    dot.append(elem("title",{},p.month+": "+format(p.value)+" "+unit));svg.append(dot);prev=i;
  });
  $("chart").replaceChildren(svg);
}
function setGroups(){
  const domain=data.domains[$("domain").value];
  $("group").replaceChildren(...domain.groups.map((g,i)=>{const o=document.createElement("option");o.value=String(i);o.textContent=g.name;return o;}));
}
function render(){
  const key=$("domain").value,d=data.domains[key],g=d.groups[Number($("group").value)],year=$("year").value;
  current=g.points.filter(p=>year==="all"||p.month.startsWith(year));
  const observed=current.filter(p=>p.value!==null),n=observed.reduce((a,p)=>a+p.n,0);
  let value=null;
  if(n){
    if(key==="attendance")value=100*observed.reduce((a,p)=>a+p.attended,0)/n;
    else if(key==="retail")value=observed.reduce((a,p)=>a+Math.round(p.value*100),0)/100;
    else value=observed.reduce((a,p)=>a+p.value*p.n,0)/n;
  }
  text("metric-label",d.metric);text("metric",format(value));text("unit",d.unit);text("count",format(n));text("gaps",current.length-observed.length);
  text("chart-title",g.name+" · "+d.metric);text("chart-note",d.unit+" · null months are gaps, not zero. Exact monthly values below.");
  chart(current,d.unit);
  $("values").replaceChildren(...current.map(p=>{const tr=document.createElement("tr");for(const v of [p.month,format(p.value),p.n]){const td=document.createElement("td");td.textContent=v;tr.append(td);}return tr;}));
  for(const k of ["input","valid","excluded"])text(k,format(d.quality[k]));
  $("reasons").replaceChildren(...Object.entries(d.quality.reasons).map(([k,v])=>{const li=document.createElement("li");li.textContent=k.replaceAll("_"," ")+": "+v;return li;}));
  text("status","Showing "+g.name+" · "+(year==="all"?"2023–2025":year)+" · synthetic data only.");
  $("export").disabled=false;
}
$("domain").addEventListener("change",()=>{if(data){setGroups();render();}});
for(const id of ["group","year"])$(id).addEventListener("change",()=>{if(data)render();});
$("export").addEventListener("click",()=>{
  if(!data)return;
  const unit=data.domains[$("domain").value].unit;
  const csv=["month,value,unit,observations,provenance",...current.map(p=>[p.month,p.value??"",unit,p.n,"synthetic"].join(","))].join("\n")+"\n";
  const url=URL.createObjectURL(new Blob([csv],{type:"text/csv;charset=utf-8"}));const a=document.createElement("a");a.href=url;a.download="insightnexus-synthetic-aggregate.csv";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  text("status","Synthetic aggregate CSV exported.");
});
try{
  const response=await fetch("./aggregates.json",{redirect:"error"});
  if(!response.ok)throw Error("Unavailable");
  data=await response.json();
  if(data.schema!==1||data.provenance!=="seeded synthetic fixtures; no original data")throw Error("Unexpected data");
  setGroups();render();
}catch{data=null;text("status","Unable to load the synthetic report. Reload or consult the setup guide.");}
