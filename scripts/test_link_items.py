#!/usr/bin/env python3
"""link_items 시험 — 교육청 본청 글 첨부(goFileDown)와 학교 게시판 첨부(fn_fileDownload) 꼴(2026-12-16 ask-cl-readerntt-1216).

    python scripts/test_link_items.py   → 끝 줄 'FAILS 0'
"""
import importlib.util
import os

from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('fo', os.path.join(HERE, 'fetch_official.py'))
fo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fo)

HTML = '''<a href="javaScript:goFileDown('5669634299e5c16e075b15abb604cce1');" class="fileName">(붙임) 2027학년도 고등학교 입학전형 실시계획.pdf</a>
<a href="javascript:htmlDocTransView('5669634299e5c16e075b15abb604cce1')">새창 바로보기</a>
<a href="javascript:void(0);" onclick="preListen('https://www.ice.go.kr/upload/ice/na/bbs_1618/2026/11/x.pdf','a')">새창 바로듣기</a>
<a href="#" onclick="fn_fileDownload('aaaabbbbccccdddd1111')">학교 첨부.hwp</a>'''

fails = []


def check(name, ok):
    print(('ok   ' if ok else 'FAIL ') + name)
    if not ok:
        fails.append(name)


base = 'https://www.ice.go.kr/ice/na/ntt/selectNttInfo.do?mi=10889&bbsId=1618&nttSn=3382895'
got = dict(fo.link_items(BeautifulSoup(HTML, 'lxml'), base))
u = got.get('(붙임) 2027학년도 고등학교 입학전형 실시계획.pdf', '')
check('① 본청 글 goFileDown → /comm/nttFileDownload.do POST(fileKey·mi·bbsId·nttSn)',
      u == 'post:https://www.ice.go.kr/comm/nttFileDownload.do?fileKey=5669634299e5c16e075b15abb604cce1&mi=10889&bbsId=1618&nttSn=3382895')
check('② 바로보기·바로듣기(문서 보기·/upload/ 주소)는 첨부로 넣지 않음', not any('upload' in v or 'htmlDocTransView' in v for v in got.values()) and '새창 바로보기' not in got)
check('③ 학교 게시판 fn_fileDownload는 예전 그대로(/common/ GET)', got.get('학교 첨부.hwp') == 'https://www.ice.go.kr/common/nttFileDownload.do?fileKey=aaaabbbbccccdddd1111')
other = dict(fo.link_items(BeautifulSoup(HTML, 'lxml'), 'https://example.go.kr/board/view.do?id=1'))
check('④ na/ntt가 아닌 누리집에서는 goFileDown을 주소로 만들지 않음', not any('nttFileDownload' in v for v in other.values()))
print('FAILS', len(fails))
