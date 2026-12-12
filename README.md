# K리그 직관 결산 2026

팀을 고르고 올해 다녀온 경기를 고르면, 스토리 카드로 1년 직관을 결산해 주는 정적 사이트예요.

- 사이트: https://kleague-recap-2026.dosogoso.workers.dev
- 저장소: `dosogoso/jikgwan2026` (비공개)
- 배포: Cloudflare Workers Builds. `main`에 푸시하면 자동 배포돼요.

## 폴더 구성

| 경로 | 역할 |
|---|---|
| `public/` | **배포되는 폴더** (`wrangler.jsonc`의 `assets.directory`) |
| `wrangler.jsonc` | Cloudflare Workers 배포 설정. `name`은 Cloudflare의 Worker 이름(`kleague-recap-2026`)과 같아야 해요 |
| `src/kleague-wrapped-cards.html` | **원본**. 카드 내용·문구·데이터(RAW, REC_N, REC_RAW, ASOF, LEAGUES)는 전부 여기서 고쳐요 |
| `tools/build_reveal.py` | 원본 → `build/reveal.html` (리빌 디자인: 오로라 배경, 테마 색 등 입힘) |
| `tools/build_site.py` | `build/reveal.html` → `public/index.html` (메타·OG 태그, 저장/공유 버튼 등) |
| `tools/collect.js` | kleague.com에서 경기·선수 기록을 받아 `kleague-2026.json`으로 내려받는 브라우저 콘솔 스크립트 |
| `tools/update.py` | `kleague-2026.json`을 원본에 반영 |
| `data/kleague-2026.json` | 마지막으로 받은 기록 (12/6 기준) |

`build/`는 중간 산출물이라 커밋하지 않아요.

## 빌드

```bash
python3 tools/build_reveal.py
python3 tools/build_site.py
```

Windows에서는 `python3` 대신 `python`을 써요. Windows의 파이썬은 줄바꿈을 CRLF로 저장해서, 그대로 커밋하면 파일 전체가 바뀐 것처럼 보여요. 커밋 전에 `public/index.html`의 줄바꿈을 LF로 바꿔요(Git Bash: `sed -i 's/\r$//' public/index.html`).

`public/index.html`이 새로 만들어지면 커밋·푸시 → Cloudflare Workers Builds가 자동 배포.

## 기록 업데이트

1. kleague.com 아무 페이지에서 개발자 도구 콘솔을 열고 `tools/collect.js` 내용을 붙여넣어 실행 → `kleague-2026.json` 다운로드
2. `python3 tools/update.py data/kleague-2026.json src/kleague-wrapped-cards.html`
3. 위 빌드 두 줄 실행 → 커밋·푸시

원정 관중(awf)은 kleague.com에 없어서 `update.py`가 새 경기 목록만 출력해요. 데이터포털(portal.kleague.com) 관중 현황 → 경기별에서 확인해서 원본 RAW 해당 줄 끝에 숫자를 붙여요.

RAW 한 줄 형식: `MMDD 라운드 홈 원정 홈골 원정골 관중 원정관중`

## Cloudflare 배포 (Workers Builds)

2026-12-12에 연결했어요. Cloudflare가 새 Git 연결 프로젝트에 Pages 대신 Workers Builds를 안내해서, Pages가 아니라 Workers로 배포해요.

- 연결 방법: dash.cloudflare.com → Workers & Pages → **Create application** → **From Git repository** → **Continue with GitHub** → 이 저장소 선택
- Worker 이름: `kleague-recap-2026` (`wrangler.jsonc`의 `name`과 같아야 하고, 다르면 빌드가 실패해요)
- Build command: 비움 / Deploy command: `npx wrangler deploy` (기본값)
- 주소: `https://<Worker 이름>.<계정 서브도메인>.workers.dev` → 계정 서브도메인은 `dosogoso`

`tools/build_site.py`의 기본 주소는 위 주소로 맞춰 두었어요. 주소가 바뀌면 `python3 tools/build_site.py https://새주소` 로 다시 빌드해요(링크 미리보기용 `og:url`, `og:image`).

## 방문 통계

`tools/build_site.py` 맨 위의 두 값으로 켜고 꺼요. 비워 두면 스크립트를 넣지 않아요. 화면에 통계 안내 문구는 넣지 않아요(2026-12-12 DS 결정).

- `GOATCOUNTER_CODE = "kleague-recap-2026"` → 통계 화면 https://kleague-recap-2026.goatcounter.com (2026-12-12부터)
- `CF_BEACON_TOKEN` → Cloudflare Web Analytics (2026-12-12부터). 대시보드 왼쪽 Web Analytics에서 확인

GoatCounter 이벤트(쿠키 없이 횟수만):

| 이름 | 언제 |
|---|---|
| `entry/team/<팀>` | `?team=` 또는 `#팀` 바로가기로 들어옴 (영문·한글 링크를 한글 팀 이름으로 합침) |
| `team/<팀>` | 팀 선택 |
| `story/start` | "결산 보기" |
| `story/end` | 마지막 카드 도착 (결산 한 번에 한 번) → 완주율 = end ÷ start |
| `share/save-one`, `share/save-all`, `share/share`, `share/copy` | 이미지 저장, 전체 저장, 공유하기(휴대폰), 요약 복사 |

## 팀 바로가기 링크

주소 뒤에 `?team=팀` 을 붙이면 그 팀의 경기 고르기 화면으로 바로 열려요. 한글 이름(`?team=대구`)도 되고, `#daegu`처럼 써도 돼요.

| 팀 | 링크 끝 | 팀 | 링크 끝 |
|---|---|---|---|
| 서울 | `?team=seoul` | 수원 | `?team=suwon` |
| 울산 | `?team=ulsan` | 수원FC | `?team=suwonfc` |
| 전북 | `?team=jeonbuk` | 서울E | `?team=seouleland` |
| 강원 | `?team=gangwon` | 대구 | `?team=daegu` |
| 제주 | `?team=jeju` | 부산 | `?team=busan` |
| 대전 | `?team=daejeon` | 화성 | `?team=hwaseong` |
| 인천 | `?team=incheon` | 성남 | `?team=seongnam` |
| 안양 | `?team=anyang` | 경남 | `?team=gyeongnam` |
| 포항 | `?team=pohang` | 충남아산 | `?team=asan` |
| 김천 | `?team=gimcheon` | 김포 | `?team=gimpo` |
| 부천 | `?team=bucheon` | 천안 | `?team=cheonan` |
| 광주 | `?team=gwangju` | 안산 | `?team=ansan` |
| | | 용인 | `?team=yongin` |
| | | 파주 | `?team=paju` |
| | | 충북청주 | `?team=cheongju` |
| | | 전남 | `?team=jeonnam` |
| | | 김해 | `?team=gimhae` |

예: `https://kleague-recap-2026.dosogoso.workers.dev/?team=daegu`
