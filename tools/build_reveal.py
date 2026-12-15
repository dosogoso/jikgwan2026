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
.card h2{font-size:clamp(32px,9cqw,48px);line-height:1.08}
.card .btns{justify-content:center}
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
def make(css,js,title,out):
    s=base.replace("</style>",css.replace("__GRAIN__",GRAIN)+"</style>",1)
    s=re.sub(r"<title>.*?</title>",f"<title>{title}</title>",s,count=1)
    s=s+"\n"+js
    open(out,'w',encoding='utf-8').write(s)
make(REVEAL_CSS,REVEAL_JS,"직관 결산 · 리빌",P('build','reveal.html'))
print("ok")
