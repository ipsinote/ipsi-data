"""시험 날짜 나눠 받기(rotate) 점검(2026-12-09). 네트워크 없이 돈다: python scripts/test_rotate.py
12/7 깃허브 예약이 통째로 빠지고 12/4·12/8 실행이 자정을 넘겨 돌아, 날짜(toordinal % 7)로 정하던 몫 둘이 1주일 더 밀렸다
(중·고 1,639곳이 8~11일 묵음). 이제 받은 날이 오래된 학교부터 받으니 빠진 날이 있어도 다음 실행이 밀린 학교를 먼저 받는지 본다."""
import datetime, json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import fetch_exams
from fetch_exams import pick_today

fails = []
def check(name, ok):
    print(('ok  ' if ok else 'FAIL') + ' ' + name)
    if not ok:
        fails.append(name)

D = datetime.date(2026, 12, 9)
def day(n):
    return (D - datetime.timedelta(days=n)).isoformat()
def mk(n, lv='m', pre='S'):
    return [{'code': '%s%04d' % (pre, i), 'level': lv} for i in range(n)]

# ① 평소: 7일에 걸쳐 고르게 받은 70곳 → 가장 오래된 10곳(6일 전)만
sc = mk(70)
got = {s['code']: {'at': day(i // 10)} for i, s in enumerate(sc)}
p = pick_today(sc, 'rotate', D, got)
check('평소 1/7(10곳)', len(p) == 10 and all(got[s['code']]['at'] == day(6) for s in p))
# ② 하루 빠짐: 7일·8일 묵은 곳이 20곳 → 20곳 모두(1/7보다 많아도)
got = {s['code']: {'at': day(i // 10 + 2)} for i, s in enumerate(sc)}
p = pick_today(sc, 'rotate', D, got)
check('밀린 곳 전부(20곳)', len(p) == 20 and {got[s['code']]['at'] for s in p} == {day(7), day(8)})
# ③ 같은 날 받은 곳끼리는 중·고 먼저
sc2 = mk(5, 'e', 'E') + mk(5, 'h', 'H')
got2 = {s['code']: {'at': day(3)} for s in sc2}
p = pick_today(sc2, 'rotate', D, got2)
check('같은 날이면 중·고 먼저', [s['level'] for s in p] == ['h', 'h'])
# ④ all은 전부
check('all은 전부', len(pick_today(sc, 'all', D, {})) == 70)

# ⑤ 60일 흉내: 7일마다 하루씩 예약이 빠지고, 실행 한도(MAX_PER_RUN)는 1/7의 1.4배 — 가장 오래 묵은 학교가 몇 일인지
def simulate(pick, n=700, days=60, cap=140, skip=lambda d: d % 7 == 3):
    start = datetime.date(2026, 10, 1)
    at = {('S%04d' % i): start for i in range(n)}
    sc = mk(n)
    worst = 0
    for d in range(days):
        today = start + datetime.timedelta(days=d + 1)
        if not skip(d):
            for s in pick(sc, today, {c: {'at': v.isoformat()} for c, v in at.items()})[:cap]:
                at[s['code']] = today
        if d > 14:
            worst = max(worst, max((today - v).days for v in at.values()))
    return worst

import hashlib
def old_pick(sc, today, got):   # 12/9 전 방식(날짜로 몫)
    k = today.toordinal() % 7
    return [s for s in sc if int(hashlib.md5(s['code'].encode()).hexdigest(), 16) % 7 == k]
new_worst = simulate(lambda sc, t, g: pick_today(sc, 'rotate', t, g))
old_worst = simulate(old_pick)
print('   가장 오래 묵은 학교: 옛 방식 %d일 · 새 방식 %d일' % (old_worst, new_worst))
check('하루씩 빠져도 9일 안(새 방식)', new_worst <= 9)
check('옛 방식은 14일 넘게 묵음(시험이 옛 문제를 잡는지)', old_worst >= 14)

# ⑥ main 전체: 임시 폴더에서 가짜 학교 응답으로 — 밀린 학교를 먼저 받고 at이 오늘로 바뀜
with tempfile.TemporaryDirectory() as tmp:
    rows = ['code,atpt,name,kind,level,hstype,sido,sigungu']
    rows += ['C%04d,B10,학교%d,중학교,m,,서울,종로구' % (i, i) for i in range(70)]
    open(os.path.join(tmp, 'schools.csv'), 'w', encoding='utf-8-sig').write('\n'.join(rows) + '\n')
    ex = {'schools': {('C%04d' % i): {'r': '서울 종로구', 'n': '학교%d' % i, 'lv': 'm', 'at': day(i // 10 + 2), 'x': [], 'o': []} for i in range(70)}}
    json.dump(ex, open(os.path.join(tmp, 'exams.json'), 'w', encoding='utf-8'))
    fetch_exams.OUT, fetch_exams.PAUSE = tmp, 0
    asked = []
    fetch_exams.main(fetch_school=lambda s: asked.append(s['code']) or [], now=datetime.datetime(2026, 12, 9, 10, 0))
    out = json.load(open(os.path.join(tmp, 'exams.json'), encoding='utf-8'))['schools']
    check('main: 밀린 20곳을 받음', len(asked) == 20 and all(ex['schools'][c]['at'] in (day(7), day(8)) for c in asked))
    check('main: 받은 곳 at = 오늘', all(out[c]['at'] == D.isoformat() for c in asked))

print('FAILS:', fails); sys.exit(1 if fails else 0)
