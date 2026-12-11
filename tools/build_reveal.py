import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=lambda *a: os.path.join(ROOT,*a)
os.makedirs(P('build'),exist_ok=True)
import re
src=open(P('src','kleague-wrapped-cards.html'),encoding='utf-8').read()
assert "${c.stripes?'<div class=\"stripes\"></div>':\"\"}" in src
base=src.replace("${c.stripes?'<div class=\"stripes\"></div>':\"\"}","<div class=\"bgfx\"></div>${c.stripes?'<div class=\"stripes\"></div>':\"\"}",1)
hook='cards=[...$("cards").children];'
assert base.count(hook)==1
base=base.replace(hook,hook+'if(window.themeDecorate)themeDecorate(cards);',1)

GRAIN="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .5 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E\")"

COMMON_CSS="""
.card h1,.card h2{word-break:keep-all}
.card>.bgfx.bgfx{position:absolute;inset:0;pointer-events:none;z-index:0}
.card .stripes{display:none}
"""
REVEAL_CSS=COMMON_CSS+"""
/* ===== 리빌: 오로라 ===== */
.bgfx.a0{--x1:0%;--y1:6%;--x2:100%;--y2:48%;--x3:92%;--y3:100%;--x4:0%;--y4:80%}
.bgfx.a1{--x1:100%;--y1:4%;--x2:0%;--y2:62%;--x3:20%;--y3:100%;--x4:100%;--y4:76%}
.bgfx.a2{--x1:50%;--y1:104%;--x2:0%;--y2:28%;--x3:100%;--y3:12%;--x4:96%;--y4:70%}
.bgfx.a3{--x1:4%;--y1:96%;--x2:100%;--y2:28%;--x3:60%;--y3:-4%;--x4:0%;--y4:40%}
.bgfx{background:
  radial-gradient(72% 44% at var(--x1) var(--y1),var(--b1),transparent 72%),
  radial-gradient(62% 38% at var(--x2) var(--y2),var(--b2),transparent 72%),
  radial-gradient(80% 44% at var(--x3) var(--y3),var(--b3),transparent 72%),
  radial-gradient(48% 30% at var(--x4) var(--y4),rgba(255,255,255,.16),transparent 72%)}
.bgfx::after{content:"";position:absolute;inset:0;background:__GRAIN__;mix-blend-mode:overlay;opacity:.55}
/* 밝은 바탕 카드: 같은 위치·크기에 끝부분 이징 + 블러 + 곱하기 블렌드로 경계를 녹임 (어두운 카드는 그대로) */
.card.lightbg>.bgfx.bgfx{inset:-80px;background:
  radial-gradient(72% 44% at var(--x1) var(--y1),var(--e1)),
  radial-gradient(62% 38% at var(--x2) var(--y2),var(--e2)),
  radial-gradient(80% 44% at var(--x3) var(--y3),var(--e3));
  opacity:.8;filter:blur(36px) saturate(.95);mix-blend-mode:multiply}
.card.lightbg>.bgfx::after{display:none}
.card.lightbg>.grainx{position:absolute;inset:0;pointer-events:none;z-index:0;background:__GRAIN__;mix-blend-mode:overlay;opacity:.55}
.card .eyebrow{letter-spacing:.22em;color:var(--hi);opacity:1}
.team-hi .eyebrow{color:inherit}
@media all{
  .card{align-items:center;text-align:center}
  .card p{margin-inline:auto}
  .card .vis{text-align:left;align-self:stretch}
  .card .vis:has(.big),.card .vis:has(.crowd){text-align:center}
  .card h2{font-size:clamp(32px,9cqw,48px);line-height:1.08}
  .card h1{font-size:clamp(54px,15cqw,84px)}
  .ftags{justify-content:center}
  .card .btns{justify-content:center}
}
"""
CAST_CSS=COMMON_CSS+"""
/* ===== 시즌 중계: 망점 + 방송 그래픽 ===== */
.bgfx{-webkit-mask-repeat:repeat;mask-repeat:repeat;-webkit-mask-size:390px 844px;mask-size:390px 844px}
.team .bgfx{background:rgba(0,0,0,.26)}
.team-dark .bgfx{background:color-mix(in srgb,var(--t1) 62%,transparent)}
.card{padding-bottom:76px;padding-top:max(96px,env(safe-area-inset-top,0px))}
.card{align-items:stretch;text-align:left}
.card p{margin-inline:0}
.card .btns,.ftags{justify-content:flex-start}
.card:has(.fcard) .fcard{width:min(210px,50cqw)}
.card>.bug.bug{position:absolute;z-index:3;top:52px;left:max(16px,env(safe-area-inset-left,0px));display:flex;height:28px;font-family:var(--mono);font-size:11.5px;font-weight:700;letter-spacing:.06em;box-shadow:0 4px 10px rgba(0,0,0,.28)}
.bug span{display:flex;align-items:center;padding:0 10px;white-space:nowrap}
.bug .b1{background:#111;color:#fff}.team-dark .bug .b1{background:var(--t1);color:var(--ton)}
.bug .b2{background:#fff;color:#111}
.bug .b3{background:var(--hi1);color:var(--hion,#111);gap:6px}.bug .b3 i{width:7px;height:7px;border-radius:50%;background:var(--t1)}
.card>.tick.tick{position:absolute;z-index:3;left:0;right:0;bottom:0;height:40px;display:flex;align-items:center;gap:18px;padding-left:16px;white-space:nowrap;overflow:hidden;font-size:13px;background:#111;color:#fff}
.team-dark .tick{background:var(--t1);color:var(--ton)}
.tick b{color:var(--hi1)}.team-dark .tick b{color:inherit}
.tick .sep{opacity:.5}
.card>.demo-chip{bottom:calc(50px + env(safe-area-inset-bottom,0px))}
.card .eyebrow{align-self:flex-start;justify-self:start;background:var(--hi1);color:var(--hion,#111);opacity:1;padding:6px 12px;font-family:inherit;font-size:15px;font-weight:700;letter-spacing:.02em;text-transform:none;box-shadow:0 4px 10px rgba(0,0,0,.2)}
.card h1,.card h2{text-shadow:0 2px 0 rgba(0,0,0,.12)}
.card .txt>p.lt{background:#111;color:#fff;padding:14px 18px 14px 24px;margin-left:calc(-1 * max(24px,env(safe-area-inset-left,0px)));max-width:none;font-weight:600;box-shadow:0 8px 20px rgba(0,0,0,.3)}
.team-dark .txt>p.lt{background:#fff;color:#111}
@media (min-width:99999px){
  .card{padding-bottom:90px}
  .card>.bug.bug{top:56px;left:28px}
  .card>.demo-chip{bottom:54px}
  .card .txt>p.lt{margin-left:-84px;padding-left:84px}
  .nav{bottom:54px}
}
"""
REVEAL_JS="""<script>
function themeDecorate(cards){const cs=getComputedStyle(document.documentElement),hi=cs.getPropertyValue("--hi1").trim(),t1=cs.getPropertyValue("--t1").trim();
  const T=D.T[team],P0=[...new Set(T.hv.map(x=>x.toLowerCase()))],P=P0.length>1?P0:[P0[0],`color-mix(in srgb,${P0[0]} 55%,#fff)`,`color-mix(in srgb,${P0[0]} 50%,#000)`];
  const rgb=x=>{const n=parseInt(x.slice(1),16);return[n>>16,n>>8&255,n&255]},dist=(a,b)=>Math.hypot(...a.map((v,k)=>v-b[k]));
  cards.forEach((c,i)=>{const b=c.querySelector(".bgfx");b.classList.add("a"+(i%4));
    if(c.querySelector(".ftype")&&c.classList.contains("team-dark")){c.classList.remove("team-dark");c.classList.add("team-hi");
      c.style.background=hi;c.style.color=onFor(hi);c.style.setProperty("--bg",hi);c.style.setProperty("--hi",t1)}
    const bg=(getComputedStyle(c).backgroundColor.match(/\d+/g)||[0,0,0]).slice(0,3).map(Number);
    let cand=P.filter(x=>!x.startsWith("#")||dist(rgb(x),bg)>90);if(!cand.length)cand=[`color-mix(in srgb,${P0[0]} 55%,#fff)`];
    const seq=cand.map((_,k)=>cand[(k+i)%cand.length]),al=[62,46,40];
    ["--b1","--b2","--b3"].forEach((v,k)=>b.style.setProperty(v,`color-mix(in srgb,${seq[k%seq.length]} ${al[k]}%,transparent)`));
    /* 밝은 바탕이면 lightbg: 끝으로 갈수록 서서히 사라지는 색 단계(--e1~3)와 별도 그레인 층 */
    if(.299*bg[0]+.587*bg[1]+.114*bg[2]>165){c.classList.add("lightbg");
      ["1","2","3"].forEach(n=>{const v=`var(--b${n})`,m=p=>`color-mix(in oklab,${v} ${p}%,transparent)`;b.style.setProperty(`--e${n}`,`${v} 0%,${m(78)} 22%,${m(50)} 42%,${m(24)} 60%,${m(8)} 74%,${m(0)} 86%`)});
      if(!c.querySelector(".grainx")){const g=document.createElement("div");g.className="grainx";g.setAttribute("aria-hidden","true");b.after(g)}}})}
</script>"""
CAST_JS="""<script>
const HT=[0,1.7,3.1,4.4].map(ph=>{const W=390,H=844,P=Math.PI*2;let d="";
  for(let y=6;y<H;y+=12)for(let x=6;x<W;x+=12){const v=(Math.sin(P*x/W+P*2*y/H+ph)+Math.sin(P*3*y/H-P*x/W*2+ph*1.3))/2,r=Math.max(0,v-.05)*4.6;
    if(r>.35)d+=`<circle cx="${x}" cy="${y}" r="${r.toFixed(1)}"/>`}
  return `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">${d}</svg>`)}")`});
function themeDecorate(cards){const cs=getComputedStyle(document.documentElement),hi=cs.getPropertyValue("--hi1").trim(),light=onFor(cs.getPropertyValue("--t1").trim())!=="#ffffff";
  document.documentElement.style.setProperty("--hion",onFor(hi));
  const eb=c=>(c.querySelector(".eyebrow")||{}).textContent||"";
  cards.forEach((c,i)=>{const b=c.querySelector(".bgfx");b.style.webkitMaskImage=b.style.maskImage=HT[i%4];{const m=getComputedStyle(c).backgroundColor.match(/\d+/g).map(Number);if(.299*m[0]+.587*m[1]+.114*m[2]>165)b.style.opacity=".38"}
    const bug=document.createElement("div");bug.className="bug";bug.setAttribute("aria-hidden","true");
    bug.innerHTML=`<span class="b1"></span><span class="b2"></span>${i===0?'<span class="b3"><i></i>LIVE</span>':""}`;
    bug.children[0].textContent=team;bug.children[1].textContent=i===0?"2026 시즌":`${i+1} / ${cards.length}`;c.appendChild(bug);
    const tk=document.createElement("div");tk.className="tick";tk.setAttribute("aria-hidden","true");
    const nx=cards.slice(i+1,i+3).map(eb).filter(Boolean);
    tk.innerHTML=`<b></b><span></span>${nx[1]?'<span class="sep">|</span><span></span>':""}`;
    tk.children[0].textContent=nx.length?"다음":"클로징";tk.children[1].textContent=nx[0]||`${team} 팬의 2026 시즌 중계를 마칩니다`;if(nx[1])tk.children[3].textContent=nx[1];c.appendChild(tk);
    const p=[...c.querySelectorAll(".txt>p")].find(x=>!x.classList.contains("note"));if(p)p.classList.add("lt")})}
</script>"""
def make(css,js,title,out):
    s=base.replace("</style>",css.replace("__GRAIN__",GRAIN)+"</style>",1)
    s=re.sub(r"<title>.*?</title>",f"<title>{title}</title>",s,count=1)
    s=s+"\n"+js
    open(out,'w',encoding='utf-8').write(s)
make(REVEAL_CSS,REVEAL_JS,"직관 결산 · 리빌",P('build','reveal.html'))
# (시즌 중계 버전은 사용 안 함)
print("ok")
