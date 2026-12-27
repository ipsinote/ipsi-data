"""일정이 남은 기관만 읽는지 시험(2026-12-27) — python scripts/test_live_only.py (네트워크 없음)"""
import datetime as dt, json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_official as fo
F = []
def ok(c, m): print(('ok  ' if c else 'FAIL ') + m); (None if c else F.append(m))
T = dt.date(2026, 12, 27)
tg = [{'id': 'n12', 'org': '남음'}, {'id': 'n00', 'org': '손 뗌'}, {'id': 'n01', 'org': '끝남'}, {'id': 'u-snu', 'org': '입학처'}]
k, r = fo.live_only(tg, {'live': ['n12'], 'made': '2026-12-27'}, T)
ok([t['id'] for t in k] == ['n12', 'u-snu'] and [x['id'] for x in r] == ['n00', 'n01'], '남은 곳과 입학처 게시판만 읽음')
ok(fo.live_only(tg, {'made': '2026-12-27'}, T) == (tg, []), 'live 칸이 없으면 모두 읽음(옛 목록)')
ok([t['id'] for t in fo.live_only(tg, {'live': [], 'made': '2026-12-27'}, T)[0]] == ['u-snu'], 'live가 빈 목록이면 기관은 모두 쉼(일정이 남은 곳이 없는 철)')
ok(fo.live_only(tg, {'live': ['n12'], 'made': '2026-12-01'}, T) == (tg, []), '목록이 14일 넘게 낡으면 모두 읽음')
ok(fo.live_only(tg, {'live': ['n12']}, T) == (tg, []), '만든 날이 없으면 모두 읽음')
d = tempfile.mkdtemp(); w = lambda n, o: json.dump(o, open(os.path.join(d, n), 'w', encoding='utf-8'), ensure_ascii=False)
pg = [{'kind': 'post', 'url': 'https://www.sen.go.kr/1'}]
w('targets.json', {'targets': [{'id': 'n12', 'org': '남음', 'pages': pg}, {'id': 'n00', 'org': '손 뗌', 'pages': pg}]})
w('targets_auto.json', {'made': fo.kst_now().date().isoformat(), 'live': ['n12', 'n33'], 'targets': []})
w('routes.json', {'orgs': {i: {'org': i, 'routes': [{'rank': 1, 'kind': 'post', 'url': 'https://www.sen.go.kr/2'}]} for i in ('n33', 'n31')}})
c = fo.load_targets(os.path.join(d, 'targets.json'))
ok([t['id'] for t in c['targets']] == ['n12', 'n33'] and sorted(x['id'] for x in c['rest']) == ['n00', 'n31'], '세 목록(손·자동·경로 대장)을 합친 뒤에 가름')
print(json.dumps({'FAILS': len(F), 'fails': F}, ensure_ascii=False)); sys.exit(1 if F else 0)
