"use strict";
let templates=[],scenes=[];const $=id=>document.getElementById(id);
const node=(tag,text)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;return e};
async function api(path,data){const r=await fetch(path,data===undefined?{}:{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});const j=await r.json();if(!r.ok)throw Error(j.error||"Request failed");return j}
function gallery(){const list=templates.filter(t=>t.category===$("category").value&&t.orientation===$("orientation").value&&t.name.toLowerCase().includes($("search").value.toLowerCase()));$("gallery").replaceChildren();for(const t of list){const b=node("button");b.className="tile";const p=node("div");p.className="mini";p.style.aspectRatio=t.orientation==="portrait"?"9/16":"16/9";for(const w of t.blocks){const v=node("div",w.type);Object.assign(v.style,{left:w.x+"%",top:w.y+"%",width:w.width+"%",height:w.height+"%",backgroundColor:w.style.backgroundColor});p.append(v)}b.append(p,node("strong",t.name),node("small","Select to create a scene"));b.onclick=()=>{scenes.push({id:crypto.randomUUID(),name:t.name,template:t.id,duration:t.durationSeconds||60,enabled:false});render();$("status").textContent="Scene added to draft. Include it in rotation when ready."};$("gallery").append(b)}}
function render(){$("scenes").replaceChildren();scenes.forEach((s,i)=>{const row=node("div");row.className="scene";const label=node("label"),check=node("input");check.type="checkbox";check.checked=s.enabled;check.onchange=()=>s.enabled=check.checked;label.append(check,document.createTextNode("Include in Rotation"));const name=node("input");name.type="text";name.value=s.name;name.setAttribute("aria-label","Scene name");name.oninput=()=>s.name=name.value;const dur=node("input");dur.type="number";dur.min=1;dur.max=86400;dur.value=s.duration;dur.setAttribute("aria-label","Duration in seconds");dur.oninput=()=>s.duration=Number(dur.value);row.append(label,name,dur,node("small","seconds"));for(const [title,delta] of [["Move up",-1],["Move down",1]]){const b=node("button",title);b.disabled=i+delta<0||i+delta>=scenes.length;b.onclick=()=>{[scenes[i],scenes[i+delta]]=[scenes[i+delta],scenes[i]];render()};row.append(b)}$("scenes").append(row)})}
async function run(fn){try{await fn()}catch(e){$("status").textContent=e.message}}
$("save").onclick=()=>run(async()=>{await api("/api/draft",scenes);$("status").textContent="Draft saved. Live display unchanged."});
$("publish").onclick=()=>run(async()=>{await api("/api/draft",scenes);await api("/api/publish",{});await refreshHistory();$("status").textContent="Published. Display will update at the next scene transition."});
for(const id of ["category","orientation","search"])$(id).oninput=gallery;
run(async()=>{[templates,scenes]=await Promise.all([api("/api/templates"),api("/api/draft")]);gallery();render();await refreshHistory()});
let historyRows=[],currentRevision="";
async function refreshHistory(){
    const [rows,live]=await Promise.all([api("/api/history"),api("/api/live")]);
    historyRows=rows;currentRevision=live.revision;
    $("history").replaceChildren();
    $("undo-publish").disabled=!rows[1]||rows[0].revision!==currentRevision;
    for(const v of rows){
        const row=node("div");row.className="scene";
        const info=node("div");
        info.append(node("strong",new Date(v.created).toLocaleString()+(v.revision===currentRevision?" — Published":"")),node("p",v.scenes.map(s=>s.name+(s.enabled?"":" (excluded)")).join(" · ")||"No scenes"));
        const b=node("button","Restore This Version");b.disabled=v.revision===currentRevision;
        b.onclick=()=>restoreVersion(v);row.append(info,b);$("history").append(row);
    }
    if(!rows.length)$("history").append(node("p","Published versions will appear here."));
}
function restoreVersion(v){if(!v)return;if(!confirm("Restore the selected version to your display? Your current draft will stay saved. The display will update at the next scene transition."))return;run(async()=>{
    await api("/api/restore",{revision:v.revision,expected_revision:currentRevision});
    await refreshHistory();$("status").textContent="Previous version restored. Your draft is unchanged. Display updates at the next scene transition.";
})}
$("refresh-history").onclick=()=>run(refreshHistory);
$("undo-publish").onclick=()=>restoreVersion(historyRows[1]);
