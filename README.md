# K리그 직관 결산 2026

> 올해 다녀온 경기로 만드는 나만의 K리그 결산 카드.

응원하는 팀과 올해 직접 보러 간 경기를 고르면, 그 경기들의 기록으로 1년 직관을 스토리 카드로 결산해 주는 사이트예요. 로그인 없이 휴대폰과 PC에서 바로 쓸 수 있어요.

- 사이트: https://kleague-recap-2026.dosogoso.workers.dev

<p align="center">
  <img src="docs/screenshot.png" alt="첫 화면: '당신의 K리그 2026' 제목 아래 K리그1·K리그2 전환 버튼과 서울, 대전, 울산 등 12개 팀이 유니폼 그림과 함께 카드로 놓여 있다" width="720" />
</p>

## 어떻게 동작하나요

1. **팀 고르기**: K리그1·K리그2 팀이 최종 순위 순서로 놓여 있어요.
2. **경기 고르기**: 그 팀의 시즌 경기 중 직접 보러 간 경기를 눌러 고릅니다.
3. **결산 보기**: 고른 경기의 결과·관중·선수 평점으로 스토리 카드가 한 장씩 넘어가요.

카드에 나오는 것:

- **직관 기록**: 다녀온 경기 수와 결과, 직관에서 본 골, 함께 있던 관중 수, 나의 경기장
- **팬 유형**: 직관 기록에 따라 12번째 선수, 승리 요정, 홈 지킴이, 원정 개척자, 골 잔치 관람객, 의리의 동반자 중 하나
- **직관 MVP**: 내가 본 경기에서 평점이 가장 높았던 선수와, 유독 내가 본 경기에서 더 잘한 선수
- **시즌 이야기**: 우승·승격·잔류 축하 카드, 득점왕 레이스(관련 팀만)

마지막에는 결산을 세로 이미지(1080×1920)로 저장하거나, 휴대폰 공유하기·요약 복사로 나눌 수 있어요.

### 팀 바로가기 링크

주소 뒤에 `?team=팀`을 붙이면 그 팀의 경기 고르기 화면으로 바로 열려요. 한글 이름(`?team=대구`)도 되고, `#daegu`처럼 써도 돼요.

예: `https://kleague-recap-2026.dosogoso.workers.dev/?team=daegu`

<details>
<summary>팀별 링크 끝</summary>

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

</details>

## 데이터 출처

- 경기 결과·관중·선수 평점·득점 기록: K리그 공식 홈페이지(kleague.com)
- 원정 관중 수: K리그 데이터포털(portal.kleague.com)의 관중 현황
- 기록은 `data/kleague-2026.json`을 마지막으로 받은 날 기준이에요.

K리그·한국프로축구연맹과 관계없는 비공식 팬 프로젝트예요. 위 사이트 자료의 이용 조건은 아직 따로 확인하지 않았어요.

## 개인정보와 방문 통계

- 로그인이 없고, 고른 팀과 경기는 내 브라우저(`localStorage`)에만 저장돼요.
- 방문 수와 버튼 사용 횟수만 셉니다. GoatCounter와 Cloudflare Web Analytics를 쓰고, 둘 다 쿠키를 쓰지 않아요. 무엇을 세는지는 아래 "방문 통계"에 있어요.

## 폴더 구조

```
public/                         배포되는 폴더 (빌드 결과)
src/kleague-wrapped-cards.html  원본. 카드 내용·문구·경기 데이터는 전부 여기서 고침
tools/
  build_reveal.py               원본 → build/reveal.html (오로라 배경, 테마 색 입히기)
  build_site.py                 build/reveal.html → public/index.html (링크 미리보기, 저장·공유 버튼, 통계)
  collect.js                    kleague.com에서 기록을 받는 브라우저 콘솔 스크립트
  update.py                     받은 기록을 원본에 반영
data/kleague-2026.json          마지막으로 받은 기록
docs/                           README 이미지
wrangler.jsonc                  Cloudflare Workers 배포 설정
```

`build/`는 중간 산출물이라 커밋하지 않아요.

## 관리

### 빌드

```bash
python3 tools/build_reveal.py
python3 tools/build_site.py
```

Windows에서는 `python3` 대신 `python`을 써요. Windows의 파이썬은 줄바꿈을 CRLF로 저장해서, 그대로 커밋하면 파일 전체가 바뀐 것처럼 보여요. 커밋 전에 `public/index.html`의 줄바꿈을 LF로 바꿔요(Git Bash: `sed -i 's/\r$//' public/index.html`).

`public/index.html`이 새로 만들어지면 커밋·푸시 → Cloudflare Workers Builds가 자동 배포.

### 기록 업데이트

1. kleague.com 아무 페이지에서 개발자 도구 콘솔을 열고 `tools/collect.js` 내용을 붙여넣어 실행 → `kleague-2026.json` 다운로드
2. `python3 tools/update.py data/kleague-2026.json src/kleague-wrapped-cards.html`
3. 위 빌드 두 줄 실행 → 커밋·푸시

원정 관중(awf)은 kleague.com에 없어서 `update.py`가 새 경기 목록만 출력해요. 데이터포털(portal.kleague.com) 관중 현황 → 경기별에서 확인해서 원본 RAW 해당 줄 끝에 숫자를 붙여요.

RAW 한 줄 형식: `MMDD 라운드 홈 원정 홈골 원정골 관중 원정관중`

### 배포 (Cloudflare Workers Builds)

`main`에 푸시하면 자동 배포돼요. Cloudflare가 새 Git 연결 프로젝트에 Pages 대신 Workers Builds를 안내해서, Pages가 아니라 Workers로 배포해요.

- 연결 방법: dash.cloudflare.com → Workers & Pages → **Create application** → **From Git repository** → **Continue with GitHub** → 이 저장소 선택
- Worker 이름: `kleague-recap-2026` (`wrangler.jsonc`의 `name`과 같아야 하고, 다르면 빌드가 실패해요)
- Build command: 비움 / Deploy command: `npx wrangler deploy` (기본값)
- 주소: `https://<Worker 이름>.<계정 서브도메인>.workers.dev` → 계정 서브도메인은 `dosogoso`

`tools/build_site.py`의 기본 주소는 위 주소로 맞춰 두었어요. 주소가 바뀌면 `python3 tools/build_site.py https://새주소` 로 다시 빌드해요(링크 미리보기용 `og:url`, `og:image`).

### 방문 통계

`tools/build_site.py` 맨 위의 두 값으로 켜고 꺼요. 비워 두면 스크립트를 넣지 않아요. 화면에는 통계 안내 문구를 넣지 않아요.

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
