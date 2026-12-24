# -*- coding: utf-8 -*-
"""2026-12-24 10시 회차 보안 이슈 모니터링 — data/2026-12-24.json 신규 항목 append (기존 27건 유지)."""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(BASE, "data", "2026-12-24.json")

NEW_ITEMS = [
    # 1. 콴다 후속
    {
        "id": "2026-12-24-qanda-mathpresso-additional-115-258-members-breach-total-124-748-followup",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[후속·국내] AI 학습 플랫폼 콴다(매스프레소), 후속 조사서 회원 11만5,258명 추가 유출 확인…누적 12만4,748명(당초 9,490명의 13배) · 개발·테스트 서버 11만5,226명·내부 프로그램 32명 · 이름·닉네임·이메일 등 · 비밀번호·휴대전화번호·카드·계좌·주민번호 미포함 · 12/23 공지·12/24 08:53 아이뉴스24",
        "pocStatus": "na",
        "pocLabel": "매스프레소 공지 2026-12-23 · 아이뉴스24 2026-12-24 08:53 KST · KISA·개보위 신고 · 추가 피해 회원 개별 통지 진행 · 추가 유출의 정확한 발생 시점은 미공개",
        "title": "[후속] 콴다, 회원 11만5,258명 추가 정보 유출…누적 12만4,748명, 피해 규모 13배로",
        "summary": "AI 학습 플랫폼 **콴다** 운영사 **매스프레소**가 후속 조사에서 회원 **11만5,258명**의 개인정보가 추가로 유출된 것을 확인해 **12월 23일** 홈페이지에 공지했다(아이뉴스24 12월 24일 08시 53분). 12월 17일 공개한 **9,490명**에 이어 피해 규모가 당초의 약 **13배인 누적 12만4,748명**으로 늘었다.\n\n**추가 유출 경로** — 추가 피해자 중 **11만5,226명**은 **개발·테스트용 서버**에서, **32명**은 **회원 관리용 내부 프로그램**에서 유출됐다. 내부 프로그램은 외부인이 계정을 생성할 수 있었던 것이 원인으로 파악됐다.\n\n**유출 항목** — 회원번호, 소셜 로그인 계정 식별번호, 이름, 닉네임, 성별, 이메일 주소 등이다. 다만 개발·테스트 서버 유출자 중 **10만9,576명**은 회원번호·소셜 로그인 서비스명·계정 고유번호만 유출됐다. 회원 관리용 내부 프로그램에서는 **AI 튜터 대화 제목과 앱 알림 내용** 등이 유출됐다. 회사는 이번 추가 항목에 비밀번호, 휴대전화번호, 카드번호, 계좌번호, 주민등록번호는 포함되지 않았다고 설명했다.\n\n**조치** — 매스프레소는 공격자 접속을 차단하고 외부인의 내부 프로그램 계정 생성을 제한했으며, 한국인터넷진흥원(KISA)·개인정보보호위원회에 신고하고 추가 피해 회원에게 개별 통지를 진행 중이다. 이종흔 대표는 사과하며 콴다·학교·학원을 사칭한 연락에 주의해 달라고 당부했다.",
        "pocDetail": "확인된 것: 매스프레소 12/23 공지, 아이뉴스24 12/24 08:53, 추가 115,258명, 누적 124,748명(기존 9,490명 포함), 115,226명 개발·테스트 서버·32명 내부 프로그램, 유출 항목(회원번호·소셜 계정 식별번호·이름·닉네임·성별·이메일, 109,576명은 회원번호·소셜 서비스명·계정 고유번호만, 내부 프로그램은 AI 튜터 대화 제목·앱 알림), 비밀번호·휴대전화번호·카드·계좌·주민등록번호 미포함, KISA·개보위 신고.\n확인되지 않은 것: 추가 유출의 정확한 발생 시점, 정보주체별 통지 일정, 제재 여부.",
        "action": "① 콴다를 이용한 학생·학부모 계정은 콴다·학교·학원을 사칭한 전화·문자·이메일의 링크를 누르지 말고 공식 앱·홈페이지에서 확인한다. ② 같은 이메일·소셜 계정으로 가입한 다른 서비스의 로그인 알림과 비밀번호를 점검한다. ③ 교육·AI 서비스 기업은 개발·테스트 서버와 내부 관리 프로그램의 접근 통제·계정 생성 권한을 점검하고, 운영 환경의 개인정보가 테스트 환경에 남지 않도록 한다.",
        "links": [
            {"label": "아이뉴스24 — AI 학습 플랫폼 콴다, 11.5만명 추가 정보 유출…피해 규모 13배로 (2026-12-24 08:53)", "url": "https://www.inews24.com/view/9991647"},
            {"label": "네이트 뉴스 — 아이뉴스24 기사 전송 (2026-12-24 08:53)", "url": "https://news.nate.com/view/20261224n05278"},
        ],
        "date": "2026-12-24",
    },
    # 2. 더화이트커뮤니케이션(TWC) 이지아이
    {
        "id": "2026-12-24-thewhitecommunication-twc-easyai-developer-pc-breach-agent-accounts-cloud-storage",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내·보완] AI 고객상담 SaaS '이지아이(easyai)' 운영사 더화이트커뮤니케이션(TWC), 개발용 PC 침해로 고객사 담당자·상담원 계정 유출 · 12/20 13:30~20:10 · 아이디·이메일·이름·비밀번호 해시·토큰 키·OTP 비밀번호(잠김)·상담 고객 휴대전화 인증·상담 내역 유출 가능성 조사 중 · 규모 미공개 · 12/24 05:50 글로벌E",
        "pocStatus": "na",
        "pocLabel": "글로벌E 2026-12-24 05:50 KST · TWC 공지 2026-12-22 · LeakDex·해킹트래커 12/24 갱신 · 침해 시각 12/20 13:30~20:10 · 관계기관 신고·수사기관 협력 · 규모 미공개",
        "title": "[국내·보완] AI 상담 SaaS '이지아이' 운영사 더화이트커뮤니케이션 해킹…고객사 담당자·상담원 계정 유출",
        "summary": "AI 기반 고객상담 SaaS **'이지아이(easyai)'** 를 개발·운영하는 **더화이트커뮤니케이션(TWC)** 이 외부 공격으로 개인정보가 유출됐다고 공지했다(글로벌E 12월 24일 05시 50분). TWC는 기존 '클라우드게이트'를 잇는 AI 고객서비스 플랫폼으로 3,000개 이상 브랜드가 이용하는 것으로 소개돼 있다.\n\n**경위** — 공지에 따르면 **12월 20일 오후 1시 30분경부터 8시 10분경**까지 외부 공격자가 **내부 개발용 PC**에 불법 침입한 뒤 운영 시스템과 클라우드 저장소에 무단 접속했다. 회사는 같은 날 이를 확인해 차단했다.\n\n**유출 항목** — 고객사 담당자와 상담원 계정의 **로그인 아이디, 이메일, 이름, 비밀번호(해시), 토큰 키, OTP 비밀번호(잠김 상태)** 가 유출된 것으로 확인됐다. 상담 서비스 이용 고객의 **휴대전화 인증 정보(전화번호 등)**, 일부 고객사의 **상담 내역과 상담 고객 정보**, 클라우드 저장소에서 외부로 전송된 데이터에 포함됐을 수 있는 정보는 유출 가능성을 조사 중이다. 전체 피해 인원·건수는 공개되지 않았다.\n\n**조치** — TWC는 유출된 비밀번호와 접속 키를 교체하고 기존 로그인 토큰을 무효화했으며 운영 시스템·클라우드 접근을 제한하고 관계기관에 신고했다. 이용자에게 비밀번호 변경, 2차 인증 재등록, 사칭 연락·링크 차단을 당부했다.",
        "pocDetail": "확인된 것: 글로벌E 12/24 05:50, TWC 공지 12/22, 12/20 13:30~20:10 내부 개발용 PC 침입→운영 시스템·클라우드 저장소 무단 접속, 고객사 담당자·상담원 계정 6개 항목(아이디·이메일·이름·비밀번호 해시·토큰 키·잠김 상태 OTP 비밀번호), 상담 고객 휴대전화 인증 정보·상담 내역 유출 가능성 조사 중, 규모 미공개, 당일 차단·비밀번호·키 교체·토큰 무효화·관계기관 신고.\n확인되지 않은 것: 피해 인원·고객사 명단, 공격 주체, 상담 내역 유출 확정 여부, 국내 피해 기업 규모.",
        "action": "① 이지아이·클라우드게이트 상담 솔루션을 쓰는 기업은 상담원·담당자 계정 비밀번호를 변경하고 2차 인증을 재등록한다. ② 상담 내용을 언급하며 결제·인증번호를 요구하는 전화·문자·이메일을 사칭으로 간주하고 차단한다. ③ 상담 SaaS 기업은 개발용 PC와 운영 시스템·클라우드 저장소의 접근을 분리하고, 개발 PC의 계정·토큰 관리와 클라우드 저장소 반출 감시를 점검한다.",
        "links": [
            {"label": "글로벌E — 더화이트커뮤니케이션 개발용 PC 침해···상담원 계정·클라우드 유출 정황 (2026-12-24 05:50)", "url": "https://www.globale.co.kr/news/articleView.html?idxno=42463"},
            {"label": "LeakDex — 더화이트커뮤니케이션(주) 내부 PC 침해 및 계정정보 유출 (2026-12-24 갱신)", "url": "https://leakdex.co.kr/incident/e75cd553-2b37-4f15-b2c3-4aa4c684ffb4/"},
            {"label": "대한민국 해킹 트래커 — 더화이트커뮤니케이션 상담 서비스 고객사 담당자·상담원 계정 정보 유출 (2026-12-24)", "url": "https://hacking-tracker.live/cases/twc-consulting-2026/"},
        ],
        "date": "2026-12-24",
    },
    # 3. 현대카드 계좌번호 해독 (KBS)
    {
        "id": "2026-12-24-hyundaicard-merchant-account-numbers-decrypted-same-attacker-as-kepco-followup",
        "category": "incident",
        "severity": "high",
        "severityLabel": "[후속·국내] KBS 단독 — 현대카드 유출 DB의 '암호화' 가맹점주 계좌번호도 해커가 해독 · 로그인 없는 적립률 조회 페이지에서 F12로 점주 정보 노출 · 유출 정보 약 154만 건(점주 80여만 명) · 한전 해킹 주범과 동일 인물 · 현대카드 '취재 후 파악, 조사 중'·금융당국 조사",
        "pocStatus": "na",
        "pocLabel": "KBS 2026-12-23 21:26(수정 21:33) 단독 · 시큐브리프 12/24 08:43 정리 · 현대카드 가맹점 공지 12/17 · 금융당국 보안 관리 실태 조사 · 유출 게재·판매 정황 미확인",
        "title": "[후속] '암호화'라던 현대카드 가맹점주 계좌번호도 해커가 해독…한전 해킹 주범과 동일(KBS 단독)",
        "summary": "**현대카드** 가맹점주 개인정보 유출 사고에서 당시 '암호화돼 있어 안전하다'고 설명했던 **은행명·계좌번호가 이미 해독된 상태**였다고 KBS가 12월 23일 21시 26분 단독 보도했다(수정 21시 33분). KBS는 해킹으로 빠져나간 데이터베이스를 직접 확인해 이같이 확인했으며, 이 해커가 **한국전력 해킹의 주범**과 동일하다고 보도했다.\n\n**경위** — 현대카드는 이달 6일 홈페이지 **'가맹점별 적립률 조회'** 페이지에서 대량 조회를 발견해 8일 금융당국에 신고했다. 로그인 없이 쓰는 조회 페이지에서 브라우저 개발자 도구(F12)를 열고 가맹점 상호만 검색하면 점주 성명, 휴대전화·자택 전화, 주소, 이메일, 암호화된 계좌번호 등이 그대로 드러났다(KBS는 프로그램 오류로 설명). 빠져나간 정보는 이름·휴대전화 번호·계좌번호 등 **약 154만 건**(점주 약 80만 명 기준)으로 집계됐다.\n\n**회사·당국** — 현대카드는 KBS 취재 이후 계좌번호 암호가 풀린 사실을 파악해 경위를 조사 중이라고 밝혔고, 가맹점주에게 사과하고 재발 방지 대책을 마련하겠다고 했다. 금융당국은 현대카드의 보안 관리 실태를 조사하고 있다. 정태영 부회장은 22일 SNS에서 사과하며 보안 체계를 '제로 세팅'하겠다고 밝혔다.\n\n**왜 중요한가** — 계좌번호가 이름·전화번호·가게 상호와 함께 유출되면 자영업자 통장을 겨냥한 '통장 묶기'(허위 신고로 지급정지 유도) 등 2차 피해에 쓰일 수 있다. 해독 경로와 해독된 계좌 수는 아직 공개되지 않았다.",
        "pocDetail": "확인된 것: KBS 12/23 21:26 단독(같은 날 유튜브 게시), 시큐브리프 12/24 08:43, 12/6 대량 조회 발견·12/8 신고, 로그인 없는 적립률 조회 페이지의 F12 개발자 도구 노출, 유출 약 154만 건(점주 약 80만 명), 암호화된 은행명·계좌번호 해독, 한전 해킹 주범과 동일 인물 보도, 현대카드 '취재 후 파악·조사 중', 금융당국 조사.\n확인되지 않은 것: 해독 방법·해독 계좌 수, 한전 사건과의 공통점·수사기관 공식 확인, 2차 피해 발생 여부.",
        "action": "① 현대카드 가맹점주는 bizhub.hyundaicard.com에서 유출 여부를 조회하고, 모르는 입금·계좌 확인 연락·'통장 묶기' 신고를 겪으면 즉시 은행에 이의를 제기한다. ② 회사는 '암호화돼 안전하다'고 공지하기 전에 키 관리·복호화 권한·API 응답 노출을 먼저 점검한다. ③ 로그인 없이 열린 조회·검색 페이지의 API 응답 항목을 화면과 대조해 불필요한 개인정보를 제거하고 대량 조회 이상 탐지를 적용한다.",
        "links": [
            {"label": "KBS — [단독] 고작 'F12'에 뚫린 현대카드…'암호화' 계좌번호도 풀렸다 (2026-12-23 21:26)", "url": "https://news.kbs.co.kr/news/pc/view/view.do?ncd=8746771"},
            {"label": "시큐브리프 — 현대카드 가맹점주 개인정보 유출 후속 점검…'F12'로 드러난 API 응답과 암호키 관리 (2026-12-24 08:43)", "url": "https://secubrief.com/news/2026-12-24-hyundaicard-f12-api-exposure-key-management-check/"},
            {"label": "KBS News 유튜브 — 같은 리포트 (2026-12-23)", "url": "https://www.youtube.com/watch?v=cAHDEB4en1k"},
        ],
        "date": "2026-12-24",
    },
    # 4. 방글라데시 14개 은행
    {
        "id": "2026-12-24-bangladesh-14-banks-financial-institutions-cyberattack-servers-offline-bangladesh-bank-ncsa-backfill",
        "category": "global",
        "severity": "high",
        "severityLabel": "[보완·해외] 방글라데시 14개 은행·금융기관 사이버 공격…고객 계좌서 무단 이체, 13곳 서버 다운·은행 절반 12/20부터 온라인뱅킹 중단 · 국영 크르시은행 약 27억 타카 등 · BB 'AI 활용한 국내 발원 조직적 공격' 초기 평가 · NCSA 8개 항목 지침·24시간 내 신고",
        "pocStatus": "exploited",
        "pocLabel": "The Daily Star 12/23·12/24 · Bangladesh Bank 12/23 브리핑(12/22까지 현장점검) · NCSA·BGD e-GOV CIRT 12/21 8개 항목 지침 · UNB·Dhaka Tribune 12/22~23 · 피해 기관명·손실액 일부만 공개",
        "title": "[보완·해외] 방글라데시 14개 은행·금융기관 해킹…고객 계좌 무단 이체, 13곳 서버 다운",
        "summary": "방글라데시에서 **은행·금융기관 14곳**이 사이버 공격을 받아 고객 계좌에서 무단 이체가 이뤄지고 **13곳의 서버가 내려갔다**고 방글라데시 중앙은행(Bangladesh Bank)이 12월 23일 밝혔다(The Daily Star·UNB). 이번 달 초부터 이어져 온 공격으로 **은행 약 절반이 12월 20일부터 온라인 뱅킹을 중단**했다.\n\n**피해** — 중앙은행은 약 40개 은행·금융기관을 현장 점검해 14곳의 피해를 확인했다. 국영 소날리·아그라니·크르시·방글라데시개발은행과 자나타은행 UAE 지점, 민간 이슬라미·더치방글라·프라임·ONE·NRB·파드마·시티즌스은행, 비은행금융기관 메리디안 파이낸스, 모바일금융 나가드가 포함됐다. 초기 집계로 크르시은행이 약 **27억 타카**(Tk 27 crore)로 가장 컸고 더치방글라 약 3.88 crore, 나가드 약 1.64 crore, 이슬라미 약 38 lakh가 빠져나갔다. 대부분 피해 기관에서 고객 돈이 유출됐다.\n\n**조치·지침** — 중앙은행은 대부분의 유출 자금을 추적해 은행·모바일금융(MFS) 네트워크 안에서 차단 조치했다고 밝혔다. 시스템은 국가사이버보안청(NCSA)의 **8개 항목 지침**과 취약점 점검·침투 테스트를 마쳐야 전면 복구된다. NCSA·BGD e-GOV CIRT는 12월 21일 지침에서 ▲코어뱅킹·인터넷뱅킹·결제·API·SWIFT 보안 점검 ▲AI 음성·영상 사칭 이체 요청의 별도 채널 검증 ▲권한 계정 관리(PAM) ▲24시간 내 신고 등을 요구했다. 중앙은행은 은행의 결함·과실로 인한 고객 손실은 은행이 보상하도록 지시했다.\n\n**초기 평가** — 중앙은행 초기 분석은 이번 공격이 **AI를 활용해 국내에서 발원한 조직적 작전**이라는 것이다. 공격 주체·정확한 손실액은 조사 후 공개될 예정이다.",
        "pocDetail": "확인된 것: The Daily Star 12/23·12/24, Bangladesh Bank 12/23 브리핑(12/22까지 현장점검), 14개 기관 피해(소날리·아그라니·크르시·BDB·자나타 UAE·이슬라미·더치방글라·프라임·ONE·NRB·파드마·시티즌스·메리디안파이낸스·나가드), 13곳 서버 다운, 약 절반 12/20부터 온라인뱅킹 중단, 크르시 약 Tk 27 crore·더치방글라 약 3.88 crore·나가드 약 1.64 crore·이슬라미 약 38 lakh, NCSA 8개 항목 지침(12/21·24시간 내 신고), BB 'AI 활용·국내 발원' 초기 평가, 은행 보상 의무.\n확인되지 않은 것: 총 손실액·정확한 침해 경로, 공격 주체, 복구 완료 시점, 국내 기관 영향.",
        "action": "① 방글라데시 은행 계좌·모바일금융을 쓰는 이용자는 발신번호·링크를 확인하고, 이상 거래 시 은행에 즉시 신고·계좌·카드 정지한다. ② 금융기관은 코어뱅킹·인터넷뱅킹·결제게이트웨이·API·SWIFT 연계 구간의 취약점 점검과 권한 계정(PAM) 통제, 이상거래 모니터링을 강화한다. ③ 음성·영상 사칭 이체 요청은 등록된 별도 채널로 재확인한다.",
        "links": [
            {"label": "The Daily Star — 13 of 14 cyberattack-hit institutions had servers down: Bangladesh Bank (2026-12-23)", "url": "https://www.thedailystar.net/business/news/13-14-cyberattack-hit-institutions-had-servers-down-bangladesh-bank-4367741"},
            {"label": "The Daily Star — Banks, NBFIs ordered to trace losses, repay clients (2026-12-24)", "url": "https://www.thedailystar.net/news/bangladesh/news/banks-nbfis-ordered-trace-losses-repay-clients-4368131"},
            {"label": "Dhaka Tribune — NCSA issues eight-point cyber security directive for banks (2026-12-22)", "url": "https://www.dhakatribune.com/bangladesh/428215/ncsa-issues-eight-point-cyber-security-directive"},
            {"label": "UNB — Servers of 13 out of 14 cyberattack-hit banks, FIs found down: Bangladesh Bank (2026-12-23)", "url": "https://unb.com.bd/category/Business/servers-of-13-out-of-14-cyberattack-hit-banks-fis-found-down-bangladesh-bank/203438"},
        ],
        "date": "2026-12-24",
    },
    # 5. Canadian Blood Services
    {
        "id": "2026-12-24-canadian-blood-services-cybersecurity-incident-unauthorized-network-access-systems-offline-backfill",
        "category": "global",
        "severity": "medium",
        "severityLabel": "[보완·해외] 캐나다 혈액서비스(CBS), 네트워크 무단 접근 확인…온라인 서비스·예약 일시 중단, 헌혈센터 정상 운영 · 정보 오용 증거 없음 · 12/21 탐지·12/22 발표 · CBC 12/24 09:20",
        "pocStatus": "na",
        "pocLabel": "CBC 12/24 09:20 KST · Global News·Canadian Press 12/22 · CBS 발표 12/22(12/21 기술 문제·무단 접근 확인) · 침해 범위·개인정보 포함 여부 미공개",
        "title": "[보완·해외] 캐나다 혈액서비스, 사이버 침해로 일부 시스템 차단…온라인 예약 중단, 헌혈센터는 정상 운영",
        "summary": "캐나다 혈액서비스(**Canadian Blood Services**)가 **네트워크 무단 접근**을 확인하고 일부 시스템의 접근을 차단했다고 12월 22일 밝혔다(CBC·Global News). 기관은 **12월 21일** 기술 문제를 발견해 무단 접근과 연관된 것을 확인했다.\n\n**영향** — 온라인 서비스와 향후 헌혈 예약이 일시적으로 불가능해졌지만 **헌혈센터는 정상 운영** 중이며 기존 예약은 예정대로 진행되고 현장 접수(walk-in)도 받고 있다. 혈액·혈장·혈소판·줄기세포·장기·조직의 공급 능력은 영향을 받지 않았다고 밝혔다.\n\n**조사** — 기관은 침해 범위와 헌혈자 정보 포함 여부를 공개하지 않았고, \"현재까지 정보가 오용됐다는 증거는 없다\"며 외부 보안 전문가를 투입해 조사 중이라고 했다. 복구 일정은 미정이다.",
        "pocDetail": "확인된 것: CBC 12/24 09:20 KST, Global News/Canadian Press 12/22, CBS 12/22 발표, 12/21 기술 문제·네트워크 무단 접근 확인, 일부 시스템 접근 차단, 온라인 서비스·예약 일시 중단, 헌혈센터 정상 운영·기존 예약 진행·현장 접수, 정보 오용 증거 없음, 외부 전문가 조사.\n확인되지 않은 것: 침해 범위·헌혈자 데이터 포함 여부, 공격 주체·수법, 복구 시점.",
        "action": "① 캐나다 헌혈 예약자는 온라인 예약 대신 전화(1-888-236-6283)로 확인하고, 기관을 사칭한 예약·결제 요청을 주의한다. ② 의료·혈액 공급 기관은 인터넷 노출 시스템과 외부 접속 경로를 분리하고, 침해 시 핵심 공급 운영을 유지할 수 있는 대체 절차를 점검한다.",
        "links": [
            {"label": "CBC News — Canadian Blood Services says it's responding to cybersecurity incident as donor centres remain open (2026-12-24 09:20 KST)", "url": "https://www.cbc.ca/news/canada/ottawa/canadian-blood-services-cybersecurity-incident-9.7473953"},
            {"label": "Global News — Canadian Blood Services hit by cybersecurity breach (2026-12-22)", "url": "https://globalnews.ca/news/12203172/canadian-blood-services-cybersecurity-breach/"},
        ],
        "date": "2026-12-24",
    },
    # 6. Praemium Powerwrap
    {
        "id": "2026-12-24-praemium-powerwrap-secondary-aws-data-environment-breach-client-details",
        "category": "global",
        "severity": "medium",
        "severityLabel": "[해외] 호주 Praemium, Powerwrap AWS 2차 데이터 환경 비인가 접근…이름·연락처·생년월일·계좌정보 포함 가능 · 탈취 자격증명 폐기·OAIC 신고 · 주 플랫폼·고객 자금과 분리, 자금 접근 증거 없음 · 12/24 ASX 공시",
        "pocStatus": "na",
        "pocLabel": "ASX 공시 2026-12-24 09:25 AEST(07:25 KST) · Reuters/CNA 12/24 06:55 KST · OAIC 신고 · 규모·시점·자격증명 획득 경로 미공개",
        "title": "[해외] 호주 Praemium, Powerwrap AWS 2차 데이터 환경 해킹…고객 이름·연락처·생년월일·계좌정보 노출 가능",
        "summary": "호주 상장 투자플랫폼 **프레이미엄(Praemium, ASX:PPS)** 이 12월 24일 호주증권거래소에 **Powerwrap** 솔루션의 **AWS 호스팅 2차 데이터 환경**에 비인가 접근이 있었다고 공시했다(로이터·CNA 12월 24일 06시 55분).\n\n**내용** — 회사는 탈취된 접근 자격증명을 폐기하고 해당 환경을 추가 접근에서 차단했다고 밝혔다. 영향받았을 수 있는 정보는 **이름, 연락처, 생년월일, 계좌 정보**다. 호주 정보위원회(OAIC)에 신고했고 조사는 계속 중이다.\n\n**범위** — 해당 환경은 주 투자 플랫폼과 분리돼 있고 **고객 자금에 직접 접근할 수 없다**며 자금이 접근됐다는 증거는 없다고 했다. 회사는 다중 인증, 접근 제한, 암호화, 모니터링을 유지 중이라고 밝혔다. 영향 규모, 침해 시점, 자격증명이 어떻게 유출됐는지는 아직 공개되지 않았다. Praemium은 9월 말 기준 플랫폼 자산 A$344억, 관리·보고 포트폴리오 A$455억 규모다.",
        "pocDetail": "확인된 것: Praemium ASX 공시 12/24 09:25 AEST(07:25 KST), Reuters/CNA 12/24 06:55 KST, Powerwrap AWS 2차 데이터 환경 비인가 접근, 탈취 자격증명 폐기·환경 차단, 이름·연락처·생년월일·계좌정보 포함 가능, OAIC 신고, 주 투자 플랫폼·고객 자금과 분리, 자금 접근 증거 없음, MFA·암호화·모니터링 유지.\n확인되지 않은 것: 영향 고객 수, 침해 시점·기간, 자격증명 획득 경로, 공격 주체.",
        "action": "① Powerwrap·Praemium 고객은 연락처·생년월일·계좌번호를 언급하는 이메일·전화에 주의하고, 계좌 변경 알림을 확인한다. ② 금융기관·플랫폼은 운영계·백업·리포팅용 2차 데이터 환경의 자격증명·접근 권한을 주 플랫폼과 같은 수준으로 관리하고, 미사용·장기 유효 키를 정리한다.",
        "links": [
            {"label": "CNA(Reuters) — Australia's Praemium's wealth management platform hit by cyberattack (2026-12-24 06:55)", "url": "https://www.channelnewsasia.com/business/australias-praemiums-wealth-management-platform-hit-cyberattack-6735031"},
            {"label": "ASX 공시 원문(PDF) — Praemium: Important update regarding security incident for Powerwrap (2026-12-24 09:25 AEST)", "url": "https://cdn-api.markitdigital.com/apiman-gateway/ASX/asx-research/1.0/file/2924-03178646-3A709796"},
        ],
        "date": "2026-12-24",
    },
    # 7. MongoDB Ops Manager NVD 후속 + PoC
    {
        "id": "2026-12-24-nvd-critical-mongodb-ops-manager-cve-2026-159120-159121-reset-token-public-poc-155101-followup",
        "category": "vuln",
        "severity": "critical",
        "severityLabel": "[NVD·후속] MongoDB Ops Manager 비밀번호 재설정 결함 추가 2건 — CVE-2026-159120(9.4·9.2, 빈 비밀번호 오류 응답에 재설정 토큰 노출→계정 탈취)·CVE-2026-159121(7.2·8.6, 감사 피드 평문 토큰) · CVE-2026-155101 공개 PoC 12/24 07:57 KST 등장 · 악용·KEV 미확인",
        "pocStatus": "poc",
        "pocLabel": "NVD 2026-12-24 07:19 KST(GHSA 09:30 KST) · MongoDB CNA 12/24 06:31·06:34 KST · GitHub Dannners/CVE-2026-155101_POC 07:57 KST 공개·8.0.28·9.0.2 재현 주장 · CISA SSVC Exploitation:none(12/22) · KEV 미등재",
        "title": "[NVD·후속] MongoDB Ops Manager, 비밀번호 재설정 결함 2건 추가(CVE-2026-159120·159121)…'155101' 공개 PoC도 등장",
        "summary": "**MongoDB Ops Manager** 의 비밀번호 재설정 흐름에서 나온 결함이 추가로 공개됐다. NVD가 12월 24일 07시 19분(한국시간) **CVE-2026-159120**(CVSS 3.1 9.4·4.0 9.2, CWE-640)을 크리티컬로 등재했고, 같은 시각대에 **CVE-2026-159121**(3.1 7.2·4.0 8.6, CWE-532)도 레코드가 올라왔다(MongoDB CNA 06:31·06:34 KST, GHSA 09:30 KST). 12-23 대시보드에서 다룬 **CVE-2026-155101**(9.8)과 같은 제품군의 후속이다.\n\n**CVE-2026-159120 (9.4/9.2)** — 로그인 서비스의 비밀번호 재설정 처리 결함으로, **로컬 비밀번호가 저장되지 않은 계정**(LDAP·SAML·OIDC 외부 인증에서 로컬 인증으로 전환된 뒤 생길 수 있음)의 유효한 재설정 자격증명이 **무인증 제3자에게 노출**된다. 공격자는 해당 계정의 새 비밀번호를 설정해 그 사용자의 모든 권한으로 접근할 수 있다.\n\n**CVE-2026-159121 (7.2/8.6)** — 전역 감사 피드가 비밀번호 재설정 토큰을 평문으로 기록해, 제한적 전역 역할을 가진 사용자가 토큰을 수집해 권한을 높일 수 있다.\n\n**공개 PoC** — 12월 24일 07시 57분(한국시간) GitHub에 **CVE-2026-155101 공개 PoC 저장소**(`Dannners/CVE-2026-155101_POC`)가 올라왔다. Python 스크립트와 Java 도구로 이뤄졌으며 **8.0.28·9.0.2** 설치본에서 Global Owner 비밀번호 변경을 재현했다고 주장한다. CISA SSVC는 155101에 대해 12월 22일 기준 악용 미확인(Exploitation: none), 자동화 가능·기술적 영향 total로 평가했고 KEV에는 없다. 수정 버전은 9.0.3·8.0.29이며, MongoDB 자료 간 수정 버전 표기가 엇갈리는 점은 12-23 항목에서 짚었다. 셀프 가입 비활성화(`mms.user.invitationOnly=true`)가 완화책이다.",
        "pocDetail": "확인된 것: NVD 12/24 07:19 KST(CVE-2026-159120 9.4·9.2, CWE-640), MongoDB CNA 06:31·06:34 KST(CVE-2026-159121 7.2·8.6, CWE-532), GHSA 00:30 UTC, GitHub PoC 저장소 12/23 22:57 UTC(07:57 KST) 생성, 155101 PoC의 8.0.28·9.0.2 재현 주장, CISA SSVC Exploitation:none(12/22), KEV 미등재, 수정 9.0.3·8.0.29.\n확인되지 않은 것: 실제 악용 사례, 공개 PoC의 신뢰성, 159120·159121의 PoC, 국내 노출 Ops Manager 수.",
        "action": "① 자체 구축 MongoDB Ops Manager를 인터넷에 노출하지 말고, 9.0.3·8.0.29 이상으로 업데이트한다. ② 즉시 조치가 어렵다면 셀프 가입을 끄고(`mms.user.invitationOnly=true`), 로컬 콘솔 계정과 외부 인증에서 전환된 계정의 비밀번호를 점검·재설정한다. ③ 감사 피드 접근 권한을 최소화하고 12/22 이후 비밀번호 재설정·전역 역할 변경 기록을 확인한다.",
        "links": [
            {"label": "NVD — CVE-2026-159120 (MongoDB Ops Manager, 9.4/9.2)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159120"},
            {"label": "NVD — CVE-2026-159121 (MongoDB Ops Manager, 7.2/8.6)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159121"},
            {"label": "MongoDB — Ops Manager 9.0 릴리스 노트", "url": "https://www.mongodb.com/docs/ops-manager/current/release-notes/application/#ops-manager-server-900"},
            {"label": "do-hyeon tech — MongoDB Ops Manager 비밀번호 재설정 결함 3건 (CVE-2026-155101) (2026-12-24)", "url": "https://dohyeontech.github.io/posts/mongodb-ops-manager-password-reset-casefold-twin-cve-2026-155101/"},
            {"label": "GitHub — Dannners/CVE-2026-155101_POC (2026-12-24 07:57 KST 생성)", "url": "https://github.com/Dannners/CVE-2026-155101_POC"},
        ],
        "date": "2026-12-24",
    },
    # 8. NVD 크리티컬 7건
    {
        "id": "2026-12-24-nvd-critical-7-ibm-cloud-pak-for-data-cve-2026-155723-laravel-eloquent-power-joins-159138-facilemanager-159152-platypush-159153-libopenapi-validator-159159-159160-local-content-share-159174",
        "category": "vuln",
        "severity": "critical",
        "severityLabel": "[NVD] 크리티컬 7건 — facileManager 무인증 SSH 키 탈취→root(159152, 10.0)·Platypush 경로 순회→세션 토큰 RCE(159153, 9.8)·local-content-share 경로 순회(159174, 9.8)·Laravel eloquent-power-joins SQLi(159138, 9.3)·libopenapi-validator 인증 우회 2건(159159·159160, 9.3)·IBM Cloud Pak for Data 코드 주입(155723, 9.1) · 패치 대부분 공개 · 악용·PoC 미확인",
        "pocStatus": "none",
        "pocLabel": "NVD 2026-12-24 07:19·09:19 KST · VulnCheck CNA(GHSA 09:30 KST) · IBM node/7301955 · CWA Security 연구 · 공개 익스플로잇·실제 악용 미확인",
        "title": "[NVD] 크리티컬 7건…facileManager 무인증 SSH 키 탈취(10.0)·Platypush 경로 순회 RCE(9.8)·Laravel SQLi·libopenapi-validator 인증 우회",
        "summary": "NVD가 12월 24일 07시 19분·09시 19분(한국시간) 등록한 **크리티컬 7건**이다. 모두 VulnCheck가 CNA로 공개한 오픈소스·인프라 결함으로, GHSA 권고와 함께 NVD에 실렸다.\n\n**① facileManager < 6.0.11 — CVE-2026-159152 (CVSS 4.0 10.0·3.1 10.0, CWE-306)** — `admin-servers.php`의 클라이언트 설치 분기에 인증 검사가 빠져 있다. 무인증 공격자가 `ssh=key_priv` 요청으로 저장된 SSH 개인키를 가져와 관리 서버에 `fm_user`로 root 권한을 얻을 수 있다(GHSA-5v84-fh5m-7446, CWA Security). **6.0.11**에서 수정.\n\n**② Platypush < 1.4.2 — CVE-2026-159153 (9.8/9.3, CWE-22)** — 무인증 `GET /resources/<path>` 경로 순회로 `..%2f`를 보내 `config.yaml`·`main.db`를 읽고, 평문 세션 토큰을 `/execute`의 `shell.exec`에 재사용해 명령을 실행한다(GHSA-8722-g7jc-8v8r). **1.4.2**에서 수정.\n\n**③ Tanq16 local-content-share ≤ 37 — CVE-2026-159174 (9.8/9.3, CWE-22)** — `/raw/`·`/download/`·`/delete/`·`/edit/`·`/rename/` 처리기의 경로 순회로 서버 파일을 읽기·덮어쓰기·삭제·이름변경할 수 있다(GHSA-q8wh-xwgm-7cp6, PR #57).\n\n**④ Laravel kirschbaum-development/eloquent-power-joins < 4.4.0 — CVE-2026-159138 (9.3/9.1, CWE-89)** — `orderByPowerJoins()`에 전달된 집계 인자로 SQL을 주입해 데이터베이스 연결이 접근할 수 있는 임의 테이블을 읽을 수 있다(GHSA-g532-m54h-jqv9). **4.4.0**에서 수정.\n\n**⑤ pb33f libopenapi-validator < 0.16.3 — CVE-2026-159159·CVE-2026-159160 (각 9.3/9.1, CWE-436)** — 퍼센트 인코딩 경로 세그먼트 매칭 불일치, 서버 base path 접두사 제거 결함으로 무인증 요청이 공개 오퍼레이션으로 검증되지만 실제 라우터는 인증이 필요한 핸들러로 보낸다(인증 우회, GHSA-jqw8-43g9-626f). **0.16.3**에서 수정.\n\n**⑥ IBM Cloud Pak for Data 5.4.0 — CVE-2026-155723 (9.1/9.1, CWE-94)** — 플랫폼 관리자 권한이 있는 사용자가 코드를 주입해 플랫폼 전체를 장악할 수 있다(IBM 공지 node/7301955).\n\n7건 모두 공개 익스플로잇·실제 악용 보고는 확인되지 않았다.",
        "pocDetail": "확인된 것: NVD 12/24 07:19·09:19 KST, CVSS(facileManager 10.0, Platypush 9.8, local-content-share 9.8, eloquent-power-joins 9.3, libopenapi-validator 9.3×2, IBM Cloud Pak for Data 9.1), 패치 facileManager 6.0.11·Platypush 1.4.2·eloquent-power-joins 4.4.0·libopenapi-validator 0.16.3, GHSA 권고, 공개 익스플로잇·악용 미확인.\n확인되지 않은 것: 실제 악용, 국내 사용 기관·서비스, local-content-share 패치 릴리스.",
        "action": "① facileManager 6.0.11, Platypush 1.4.2, eloquent-power-joins 4.4.0, libopenapi-validator 0.16.3 이상으로 업데이트하고, local-content-share는 노출을 중단하거나 패치 커밋을 적용한다. ② 인터넷에 노출된 패널·자동화 서버(Platypush·facileManager)의 접근을 관리망으로 제한하고 기본 계정·키를 교체한다. ③ libopenapi-validator 기반 API 게이트웨이는 경로 정규화·인증 우회 테스트를 확인한다.",
        "links": [
            {"label": "NVD — CVE-2026-159152 (facileManager, 10.0)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159152"},
            {"label": "NVD — CVE-2026-159153 (Platypush, 9.8)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159153"},
            {"label": "NVD — CVE-2026-159174 (local-content-share, 9.8)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159174"},
            {"label": "NVD — CVE-2026-159138 (eloquent-power-joins, 9.3)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159138"},
            {"label": "NVD — CVE-2026-159159 (libopenapi-validator, 9.3)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159159"},
            {"label": "NVD — CVE-2026-159160 (libopenapi-validator, 9.3)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159160"},
            {"label": "NVD — CVE-2026-155723 (IBM Cloud Pak for Data, 9.1)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-155723"},
        ],
        "date": "2026-12-24",
    },
    # 9. Webmin 보완
    {
        "id": "2026-12-24-webmin-cve-2026-156569-pam-conversation-auth-bypass-root-backfill",
        "category": "vuln",
        "severity": "critical",
        "severityLabel": "[보완·NVD] Webmin ≤ 2.680 PAM 대화형 로그인 공백 필드 주입 인증 우회(CVE-2026-156569, CVSS 3.1 9.8·4.0 9.3)…Host 헤더·사용자명에 공백 주입해 실패한 PAM 로그인을 root 세션으로 파싱 · pam_conv=1·pamany 설정 시 해당 · 2.690 패치 예정·당시 2.680 최신 · 공개 PoC·악용 미확인",
        "pocStatus": "none",
        "pocLabel": "VulnCheck CNA 12/22 00:28 KST · NVD 12/22 00:38 KST 등재(Deferred) · GHSA-jm36-574g-7jfh · 12-22 모닝 NVD 카드 누락분 보완 · 업스트림 커밋 3건(722aaa7·c65f829·6c450ef) · CHANGELOG 2.690(12/21)",
        "title": "[보완] Webmin 2.680 이하 인증 우회(CVE-2026-156569, 9.8)…PAM 대화형 로그인 공백 주입으로 root 장악",
        "summary": "12월 22일 00시 38분(한국시간) NVD에 등재됐으나 당일 모닝 NVD 카드에서 빠졌던 **Webmin** 크리티컬 결함을 보완한다. **CVE-2026-156569**(CVSS 3.1 9.8·4.0 9.3, CWE-287)는 Webmin 2.680 이하의 내장 HTTP 데몬 MiniServ에서 **전체 PAM 대화형 로그인(pam_conv=1)과 PAM 전용 사용자(pamany)** 가 함께 켜진 환경에 영향을 준다.\n\n**결함** — MiniServ 작업 프로세스와 메인 프로세스가 공백으로 구분된 파이프 명령으로 PAM 대화를 주고받는데, **HTTP Host 헤더와 첫 PAM 사용자명 필드의 공백을 막지 않았다**. 무인증 공격자가 Host 헤더 또는 사용자명에 공백과 추가 필드를 넣으면, 실패한 PAM 로그인 응답이 다른 권한 사용자(예: `root`)의 **성공한 로그인**으로 해석된다. 이후 Webmin 관리 모듈(터미널·명령 셸 등)로 OS 명령을 root 권한으로 실행할 수 있다.\n\n**상태·패치** — 업스트림은 11월 29일~12월 20일 커밋 3건(`722aaa7`·`c65f829`·`6c450ef`)으로 수정했고 CHANGELOG에 **2.690**(12월 21일)을 예고했으나, 12월 21일 기준 **2.680이 최신 패키지**다. 공개 PoC·실제 악용은 확인되지 않았다. 조건(pam_conv=1·pamany)이 켜지지 않은 기본 설치에서는 해당 경로에 도달하지 않는다.",
        "pocDetail": "확인된 것: VulnCheck CNA 12/21(12/22 00:28 KST), NVD 12/22 00:38 KST(Deferred), GHSA-jm36-574g-7jfh, CVSS 3.1 9.8·4.0 9.3, CWE-287, Webmin ≤2.680, pam_conv=1·pamany 조건, Host 헤더·사용자명 공백 주입→실패 PAM 로그인 성공 파싱→root 세션, 업스트림 커밋 3건·2.690 CHANGELOG, 12/21 기준 2.680 최신 패키지.\n확인되지 않은 것: 공개 PoC·실제 악용, 2.690 패키지 배포 시점, 국내 노출 Webmin 수.",
        "action": "① Webmin을 2.690 이상 패키지로 업데이트하고, 그 전까지 인터넷 노출을 차단한다. ② `/etc/webmin/miniserv.conf`에서 `pam_conv=1` 또는 `pamany`를 쓰지 않는다면 해당 설정을 확인·해제한다. ③ 업스트림 커밋(`c65f829`·`6c450ef`)을 적용한 소스 빌드로 임시 조치할 수 있다.",
        "links": [
            {"label": "NVD — CVE-2026-156569 (Webmin, 9.8/9.3)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-156569"},
            {"label": "GitHub Advisory — GHSA-jm36-574g-7jfh (Webmin PAM conversation authentication bypass)", "url": "https://github.com/advisories/GHSA-JM36-574G-7JFH"},
            {"label": "VulnCheck — Webmin through 2.680 authentication bypass via PAM conversation login field injection", "url": "https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection"},
            {"label": "Rescana — Webmin CVE-2026-156569 기술 분석 (2026-12-21)", "url": "https://www.rescana.com/post/webmin-cve-2026-156569-pam-conversation-authentication-bypass-root-rce-mitigate-now"},
        ],
        "date": "2026-12-24",
    },
    # 10. 홍콩 SFC 후속
    {
        "id": "2026-12-24-hong-kong-sfc-iis-patch-deadline-dec-24-securities-firms-holiday-followup",
        "category": "global",
        "severity": "medium",
        "severityLabel": "[후속·해외] 홍콩 SFC, 증권사에 MS IIS 취약점 패치 12/24까지 적용 지시…어려우면 시스템 격리·접근 제한 · 제때 조치했으면 막을 수 있었던 피해는 금융기관·경영진 책임 경고 · 증권사 보안 인력 연휴 비상근무",
        "pocStatus": "na",
        "pocLabel": "SCMP 2026-12-23(현지) · 국내 언론 12/24 오전 보도 · SFC 12/21 감독 통지문 26EC87(12-23 대시보드 수록) 후속 · 실제·의심 사고 12시간 내 보고",
        "title": "[후속] 홍콩 SFC, 증권사에 IIS 취약점 12/24까지 패치 명령…'제때 막을 수 있었던 피해는 경영진 책임'",
        "summary": "홍콩 증권선물위원회(SFC)가 이달 들어 다수 증권사에서 **고객 계좌 무단 거래**가 확인된 것과 관련해, 일부 공격이 **마이크로소프트 IIS 취약점**을 악용했을 가능성이 있다고 밝히고 금융기관에 **패치 적용을 크리스마스이브인 12월 24일까지 마치라**고 지시했다(SCMP 12월 23일, 국내 언론 12월 24일 오전 보도). 12-23 대시보드에 실린 SFC의 12월 21일 감독 통지문(12시간 내 보고 의무화)의 후속이다.\n\n**내용** — SFC는 해당 취약점 패치가 이미 배포됐지만 일부 증권사가 적용하지 않고 있다고 지적했다. 즉시 적용이 어려우면 해당 시스템의 접근을 제한하거나 격리하라고 했다. SFC는 **제때 보안 조치를 했다면 막을 수 있었던 고객 피해에 대해서는 금융기관과 고위 경영진에 책임을 물을 수 있다**고 경고했고, 실제 침해뿐 아니라 의심 사례도 늦어도 12시간 안에 보고하도록 했다.\n\n**현장** — 홍콩의 일부 증권사·은행 보안 인력은 크리스마스 연휴 휴가를 반납하고 해킹 시도·이상 거래 감시에 투입될 예정이다. 미국 주식시장 거래 시간이 늘어나 서버 재가동·점검 여유가 줄었다는 목소리도 나온다.",
        "pocDetail": "확인된 것: SCMP 12/23, 국내 언론 12/24 오전 보도, SFC 12/21 감독 통지문(12시간 내 보고·24시간 서면·30일 최종), 이달 다수 증권사 계좌 무단 거래, 공격의 MS IIS 취약점 악용 가능성, 12/24까지 패치·미이행 시 접근 제한·격리, 경영진 책임 경고, 보안 인력 연휴 비상근무.\n확인되지 않은 것: 영향 증권사·피해 고객 수, IIS CVE 번호, 국내 증권사 홍콩 법인 피해 여부.",
        "action": "① 홍콩 현지 법인·지점이 있는 국내 금융회사는 IIS 최신 패치 적용 여부와 외부 노출 포트를 12/24 중 확인한다. ② 패치가 어렵다면 노출 시스템을 격리·접근 제한하고 고객 계좌 이상 거래 감시를 강화한다. ③ 연휴 기간에도 12시간 내 보고가 가능한 비상 연락·권한 체계를 점검한다.",
        "links": [
            {"label": "네이트 뉴스 — 해커 때문에 크리스마스 휴가도 반납…홍콩 금융권 비상 (2026-12-24 오전)", "url": "https://news.nate.com/view/20261224n02194"},
            {"label": "토요경제 — 홍콩 증선위, \"증권사 해킹 의심만으로도 12시간 내 보고\" 요구 (2026-12-23 12:15)", "url": "https://sateconomy.co.kr/news/view/1065578570293957"},
        ],
        "date": "2026-12-24",
    },
]


def main():
    with open(PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    existing = {it["id"] for it in data}
    added = 0
    for item in NEW_ITEMS:
        if item["id"] in existing:
            print("skip duplicate:", item["id"])
            continue
        data.append(item)
        added += 1

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print("added:", added, "total:", len(data))


if __name__ == "__main__":
    main()
