#!/usr/bin/env python3
"""collect.js로 받은 kleague-2026.json을 index.html에 반영합니다.

사용법:  python3 scripts/update.py kleague-2026.json [index.html]

바뀌는 것: 경기 결과(RAW), 선수 기록(REC_N, REC_RAW), 기준일(ASOF), 득점왕 레이스 카드(2026-12-13 DS 결정으로 득점왕 구단에만 '축하해요 · 득점왕' 카드로 바뀌어, 지금은 이 스크립트가 고치지 않음).
그대로 두는 것: 원정 관중 수(공식 데이터 포털 값), 팀별 사실 카드 문구, 우승·승격 확정일(SEASON_EVENTS).
새로 끝난 경기는 원정 관중 수 없이 들어가요(같은 편 관중 계산에서 0으로 취급).
데이터 포털(portal.kleague.com) 관중 정보의 '원정팀' 값을 RAW 줄 끝에 붙이면 정확해져요.
"""
import json, re, sys, collections

src = sys.argv[1]
path = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
D = json.load(open(src, encoding='utf-8'))
s = open(path, encoding='utf-8').read()

m = re.search(r'const RAW\s*=\s*\{\s*k1:`(.*?)`,\s*k2:`(.*?)`\s*\};', s, re.S)
assert m, 'RAW 블록을 찾지 못했어요'
old_awf = {}
for lg, txt in (('k1', m.group(1)), ('k2', m.group(2))):
    for l in txt.strip().split('\n'):
        p = l.split()
        if len(p) >= 8:
            old_awf[(lg, p[0], p[2], p[3])] = p[7]

raw = {'k1': [], 'k2': []}
last = {'k1': '', 'k2': ''}
rnd = {}
ended_r = collections.defaultdict(int)
missing = []
for g in sorted(D['schedule'], key=lambda g: (g['date'], g['h'])):
    lg = 'k%d' % g['lg']
    rnd[(lg, g['date'], g['h'], g['a'])] = g['round']
    if g['end']:
        awf = old_awf.get((lg, g['date'], g['h'], g['a']))
        if awf is None: missing.append(f"{g['date']} {g['h']}-{g['a']}")
        raw[lg].append(f"{g['date']} {g['round']} {g['h']} {g['a']} {g['hg']} {g['ag']} {g['aud']}" + (f" {awf}" if awf else ""))
        last[lg] = max(last[lg], g['date'])
        ended_r[lg] = max(ended_r[lg], g['round'])
    else:
        raw[lg].append(f"{g['date']} {g['round']} {g['h']} {g['a']} - -")
s = s[:m.start()] + 'const RAW={k1:`' + '\n'.join(raw['k1']) + '`,k2:`' + '\n'.join(raw['k2']) + '`};' + s[m.end():]

i, j = s.index('const REC_N='), s.index('const ASOF=')
s = (s[:i] + 'const REC_N=' + json.dumps(D['names'], ensure_ascii=False) + ';\nconst REC_RAW={k1:`'
     + '\n'.join(D['rec']['k1']) + '`,k2:`' + '\n'.join(D['rec']['k2']) + '`};\n' + s[j:])

asof = lambda d: f"{int(d[:2])}월 {int(d[2:])}일 경기까지"
s = re.sub(r'const ASOF=\{[^}]*\};', 'const ASOF={k1:"%s",k2:"%s"};' % (asof(last['k1']), asof(last['k2'])), s, count=1)

# 득점왕 레이스: K1은 전 라운드, K2는 정규 라운드(플레이오프 제외)
RX = re.compile(r'^([0-9a-z]+?)([ab])(\d+)(?:g(\d+))?(?:s(\d+))?(?:o(\d+))?$')
def leaders(lg, maxr):
    G, team = collections.Counter(), {}
    for line in D['rec'][lg]:
        key, mom, ps = line.split('|'); d, h, a = key.split(' ')
        if rnd.get((lg, d, h, a), 0) > maxr: continue
        for x in ps.split():
            mm = RX.match(x)
            if not mm: continue
            i = int(mm.group(1), 36); team[i] = h if mm.group(2) == 'a' else a; G[i] += int(mm.group(4) or 0)
    top = G.most_common(12); cut = top[4][1]
    return [(D['names'][i], team[i], n) for i, n in top if n >= cut][:6]
def race(rows, eb, note):
    h = {}
    for n, t, g in rows:
        rk = 1 + sum(1 for x in rows if x[2] > g); joint = sum(1 for x in rows if x[2] == g) > 1
        if t not in h:
            h[t] = f'{n}, {g}골로 득점 선두' if rk == 1 and not joint else f'{n}, {g}골로 득점 {"공동 " if joint else ""}{rk}위'
    return ('   {teams:' + json.dumps(list(h), ensure_ascii=False) + ',race:true,eb:"' + eb + '",h:' + json.dumps(h, ensure_ascii=False)
            + ',\n    rows:' + json.dumps([[n, t, g, t] for n, t, g in rows], ensure_ascii=False)
            + ',\n    note:"' + note + '",chip:"실제 기록"},\n')
k1max = ended_r['k1']
s = re.sub(r'   \{teams:\[[^\]]*\],race:true,eb:"득점왕 레이스".*?chip:"실제 기록"\},\n',
           lambda _: race(leaders('k1', 99), '득점왕 레이스', f'{k1max}라운드까지'), s, count=1, flags=re.S)
s = re.sub(r'   \{teams:\[[^\]]*\],race:true,eb:"득점왕".*?chip:"실제 기록"\},\n',
           lambda _: race(leaders('k2', 34), '득점왕', '정규 라운드 기준'), s, count=1, flags=re.S)

open(path, 'w', encoding='utf-8').write(s)
print('반영 완료:', path)
print('  K1 경기', len(raw['k1']), '/ K2 경기', len(raw['k2']), '/ 선수', len(D['names']))
print('  기준일', asof(last['k1']), '·', asof(last['k2']))
if missing:
    print('  원정 관중 수가 없는 새 경기(데이터 포털에서 확인 후 줄 끝에 숫자 추가):', ', '.join(missing))
