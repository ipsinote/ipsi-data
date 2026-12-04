#!/usr/bin/env python3
"""read_target 경로 기억 시험(2026-12-04) — 네트워크 없이 read_pages를 바꿔 끼움.
① 지난번 3순위에서 'found-no-dates' → 이번엔 1순위부터 읽음 ② 지난번 3순위에서 'dates' → 3순위부터 읽음 ③ 모두 막히면 blocked-all."""
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_official as FO

FAILS = 0
def check(name, ok):
    global FAILS
    print(('ok  ' if ok else 'FAIL'), name)
    FAILS += 0 if ok else 1

def run(prev, results):
    d = tempfile.mkdtemp()
    if prev:
        json.dump(prev, open(os.path.join(d, 'x.json'), 'w'))
    calls = []
    def fake(F, cfg, tgt, pages, today):
        rank = pages[0]['rank']; calls.append(rank)
        return {'status': results[rank]}
    FO.read_pages, orig = fake, FO.read_pages
    try:
        tgt = {'id': 'x', 'pages': [{'kind': 'post', 'url': 'u1', 'rank': 1}],
               'routes': [{'rank': 2, 'pages': [{'kind': 'site', 'url': 'u2', 'rank': 2}]}, {'rank': 3, 'pages': [{'kind': 'board', 'url': 'u3', 'rank': 3}]}]}
        r = FO.read_target(None, {}, tgt, None, d)
    finally:
        FO.read_pages = orig
    return calls, r

c, r = run({'status': 'found-no-dates', 'route': 3}, {1: 'dates', 2: 'not-found', 3: 'found-no-dates'})
check('① 지난번 3순위 날짜 없음 → 1순위부터(1에서 날짜 찾고 멈춤)', c == [1] and r['route'] == 1 and r['status'] == 'dates')
c, r = run({'status': 'dates', 'route': 3}, {1: 'dates', 2: 'not-found', 3: 'dates'})
check('② 지난번 3순위 날짜 찾음 → 3순위부터', c == [3] and r['route'] == 3)
c, r = run(None, {1: 'robots', 2: 'error', 3: 'robots'})
check('③ 모두 막힘 → blocked-all', c == [1, 2, 3] and r['status'] == 'blocked-all')
c, r = run({'status': 'found-no-dates', 'route': 3}, {1: 'not-found', 2: 'robots', 3: 'found-no-dates'})
check('④ 1·2순위 못 찾음 → 3순위 날짜 없음으로 남음', c == [1, 2, 3] and r['route'] == 3 and r['status'] == 'found-no-dates')
print('FAILS', FAILS)
sys.exit(1 if FAILS else 0)
