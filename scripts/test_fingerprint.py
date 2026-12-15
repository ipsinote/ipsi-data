"""지문 v3 시험(네트워크 없이) — python scripts/test_fingerprint.py
옆 칸 '최신 뉴스' 날짜가 바뀌어도 지문이 같아야 하고, 본문 날짜·첨부 파일이 바뀌면 지문이 달라야 한다."""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_sources as cs

T = datetime.date(2026, 12, 16)

def page(body_date='2027-01-07', side=('2026-12-14', '2026-12-13', '2026-12-12'), files=('계획.pdf',)):
    side_html = ''.join('<li><a href="/news/%d">다른 소식 제목 %d</a> <span>%s</span></li>' % (i, i, d) for i, d in enumerate(side))
    file_html = ''.join('<li><a href="/file/download?f=%s">%s</a></li>' % (f, f) for f in files)
    return ('<html><head><title>보도자료</title></head><body><div class="wrap"><div class="view">'
            '<h1>국가장학금 1차 신청 안내</h1><p>학생 신청은 %s 18시까지입니다.</p>'
            '<p>서류 제출과 가구원 동의는 2027-01-14 18시까지입니다.</p>'
            '<ul class="files">%s</ul></div>'
            '<div class="side"><h3>최신 뉴스</h3><ul>%s</ul></div></div></body></html>') % (body_date, file_html, side_html)

base = cs.fingerprint(page(), 'text/html', 'https://www.korea.kr/x', T)
side = cs.fingerprint(page(side=('2026-12-21', '2026-12-20', '2026-12-19')), 'text/html', 'https://www.korea.kr/x', T)
body = cs.fingerprint(page(body_date='2027-01-08'), 'text/html', 'https://www.korea.kr/x', T)
att = cs.fingerprint(page(files=('계획.pdf', '변경.hwp')), 'text/html', 'https://www.korea.kr/x', T)
ok = True
for name, cond in [('옆 칸 날짜만 바뀜 → 지문 같음', base[0] == side[0] and base[2] == side[2]),
                   ('본문 날짜 바뀜 → 지문·날짜 지문 다름', base[0] != body[0] and base[2] != body[2]),
                   ('첨부 파일 더함 → 지문 다름', base[0] != att[0])]:
    print(('PASS ' if cond else 'FAIL ') + name); ok = ok and cond
sys.exit(0 if ok else 1)
