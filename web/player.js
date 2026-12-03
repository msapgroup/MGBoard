"use strict";
let templates=[],live={revision:"",scenes:[]},index=0,timer,clock,mediaTimers=[];
const stage=document.getElementById("stage");
function layout(t){const ratio=t.resolution.width/t.resolution.height;const w=Math.min(innerWidth,innerHeight*ratio),h=w/ratio;Object.assign(stage.style,{width:w+"px",height:h+"px",left:(innerWidth-w)/2+"px",top:(innerHeight-h)/2+"px",backgroundColor:t.background.color,padding:"0"})}
function render(s){clearInterval(clock);mediaTimers.forEach(clearInterval);mediaTimers=[];stage.querySelectorAll("video").forEach(v=>{v.pause();v.removeAttribute("src");v.load()});stage.replaceChildren();const t=templates.find(x=>x.id===s.template);if(!t)return;layout(t);for(const b of t.blocks){const e=document.createElement("div");e.className="widget";Object.assign(e.style,{left:b.x+"%",top:b.y+"%",width:b.width+"%",height:b.height+"%",zIndex:b.zIndex,color:b.style.color,backgroundColor:b.style.opacity===0?"transparent":b.style.backgroundColor,borderRadius:b.style.borderRadius+"px",fontSize:"clamp(12px,"+(b.style.fontSize/19.2)+"vw,64px)"});e.textContent=b.type==="Text"?(b.settings.text||s.name):b.type==="Clock"?"":b.type+" — content not connected";if(b.type==="Clock"){const tick=()=>e.textContent=new Date().toLocaleTimeString([], {hour:"numeric",minute:"2-digit"});tick();clock=setInterval(tick,1000)}stage.append(e);if(["Photos","Video"].includes(b.type)&&s.media?.[b.id]?.length)attachMedia(e,b,s.media[b.id]);}}
async function next(){try{const r=await fetch("/api/live");if(r.ok){const j=await r.json();if(j.revision!==live.revision){live=j;index=0}}}catch(e){}if(!live.scenes.length){clearInterval(clock);mediaTimers.forEach(clearInterval);mediaTimers=[];stage.querySelectorAll("video").forEach(v=>v.pause());stage.textContent="MGBoard — No published scenes";timer=setTimeout(next,3000);return}const s=live.scenes[index%live.scenes.length];render(s);index++;timer=setTimeout(next,s.duration*1000)}
addEventListener("resize",()=>{if(live.scenes.length){const s=live.scenes[(index-1+live.scenes.length)%live.scenes.length];const t=templates.find(x=>x.id===s.template);if(t)layout(t)}});
async function start(){try{const r=await fetch("/api/templates");if(!r.ok)throw Error();templates=await r.json();next()}catch(e){stage.textContent="Waiting for MGBoard connection";setTimeout(start,3000)}}start();
function attachMedia(e,b,files){
    e.replaceChildren();e.style.padding="0";
    const url=name=>"/media/"+name.split("/").map(encodeURIComponent).join("/");
    let i=0;
    const el=document.createElement(b.type==="Video"?"video":"img");
    Object.assign(el.style,{width:"100%",height:"100%",objectFit:b.settings.fit==="cover"?"cover":"contain"});
    e.append(el);
    const advance=()=>{el.src=url(files[i++%files.length])};
    if(b.type==="Video"){el.autoplay=true;el.muted=true;el.playsInline=true;el.onended=advance;el.onerror=()=>{e.textContent="Video unavailable"};}
    else{el.alt="Display photo";el.onerror=()=>{el.alt="Photo unavailable"};if(files.length>1)mediaTimers.push(setInterval(advance,Math.max(1,b.settings.intervalSeconds||10)*1000))}
    advance();
}
