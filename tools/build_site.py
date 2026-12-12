import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=lambda *a: os.path.join(ROOT,*a)
os.makedirs(P('build'),exist_ok=True)
"""리빌 버전(kleague-wrapped-reveal.html)을 배포용 site/index.html로 변환."""
import re,sys
SITE_URL=sys.argv[1] if len(sys.argv)>1 else "https://kleague-recap-2026.dosogoso.workers.dev"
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
  try{await navigator.share({files:[new File([o.b],`2026-직관결산-${team}-${SHN[o.k]}.png`,{type:"image/png"})],title:"나의 2026 직관 결산"});toast.textContent=""}catch(e){if(e&&e.name!=="AbortError")toast.textContent="공유하지 못했어요. 저장 후 올려 주세요."}}
'''
src=src.replace(old,new)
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
open(P('public','index.html'),'w',encoding='utf-8').write(head+src+'\n</body>\n</html>\n')
print('ok',len(head+src))
