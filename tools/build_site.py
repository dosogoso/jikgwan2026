import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=lambda *a: os.path.join(ROOT,*a)
os.makedirs(P('build'),exist_ok=True)
"""리빌 버전(kleague-wrapped-reveal.html)을 배포용 site/index.html로 변환."""
import re,sys
SITE_URL=sys.argv[1] if len(sys.argv)>1 else "https://kleague-recap-2026.dosogoso.workers.dev"
# 방문 통계. 비워 두면 해당 스크립트와 안내 문구를 넣지 않아요.
GOATCOUNTER_CODE="kleague-recap-2026"   # goatcounter.com 사이트 코드 (예: "jikgwan2026" → jikgwan2026.goatcounter.com)
CF_BEACON_TOKEN="a036a31d357745c4b237576f6c08b71f"    # Cloudflare Web Analytics 스니펫의 data-cf-beacon token 값
src=open(P('build','reveal.html'),encoding='utf-8').read()
src=re.sub(r'^<title>.*?</title>\n','',src,count=1)
src=src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','',1)
assert 'window.claude' in src
old=src[src.index('async function saveBlob(b,name){'):src.index('function showImg(url){')]
new=r'''const INAPP=/KAKAOTALK|Instagram|FBAN|FBAV|Line\/|NAVER\(inapp|everytimeApp/i.test(navigator.userAgent);
async function saveBlob(b,name){if(INAPP)return"fallback";
  try{const u=URL.createObjectURL(b),a=document.createElement("a");a.href=u;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000);return"ok"}catch(e){return"fail"}}
function canShareFiles(){try{return !!(navigator.canShare&&navigator.canShare({files:[new File([new Blob(["x"],{type:"image/png"})],"x.png",{type:"image/png"})]}))}catch(e){return false}}
async function shareImage(){const toast=$("toast");if(!SHB.length)await buildShares();const o=SHB[shIdx()];if(!o)return;
  const fl=[new File([o.b],`2026-직관결산-${team}-${SHN[o.k]}.png`,{type:"image/png"})];
  /* 이미지와 함께 사이트 주소를 글로 넘김. 글을 받는 앱(카톡·메시지 등)은 붙이고, 인스타 스토리처럼 이미지만 받는 앱은 무시함. ref=share로 공유 유입을 구분 */
  let d={files:fl,title:"나의 2026 직관 결산",text:"나의 2026 K리그 직관 결산 카드\n내 결산도 만들어 보기: __SHARE_URL__"};
  try{if(navigator.canShare&&!navigator.canShare(d))d={files:fl,title:d.title}}catch(e){d={files:fl,title:d.title}}
  try{await navigator.share(d);toast.textContent=""}catch(e){if(e&&e.name!=="AbortError")toast.textContent="공유하지 못했어요. 저장 후 올려 주세요."}}
'''
src=src.replace(old,new.replace('__SHARE_URL__',SITE_URL+'/?ref=share'))
# share button next to save buttons
a='<button class="cta" id="saveimg" type="button">이 카드 저장</button>'
assert a in src
src=src.replace(a,'<button class="cta" id="shareimg" type="button" hidden>공유하기</button>'+a)
a='$("saveimg").onclick=saveImage;'
assert a in src
src=src.replace(a,a+'if(canShareFiles()){$("shareimg").hidden=false;$("shareimg").onclick=shareImage}',1)
# credit on setup
a='''      <div class="teams" id="teams"></div>
    </div>
  </section>'''
assert a in src
src=src.replace(a,'''      <div class="teams" id="teams"></div>
      <p class="credit">비공식 팬 프로젝트 · 경기 기록 출처: K리그 공식 홈페이지(kleague.com)</p>
    </div>
  </section>''',1)
src=src.replace('</style>','.credit{margin:28px 0 0;font-size:12px;opacity:.6;text-align:center}\n</style>',1)
desc="올해 다녀온 K리그 경기로 만드는 나만의 2026 직관 결산. 승률, 팬 타이틀, 직관 MVP, 선수 카드까지."
head=f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>나의 2026 직관 결산 · K리그</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#111111">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="2026 직관 결산">
<meta property="og:title" content="나의 2026 직관 결산">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE_URL}/">
<meta property="og:image" content="{SITE_URL}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE_URL}/og.png">
</head>
<body>
'''
n=src.count('`2026-직관결산-${team}-${SHN[o.k]}.png`')
assert n>=3,n
src=src.replace('`2026-직관결산-${team}-${SHN[o.k]}.png`','`jikgwan-2026-${(D.T[team].en||"team").toLowerCase().replace(/[^a-z0-9]+/g,"-")}-${o.k}.png`')
# ---- 방문 통계 (GOATCOUNTER_CODE / CF_BEACON_TOKEN이 있을 때만) ----
ANALYTICS_JS=r'''<script>
/* 이용 기록: GoatCounter 이벤트. 쿠키 없이 횟수만 센다. */
(()=>{const q=[];let n=0;
  const send=(path,title)=>{const g=window.goatcounter;if(g&&g.count){g.count({path,title:title||path,event:true});return true}return false};
  const ev=(path,title)=>{if(!send(path,title)){q.push([path,title]);if(n++<1)setTimeout(flush,1500)}};
  const flush=()=>{while(q.length&&send(...q[0]))q.shift();if(q.length&&n++<10)setTimeout(flush,1500)};
  window.trackEvent=ev;
  /* 바로가기 링크(?team=, #팀)로 들어온 경우 */
  try{const s=new URLSearchParams(location.search).get("team")||decodeURIComponent(location.hash.slice(1));
    if(s){const k=(typeof team==="string"&&team)||s.trim();ev("entry/team/"+k,"바로가기 유입: "+k)}}catch(e){}
  /* 팀 선택 */
  document.addEventListener("click",e=>{const b=e.target.closest("#teams button");if(b)ev("team/"+b.dataset.k,"팀 선택: "+b.dataset.k)},true);
  /* 결산 시작 / 마지막 카드 도착 (한 번 볼 때마다 한 번씩) */
  let ended=false;
  const s0=window.startStory;window.startStory=function(){ended=false;ev("story/start","결산 시작");return s0.apply(this,arguments)};
  const g0=window.go;window.go=function(){const r=g0.apply(this,arguments);
    try{if(!ended&&cards.length&&idx===cards.length-1){ended=true;ev("story/end","마지막 카드 도착")}}catch(e){}return r};
  /* 저장·공유 버튼 */
  const B={saveimg:["share/save-one","이미지 저장"],saveall:["share/save-all","전체 저장"],shareimg:["share/share","공유하기"],copy:["share/copy","요약 복사"]};
  document.addEventListener("click",e=>{const b=e.target.closest("button[id]");if(b&&B[b.id])ev(...B[b.id])},true);
})();
</script>'''
if GOATCOUNTER_CODE or CF_BEACON_TOKEN:
    tail=''
    if GOATCOUNTER_CODE:
        assert re.fullmatch(r'[a-z0-9-]+',GOATCOUNTER_CODE),GOATCOUNTER_CODE
        for fn in ('function startStory(','function go(','id="teams"','id="saveimg"','id="saveall"','id="copy"'):
            assert fn in src,fn
        tail+=ANALYTICS_JS+f'\n<script data-goatcounter="https://{GOATCOUNTER_CODE}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n'
    if CF_BEACON_TOKEN:
        assert re.fullmatch(r'[0-9a-f]{32}',CF_BEACON_TOKEN),CF_BEACON_TOKEN
        tail+=f'''<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{CF_BEACON_TOKEN}"}}'></script>\n'''
    src=src+'\n'+tail
open(P('public','index.html'),'w',encoding='utf-8',newline='\n').write(head+src+'\n</body>\n</html>\n')
print('ok',len(head+src))
