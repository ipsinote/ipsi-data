"""끊김에 견디는지 점검(2027-01-02). 네트워크 없이 1초 안에 돈다: python scripts/test_retry.py
실제로 난 두 일을 그대로 흉내 낸다 — ① 1/1 23:56: 나이스 주소를 한 번 못 찾아 13초 만에 실패(학교 목록 0곳)
② 12/31 23:30: 받다가 주소를 못 찾기 시작해 1,721곳 중 558곳을 못 받고도 성공으로 적힘.
시계와 인터넷은 가짜다: sleep은 시계만 돌리고, 끊긴 시간대에는 주소 찾기가 실패한다.
옛 코드에서 걸리는지 보려면: SCRIPTS_DIR=<옛 scripts 폴더> python scripts/test_retry.py"""
import contextlib, io, json, os, re, socket, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
sys.path.insert(0, os.environ.get('SCRIPTS_DIR') or os.path.dirname(os.path.abspath(__file__)))

KEY = 'SECRETKEY123'
os.environ['NEIS_KEY'] = KEY
clock, down, broken, calls = [0.0], [], set(), [0]      # down = [(시작, 끝)] 끊긴 시간대(초) · broken = 늘 시간 초과인 학교
time.sleep = lambda s: clock.__setitem__(0, clock[0] + s)   # 아래 import보다 먼저 — 받는 코드가 이 가짜 sleep을 씀


class Resp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): return False


def fake_open(url, timeout=60):
    calls[0] += 1
    clock[0] += 0.5
    if any(a <= clock[0] < b for a, b in down):
        clock[0] += 10
        raise urllib.error.URLError(socket.gaierror(-3, 'Temporary failure in name resolution'))
    q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
    if q.get('SD_SCHUL_CODE') in broken:
        clock[0] += timeout
        raise TimeoutError('The read operation timed out')
    if q.get('KEY') != KEY:
        raise urllib.error.HTTPError(url, 403, 'Forbidden', {}, None)
    service = urllib.parse.urlsplit(url).path.rsplit('/', 1)[1]
    if service == 'schoolInfo':
        n, i = 2500, int(q['pIndex'])
        rows = [{'SD_SCHUL_CODE': 'C%04d' % k, 'ATPT_OFCDC_SC_CODE': 'B10', 'SCHUL_NM': '학교%d' % k, 'SCHUL_KND_SC_NM': '중학교',
                 'LCTN_SC_NM': '서울특별시', 'ORG_RDNMA': '서울특별시 종로구 길 1'} for k in range((i - 1) * 1000, min(n, i * 1000))]
    else:
        n, rows = 1, [{'EVENT_NM': '1학기 중간고사', 'AA_YMD': '20270420', 'ONE_GRADE_EVENT_YN': 'Y'}]
    return Resp(json.dumps({service: [{'head': [{'list_total_count': n}, {'RESULT': {'CODE': 'INFO-000'}}]}, {'row': rows}]}).encode())


urllib.request.urlopen = fake_open
import datetime
import fetch_exams, fetch_schools   # noqa: E402
import neis   # noqa: E402
code_of = getattr(neis, 'exit_code', lambda e: 1)   # 75 = 나이스가 안 열림(메일 없이 끝내고 결과 기록에만 실패)
last = [0]

fails = []
def check(name, ok, note=''):
    print(('ok  ' if ok else 'FAIL') + ' ' + name + (' — ' + str(note) if note != '' else ''))
    if not ok:
        fails.append(name)


def run(mod, n=100, outage=(), bad=()):
    """한 번 실행 → (성공했나, 결과 기록, 걸린 초, 화면 글)"""
    clock[0], calls[0] = 0.0, 0
    down[:] = outage; broken.clear(); broken.update(bad)
    log = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(log):
        mod.OUT = tmp
        if mod is fetch_exams:
            rows = ['code,atpt,name,kind,level,hstype,sido,sigungu'] + ['C%04d,B10,학교%d,중학교,m,,서울,종로구' % (i, i) for i in range(n)]
            open(os.path.join(tmp, 'schools.csv'), 'w', encoding='utf-8-sig').write('\n'.join(rows) + '\n')
        try:
            mod.main(**({'now': datetime.datetime(2027, 1, 2, 10, 0)} if mod is fetch_exams else {})); ok = True
        except Exception as e:
            ok = False; last[0] = code_of(e); print('실패:', re.sub(r'KEY=[^&\s]+', 'KEY=***', str(e)))
        f = os.path.join(tmp, 'exams_run.json' if mod is fetch_exams else 'run.json')
        rec = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
        if mod is fetch_exams and rec:
            rec['saved'] = len(json.load(open(os.path.join(tmp, 'exams.json'), encoding='utf-8'))['schools'])
    return ok, rec, clock[0], log.getvalue()


# 학교 목록
ok, rec, t, _ = run(fetch_schools)
check('학교 목록: 안 끊기면 2,500곳', ok and rec.get('schools') == 2500)
ok, rec, t, log1 = run(fetch_schools, outage=[(0, 13)])
check('학교 목록: 1/1처럼 13초 끊겨도 받음', ok and rec.get('schools') == 2500, '%d초' % t)
ok, rec, t, _ = run(fetch_schools, outage=[(0, 600)])
check('학교 목록: 10분 끊겨도 받음', ok and rec.get('schools') == 2500, '%d초' % t)
ok, rec, t, _ = run(fetch_schools, outage=[(0, 10 ** 9)])
check('학교 목록: 내내 끊기면 실패로 끝남(30분 안)', not ok and not rec and t < 1800, '%d초' % t)
check('학교 목록: 그 실패는 "안 열림"(75)으로 갈라짐', last[0] == 75, last[0])

# 시험 날짜(학교마다 한 번)
ok, rec, t, _ = run(fetch_exams)
check('시험 날짜: 안 끊기면 100곳 · 오류 0', ok and rec['fetched'] == 100 and rec['errors'] == 0)
ok, rec, t, log2 = run(fetch_exams, outage=[(30, 330)])
check('시험 날짜: 중간에 5분 끊겨도 100곳 모두', ok and rec['fetched'] == 100 and rec['errors'] == 0, '받음 %d · 오류 %d · %d초' % (rec['fetched'], rec['errors'], t))
ok, rec, t, _ = run(fetch_exams, outage=[(54, 10 ** 9)])
check('시험 날짜: 12/31처럼 3분의 1을 못 받으면 실패로 적힘', not ok and rec['errors'] >= 30, '받음 %d · 오류 %d · %s' % (rec['fetched'], rec['errors'], '성공' if ok else '실패'))
check('시험 날짜: 그 실패도 "안 열림"(75)으로 갈라짐', last[0] == 75, last[0])
check('시험 날짜: 그래도 받은 것은 저장', rec['saved'] == rec['fetched'] >= 50, rec['saved'])
ok, rec, t, _ = run(fetch_exams, bad=['C0010'])
check('시험 날짜: 늘 안 되는 학교 1곳이 나머지를 막지 않음', ok and rec['fetched'] == 99 and rec['errors'] == 1)
ok, rec, t, _ = run(fetch_exams, bad=['C0010', 'C0011', 'C0012', 'C0013'])
check('시험 날짜: 안 되는 학교 4곳이 이어져도 나머지 96곳은 받음', ok and rec['fetched'] == 96 and rec['errors'] == 4)
check('인증키가 화면 글에 없음', KEY not in log1 + log2)

# 나이스가 답으로 준 오류·4xx는 기다리지 않음
os.environ['NEIS_KEY'] = 'WRONG'
ok, rec, t, _ = run(fetch_schools)
check('키가 틀리면(4xx) 기다리지 않고 바로 실패', not ok and calls[0] == 1 and t < 5, '부름 %d번' % calls[0])
check('키가 틀린 것은 우리가 고칠 것 — 메일 오는 실패(1)', last[0] == 1, last[0])

print('FAILS:', fails); sys.exit(1 if fails else 0)
