"""나이스 교육정보 개방 포털 Open API 공통 도구.

- 인증키는 환경 변수 NEIS_KEY(GitHub 비밀 값)에서만 읽습니다. 코드·파일·기록에 남기지 않습니다.
- 한 번에 최대 1,000건씩 페이지를 넘겨 받습니다.
- 하루 호출 한도(ERROR-337)를 만나면 DailyLimit 예외를 내서, 그때까지 받은 것을 저장하고 멈추게 합니다.
- 잠깐 끊긴 것(주소를 못 찾음 · 시간 초과 · 연결 끊김 · 서버 5xx)은 기다렸다 다시 부릅니다(2027-01-02).
  2027-01-01 23:56 실행이 'Temporary failure in name resolution' 한 번에 13초 만에 실패했고, 12/31 실행은 같은 까닭으로
  1,721곳 중 558곳을 못 받고도 성공으로 적혔습니다. 점검: python scripts/test_retry.py
"""
import datetime
import http.client
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = 'https://open.neis.go.kr/hub/'
PAGE = 1000
SHORT = (5, 20)               # 한 번의 부름이 끊겼을 때 기다리는 초
LONG = (60, 120, 300, 600)    # 누리집이 통째로 안 열릴 때(모두 18분) — 그래도 안 되면 실패로 끝내고 예비 예약이 이어받음


class NeisError(RuntimeError):
    pass


class DailyLimit(NeisError):
    pass


def kst_now():
    return datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)


def kst_today():
    return kst_now().strftime('%Y-%m-%d')


def get_key():
    key = os.environ.get('NEIS_KEY', '').strip()
    if not key:
        raise NeisError('비밀 값 NEIS_KEY가 없습니다(저장소 Settings → Secrets and variables → Actions)')
    return key


def safe(msg):
    # never let the API key reach a log or a file
    return re.sub(r'KEY=[^&\s]+', 'KEY=***', str(msg))


def temporary(e):
    """잠깐 끊긴 것인가(다시 부르면 될 수 있나). 나이스가 답으로 준 오류(NeisError)와 4xx는 다시 불러도 같으므로 아님."""
    if isinstance(e, NeisError):
        return False
    if isinstance(e, urllib.error.HTTPError):
        return e.code >= 500 or e.code == 429
    # 주소 못 찾음·시간 초과·연결 끊김은 모두 OSError · 답이 JSON이 아니면(점검 안내 화면 등) 그것도 잠깐으로 봄
    return isinstance(e, (OSError, http.client.HTTPException, json.JSONDecodeError, UnicodeDecodeError))


def http_get(url, timeout=60):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return json.loads(r.read().decode('utf-8'))


def patient(call, waits=SHORT, sleep=time.sleep):
    """call()이 잠깐 끊기면 waits초씩 기다렸다 다시 부른다. 다 써도 안 되면 마지막 오류를 그대로 낸다."""
    for w in tuple(waits) + (None,):
        try:
            return call()
        except Exception as e:
            if w is None or not temporary(e):
                raise
            print('잠깐 끊김 — %d초 뒤 다시: %s' % (w, safe(e)), flush=True)
            sleep(w)


def fetch(service, params, key, get=http_get, pause=0.25, max_pages=200, waits=SHORT, sleep=time.sleep):
    """Return every row of one NEIS service for the given filters (empty list when there is no data)."""
    rows, page = [], 1
    while True:
        q = dict(params)
        q.update({'KEY': key, 'Type': 'json', 'pIndex': page, 'pSize': PAGE})
        url = BASE + service + '?' + urllib.parse.urlencode(q)
        d = patient(lambda: get(url), waits, sleep)
        if service not in d:
            res = d.get('RESULT', {})
            code, msg = res.get('CODE', ''), res.get('MESSAGE', '')
            if code == 'INFO-200':          # 해당하는 데이터가 없습니다
                return rows
            if code == 'ERROR-337':         # 일별 트래픽 제한
                raise DailyLimit('나이스 하루 호출 한도에 걸렸습니다: %s' % msg)
            raise NeisError('나이스 API 오류: %s %s' % (code, msg))
        head = d[service][0]['head']
        total = int(head[0]['list_total_count'])
        res = head[1]['RESULT']
        if res.get('CODE') != 'INFO-000':
            raise NeisError('나이스 API 오류: %s %s' % (res.get('CODE'), res.get('MESSAGE')))
        got = d[service][1]['row']
        rows.extend(got)
        if not got or len(rows) >= total or page >= max_pages:
            break
        page += 1
        time.sleep(pause)
    return rows
