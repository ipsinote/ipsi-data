# 규정 점검 2026-12-20

규정 60개 · 원문 78곳 중 자동 감시 59곳, 이번에 52곳을 열었습니다 (읽음 50 · 본문 짧아 못 읽음 2 · robots로 안 엶 0 · 못 엶 0).

높음 2 · 보통 12 · 낮음 0 — 높음·보통은 월요일 04:10 자료 점검(v5.11 4i)이 원문을 열어 우리 영향을 판단하고 운영실에 올립니다.

## 높음: 우리가 기대는 사실이 바뀌었을 수 있음 (2)
- Cloudflare Cloudflare Pages 한도 — 수정일 Last updated Nov 19, 2026 → Last updated Nov 28, 2026 · 바뀐 부분: (첫 부분) / Builds / Functions / Headers / Redirects / Users
  - 주소: https://developers.cloudflare.com/pages/platform/limits/
  - 관련 규정 R-T3: Cloudflare Pages — 정적 요청 무료·무제한, 빌드 월 500회, 파일 2만 개·25MiB(상업 이용 문구는 확인 필요)
- YouTube Data API 개정 이력 — 수정일 Last updated 2026-12-04 → Last updated 2026-12-15 · 새 부분: December 15, 2026 · 없어진 부분: April 20, 2016
  - 주소: https://developers.google.com/youtube/v3/revision_history?hl=en
  - 관련 규정 R-YT5: 유튜브 — videos.insert는 '동영상 업로드' 따로 한도 — 1번에 1단위·하루 100번(2026-06-01 분리), 그 밖 기능 하루 10,000단위, 기본 한도 안에서는 감사 불필요. 검증 안 된 프로젝트로 올린 영상도 비공개로 잠기지 않음 — 2026-11-02 개정 기록이 2020-07-28 잠금을 거둠(2026-11-06 확인). 공개 상태를 비우면 '공개'가 기본(계정 설정에 따라 비공개가 기본인 경우도 있음 — 2026-11-02 개정 기록), 예약 공개는 비공개·미공개 영상만
  - 관련 규정 R-YT19: 유튜브 — 협찬·간접광고 등 브랜드와 대가 관계가 있으면 '유료 프로모션' 표시(영상 시작에 라벨), 안 밝히면 삭제·제한·자동 라벨 가능. API 칸 paidProductPlacementDetails.hasPaidProductPlacement — 2026-11-16부터 칸을 빼면 'PPL 없음'으로 선언되지 않음(기본 false가 아님), 없다고 하려면 false를 직접 보냄. videos.insert의 part에 들어 있고 youtube.upload 범위로 넣을 수 있음(2026-11-12 문서)

## 보통: 내용이 바뀐 부분이 있음 (12)
- Anthropic Claude Code 변경 기록(예약·클라우드 세션·스킬·hooks·아티팩트) — 바뀐 부분: (첫 부분)
  - 주소: https://code.claude.com/docs/en/changelog
- Anthropic 모델 은퇴 일정 — 바뀐 부분: 2026-11-23: Claude Opus 4.5 model / 2026-09-30: Claude Sonnet 4.5 model / API parameter deprecations
  - 주소: https://platform.claude.com/docs/en/about-claude/model-deprecations
- Anthropic 모델 마이그레이션 가이드 목록 — 바뀐 부분: Get help
  - 주소: https://platform.claude.com/docs/en/about-claude/models/migration-guide
- Anthropic 지금 모델 목록·권장 — 바뀐 부분: Latest models / Prompt and output performance / Get started with Claude · 없어진 부분: (첫 부분)
  - 주소: https://platform.claude.com/docs/en/models/overview
- Anthropic 개발자 플랫폼 변경 기록(모델·스킬·도구·컨텍스트) — 바뀐 부분: (첫 부분) / December 10, 2026 / December 3, 2026 · 새 부분: December 18, 2026 / December 17, 2026 / December 16, 2026 / December 15, 2026 / December 14, 2026 / November 24, 2026 · 없어진 부분: June 10, 2026 / June 9, 2026 / June 5, 2026 / June 2, 2026 / May 29, 2026 / May 28, 2026
  - 주소: https://platform.claude.com/docs/en/release-notes/overview
- Google 검색 Search Status Dashboard 순위 업데이트 이력 — 바뀐 부분: 2026
  - 주소: https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history
  - 관련 규정 R-G3: 구글 검색 — 스팸·코어 업데이트가 자주 있음(2026년 스팸 업데이트 3·6·8·9월)
- Meta AI 콘텐츠 라벨 방식(2024-04-05, 갱신 확인) — 바뀐 부분: (첫 부분)
  - 주소: https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/
  - 관련 규정 R-META1: 인스타그램·스레드 — 사실처럼 들리는 AI 오디오도 공개 요구, 안 하면 불이익 가능
- Meta Threads API Posts — 바뀐 부분: (첫 부분)
  - 주소: https://developers.facebook.com/docs/threads/posts
  - 관련 규정 R-TH1: 스레드 — API 게시 24시간 250개, 고급 권한 전엔 테스터 계정만, 링크 5개 넘으면 오류, 글 만들 때 AI 표시 칸(is_made_with_ai) 있음
- GitHub GitHub Actions 과금(비공개 저장소 무료 한도) — 바뀐 부분: GitHub Actions billing
  - 주소: https://docs.github.com/en/billing/concepts/product-billing/github-actions
  - 관련 규정 R-T5: GitHub Actions — 공개 저장소 무료, 비공개는 월 2,000분 무료 안
- GitHub GitHub Pages 한도(상업 이용 금지) — 바뀐 부분: GitHub Pages limits
  - 주소: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
  - 관련 규정 R-T2: GitHub Pages — 사업·상거래 용도 금지
- Vercel Fair use guidelines(Hobby 비상업) — 바뀐 부분: (첫 부분)
  - 주소: https://vercel.com/docs/limits/fair-use-guidelines
  - 관련 규정 R-T1: Vercel — Hobby(무료)는 비상업 전용
- X X API 요금 — 바뀐 부분: Webhook events
  - 주소: https://docs.x.com/x-api/getting-started/pricing
  - 관련 규정 R-X1: X — X API는 유료(글·링크 글 요금)

## 낮음: 처음 기록·읽지 못함 (0)

## 자동으로 보지 않는 규정 (19) — 월요일 자료 점검이 차례(확인일 + 주기)를 보고 확인
- [대표 확인 · 분기 1회] 네이버 이용약관 — 2026-11-25 대표 결정(대화 버튼 '대표 확인으로 바꾸기'): 분기마다 대표가 이 쪽을 PDF로 인쇄해 올리면 Claude가 바뀜을 대조 — 책임의 한계와 법적고지(naver-disclaimer)와 같은 날 한 번에(두 문서 약 3분). 주소 = 네이버 페이지 맨 아래 '이용약관'. Claude·GitHub 감시는 열지 않음(policy.naver.com의 robots.txt 자리에 HTML 화면이 와서 '못 읽음 = 막힘' — 2026-11-25 확인 · 마지막으로 열린 날 2026-10-22). 처음 대표 확인은 다음 차례 자료 점검이 인쇄 카드로
- [대표 확인 · 분기 1회] 네이버 블로그 운영정책(자동화·대량 발행 조항) — 주소 확인 필요: 네이버 고객센터 › 블로그 › 운영정책. 대표가 한 번 열어 주소를 알려 주면 auto로 바꿈
- [AI 확인 · 월 1회] AI 기본법(2026-01-22 시행)·투명성 가이드라인·계도기간
- [AI 확인 · 월 1회] 정보통신망법 개정안(게시자 AI 생성물 표시 의무) 진행
- [AI 확인 · 분기 1회] 추천·보증 등에 관한 표시·광고 심사지침(가상인물·경제적 이해관계)
- [AI 확인 · 분기 1회] 개인정보 보호법·처리방침 작성지침·국외 이전
- [AI 확인 · 분기 1회] 광고성 정보 전송 규정(정보통신망법 제50조, 사전 동의)
- [AI 확인 · 해마다] 학원법(유료 입시 상담·교습 범위)
- [AI 확인 · 해마다] 저작권법(인용·요약, 생성형 AI 저작권 안내서)
- [AI 확인 · 분기 1회] 나이스 교육정보 개방 포털 이용약관·출처 표시
- [대표 확인 · 분기 1회] GED 영재교육종합데이터베이스 이용 정책(서면 동의 없는 DB 구축·영리 이용 금지) — 이용 조건 때문에 자동으로 열지 않음. 대표 결정 대기: 서면 문의
- [대표 확인 · 해마다] 베리타스알파·교육을 비추다 'AI 학습·이용 금지' 표시 — 자동으로 열지 않음. 대표가 기사 하단 문구를 한 번 확인
- [대표 확인 · 해마다] '어디가' 이용약관(대학 입시 결과 정리 보류 항목) — robots로 막힘. 입시 결과 정리를 다시 볼 때만
- [AI 확인 · 분기 1회] ElevenLabs 이용약관·요금제별 상업 이용
- [AI 확인 · 분기 1회] 타입캐스트 이용약관·요금제별 상업 이용
- [대표 확인 · 분기 1회] 서치어드바이저 웹마스터 가이드 › 콘텐츠 가이드라인(스팸 정책·콘텐츠 작성 원칙) — 2026-11-04 대표가 PC 크롬으로 열어 '콘텐츠 가이드라인'의 스팸 정책·콘텐츠 작성 원칙 본문을 대화에 붙여 넣어 확인(이 조사 환경·웹 가져오기 도구는 사이트가 막혀 우회하지 않음). 세부 글 주소는 확인 필요 — 다음 대표 확인 때 주소창 주소를 받으면 채움
- [대표 확인 · 분기 1회] 네이버 책임의 한계와 법적고지(자동화 접속·어뷰징·상표) — 2026-11-23 대표 인쇄본(PDF 2쪽 · 날짜 표기 없음)으로 원문 대조 — 다음 확인은 대표 인쇄 1개(약 2분) + 글자 지문 비교(본문 지문 990e2a1174246d19 · 프로젝트 문서 claude/리서치_38d_네이버_법적고지_대조_1123.md 4절). 주소 = 네이버 페이지 맨 아래 '책임의 한계와 법적고지'. Claude·GitHub 감시는 열지 않음(policy.naver.com의 robots.txt 자리에 HTML 화면이 와서 '못 읽음 = 막힘' — 2026-11-25 확인). 2026-11-04 대표가 본문을 대화에 붙여 넣어 처음 확인
- [대표 확인 · 해마다] 쿠팡 파트너스 이용 약관·활동 가이드(대가 문구·등록 채널) — robots로 자동 읽기 막힘 — 수익화를 정할 때 대표가 로그인해 가이드 확인(지금은 쓰지 않음)
- [AI 확인 · 해마다] 평생교육법 제33조(원격평생교육 신고)·학원법 교습 정의 — 유료 정보 구독 검토용
