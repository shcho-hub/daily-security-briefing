#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build data/2026-12-23.json and update data/index.json for the daily-security-briefing dashboard."""
import json, os, re

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
DATE = "2026-12-23"

def e(id_, category, severity, severityLabel, pocStatus, pocLabel, title, summary, pocDetail, action, links):
    return {
        "id": f"{DATE}-{id_}",
        "category": category,
        "severity": severity,
        "severityLabel": severityLabel,
        "pocStatus": pocStatus,
        "pocLabel": pocLabel,
        "title": title,
        "summary": summary,
        "pocDetail": pocDetail,
        "action": action,
        "links": [{"label": l, "url": u} for l, u in links],
        "date": DATE,
    }

items = []

# 1. 마이풀(MYPOOL)
items.append(e(
    "mypool-icaiss-foreign-language-learning-platform-breach-member-password-login-token",
    "incident", "high",
    "[국내] 외국어 학습 플랫폼 '마이풀(MYPOOL)' 운영사 이카이스 해킹 · 10/6~30 3차례 비인가 조회 · 이름·연락처·비밀번호·로그인 토큰·SNS 로그인 연결 정보·기업 회원 학습 기록 유출 · 12/16 확인(최초 조회 71일 후) · 12/17 개보위·KISA 신고·공지 · 피해 규모 미공개",
    "na",
    "데일리시큐 2026-12-23 01:34 보도 · 이카이스 2026-12-17 공식 홈페이지 '개인정보 유출 안내 및 사과' 공지 · 개인정보보호위원회·KISA 신고(12/17) · 조사 중(정확한 유출 범위 미공개)",
    "외국어 학습 플랫폼 '마이풀' 해킹…회원 비밀번호·로그인 토큰·학습 기록까지 유출",
    "외국어 학습 플랫폼 **마이풀(MYPOOL)** 을 운영하는 이카이스(주)가 외부 해킹 공격으로 회원 개인정보가 유출된 사실을 확인하고 12월 17일 공지했다(데일리시큐 12월 23일 01시 34분 보도).\n\n**경위·유출 범위** — ① 10월 6~7일 위조된 로그인 정보로 **업체용 관리시스템**에 접속해 회원 목록을 무단 조회했다. 이메일, 이름, 닉네임, 휴대전화 번호, 소속 업체, 가입 경로, 회원 유형·상태, 가입일 등이며 일부 회원은 로그인 방식, 알림 설정, 프로필 사진, 이용권 정보도 포함됐다(당시 비밀번호는 미포함). ② 10월 15~30일에는 **강의 검색 기능의 보안 취약점**이 악용돼 이메일·이름·닉네임·전화번호·회원번호·가입 및 계정 정보·소속·프로모션 코드·파트너 정보·학습 기록 및 설정·기기·푸시 알림 정보·프로필 사진·개인정보 동의 기록·**SNS 로그인 연결 정보·로그인 토큰·비밀번호**까지 유출 범위가 확대됐다. ③ 10월 15일과 18일에는 업체용 관리시스템의 학습 현황 화면에서 일부 **기업 소속 회원**의 닉네임·이메일·등록 코드·수강 강의 수·학습 시간이 조회됐다. 실제 유출 항목은 회원별로 다르다.\n\n**확인·대응** — 이카이스는 10월 비인가 조회 기록을 12월 16일에야 확인했다. 최초 조회(10월 6일)로부터 71일이 지난 시점이다. 당일 시스템 접근 제한·강의 검색 기능 수정, 17일 로그인 보안 강화와 함께 개인정보보호위원회·KISA 신고, 홈페이지 공지·이메일·카카오 알림톡·문자 개별 통지를 진행했다. 전체 피해 회원 수는 아직 공개되지 않았다.",
    "확인된 것: 데일리시큐 2026-12-23 01:34 보도, 이카이스 2026-12-17 공지, 10/6~7 관리시스템 회원 목록 조회, 10/15~30 강의 검색 기능 취약점 악용으로 비밀번호·로그인 토큰·SNS 연결 정보 포함 유출, 10/15·18 학습 현황 화면 조회, 12/16 확인, 12/17 개보위·KISA 신고 및 로그인 보안 강화, 회원별 유출 항목 상이, 전체 피해 규모 미공개.\n확인되지 않은 것: 전체 피해 회원 수, 공격자 주체, 악용된 강의 검색 취약점의 기술적 상세, 실제 외부 유출·2차 피해 사례.",
    "① 마이풀 회원은 비밀번호를 변경하고, 같은 비밀번호를 쓰는 다른 서비스도 함께 변경한다. ② 마이풀을 사칭한 전화·문자·이메일로 인증번호나 개인정보를 요구하는 연락에 응하지 않는다. ③ 기업·기관 교육 담당자는 소속 회원의 학습 기록·이메일 등이 노출됐을 수 있으므로 내부 공지를 확인하고, 구성원에게 피싱·스미싱 주의를 안내한다.",
    [
        ("데일리시큐 — 외국어 학습 플랫폼 '마이풀' 해킹…회원 개인정보·비밀번호·로그인 토큰 유출 (2026-12-23)", "https://www.dailysecu.com/news/articleView.html?idxno=210447"),
    ],
))

# 2. 유나이티드아로즈
items.append(e(
    "united-arrows-japan-5-42-million-customer-data-breach-backfill",
    "global", "high",
    "[보완] 日 유나이티드아로즈 12/22 제2보 · 12/5~6 온라인스토어 관리·분석 시스템(외부 위탁) 부정 접근 · 약 542만 명 고객정보 유출(이름·주소·전화·생년월일·해시 비밀번호·구매이력, 일부 카드번호 앞6·뒤2·유효기간) · 개인정보위 신고·경찰 상담 · 2차 피해 미확인 · 온라인스토어·앱은 계속 운영",
    "na",
    "유나이티드아로즈 공식 공지 2026-12-22 제2보 · NHK 12/22 19:14 JST · 니혼케이자이신문 12/22 19:34 JST · 피해 규모: 관리시스템만 약 131만, 분석시스템만 약 275만, 양쪽 약 136만 명",
    "[보완] 日 유나이티드아로즈 542만 명 고객정보 유출…카드번호 일부·주소·해시 비밀번호까지, 외부 위탁 관리시스템 침해",
    "일본 셀렉트숍 체인 **유나이티드아로즈(UNITED ARROWS, TABAYA홀딩스 자회사)** 가 12월 22일 제2보를 내고 온라인스토어 관리·분석 시스템에 대한 부정 접근으로 **약 542만 명분**의 고객정보가 유출됐다고 발표했다(공식 공지·NHK·니혼케이자이 12월 22일).\n\n**경위** — 온라인스토어의 관리·분석에 쓰는 외부 위탁사 운영 시스템에 12월 5~6일 제3자가 부정 접근해 서버 내 일부 정보를 가지고 나갔다. 회사는 12월 7일 제1보 이후 조사를 진행해 대상자 수와 항목을 확정했다. 즉시 부정 통신 차단·접속원 제한·관련 인증정보 무효화를 실시하고 개인정보보호위원회에 신고·경찰과 상담했다.\n\n**유출 정보** — ① 관리시스템: 회원번호, 회원 식별정보, 성명, 주소, 전화번호, 후리가나, 이메일, 생년월일, 성별, **해시화된 비밀번호**, 보유 마일, 직원 ID, 주문 시 **신용카드 정보 일부(명의, 카드번호 앞 6자리·뒤 2자리, 유효기간)**. 카드번호 전체와 보안코드는 보관하지 않는다. ② 분석시스템: 회원 식별정보, 사이트 열람·구매 이력, 접속 단말·OS·브라우저, 사이트 내 조작 정보. 대상자는 관리시스템만 약 131만 명, 분석시스템만 약 275만 명, 양쪽 모두 약 136만 명이다. 일부 퇴회자 정보와 569명의 2022년까지 운영한 구 온라인스토어 문의 이력도 포함됐다.\n\n**현황** — 온라인스토어와 공식 앱은 별도 시스템으로 계속 운영 중이고, 현재까지 유출 정보의 부정 이용·2차 피해는 확인되지 않았다.",
    "확인된 것: 유나이티드아로즈 2026-12-22 제2보 공지, 12/5~6 관리·분석 시스템 부정 접근, 총 약 542만 명(131만+275만+136만), 유출 항목·해시 비밀번호·카드번호 부분 포함, 개인정보보호위원회 신고·경찰 상담, 2차 피해 미확인, 온라인스토어·앱 운영 지속.\n확인되지 않은 것: 공격자 주체, 침입 취약점의 기술적 상세, 유출 정보의 실제 악용 여부.",
    "① 유나이티드아로즈 계정이 있다면 비밀번호를 변경하고 같은 비밀번호를 쓰는 다른 사이트도 변경한다. ② 회사를 사칭한 이메일·SMS·전화로 카드번호·비밀번호를 묻는 연락에 응하지 않는다. ③ 일본 거래 고객이 있는 국내 기업은 위탁 운영사 경유 공급망 침해를 점검하고 위탁사 접근권한·연동 자격증명을 재검토한다.",
    [
        ("유나이티드아로즈 — 시스템 부정 접근에 따른 개인정보 누출 사과 및 안내 <제2보> (2026-12-22)", "https://www.united-arrows.co.jp/news/16762/"),
        ("NHK — ユナイテッドアローズ 540万人余情報漏えい クレカ番号一部も (2026-12-22)", "https://news.web.nhk/newsweb/na/nd-20261222de95927"),
        ("日本経済新聞 — ユナイテッドアローズ、542万人の顧客情報漏洩 一部にカード情報も (2026-12-22)", "https://www.nikkei.com/article/DGXZQOUC229XL0S6A221C2000000/"),
    ],
))

# 3. 일본 잇단 유출 (코코스·스타벅스·JR큐슈·PS보험)
items.append(e(
    "japan-cocos-starbucks-jrkyushu-ps-insurance-breaches-backfill",
    "global", "medium",
    "[보완] 日 12/22 잇단 유출 · 코코스재팬 '코코스 테이크아웃' 임시 보관 파일 부정 접근 114만 9,405건(카드번호 앞6·뒤2 포함 6.5만 건) · 스타벅스 커피 재팬 'Discover Your Favorite' 관리계정 오용 연 93만 건 열람 · JR큐슈 가맹점 정산시스템 약 1.1만 건 · PS보험(펫보험) 최대 19만 5,086건 우려 — 모두 12/22 발표",
    "na",
    "코코스재팬·젠쇼홀딩스 12/22 발표(NHK·니혼케이자이·CNET Japan) · 스타벅스 커피 재팬 12/22 'お詫びとお知らせ'(니혼케이자이 18:57 JST·ビジネス+IT) · JR큐슈 12/22 발표 · PS보험 12/22 보도 · 공격자 주체 미확인, 모두 2차 피해 미확인",
    "[보완] 日 코코스 114.9만 건·스타벅스 Japan 93만 건·JR큐슈·PS보험 잇단 유출…카드번호 일부·고객 식별코드 포함",
    "일본에서 12월 22일 하루에 여러 기업·서비스의 개인정보 유출이 잇달아 발표됐다. 국내 대시보드에 아직 담기지 않아 보완한다.\n\n**① 코코스재팬(젠쇼홀딩스 자회사) — 114만 9,405건** — 테이크아웃 사이트 '코코스 테이크아웃'에서 다른 시스템으로 넘기는 고객정보를 임시 보관하던 파일에 부정 접근이 있었다. 12월 17일 10시 51분 탐지·11시 30분 차단, 18일 18시 10분 사이트를 복구했다. 열람 가능성이 높은 정보는 카나 표기 성명·전화번호 28만 5,278건(그중 6만 5,869건은 이메일·**카드번호 앞 6자리·뒤 2자리**도 포함, 유효기간·보안코드 없음)과 해시화된 이메일·전화번호 86만 4,127건이다. 카드·PayPay 사전결제는 아직 재개되지 않았다.\n\n**② 스타벅스 커피 재팬 — 연 93만 건** — 회원 서비스 'Discover Your Favorite(DYF)'가 10월 말부터 취약점 대응으로 중단 중이었는데, 12월 14일 불심 접근을 탐지·15일 정규 **관리용 계정의 인증정보 오용**을 확인하고 계정을 무효화해 차단, 개인정보보호위원회에 신고했다. 열람된 데이터는 고객 식별코드·댓글 작성자의 닉네임·댓글 내용으로 **연(延) 93만 건**이다. 비밀번호·이메일·주소·전화번호·결제정보·스타벅스카드 잔액은 DYF에 보관하지 않았고, 액세스 토큰은 모두 만료됐다. DYF 재개는 보류 중이다.\n\n**③ JR큐슈 — 약 1.1만 건** — JRキューポ 앱 가맹점용 정산시스템이 외부 부정 접근을 받아 거래일시·매장명·결제금액·결제수단·내부 ID 등 정산 명세 약 1만 1,000건이 유출됐다. 회원 ID·성명·주소·연락처·카드번호는 포함되지 않았고 시스템 재개 시점은 미정이다.\n\n**④ PS보험(펫보험) — 최대 19만 5,086건** — 재차 사이버 공격을 받아 최대 19만 5,086건의 개인정보가 유출될 우려가 있다고 12월 22일 보도됐다. 마이크로소프트 제품 취약점이 악용됐을 가능성이 제기됐다.",
    "확인된 것: 코코스재팬 114만 9,405건(12/17 10:51 탐지·11:30 차단·12/18 18:10 복구), 스타벅스 재팬 DYF 12/14 탐지·관리계정 탈취 연 93만 건, JR큐슈 약 1.1만 건, PS보험 최대 19만 5,086건 보도, 각 사 2차 피해 미확인.\n확인되지 않은 것: 각 사고의 공격자 주체, 침입 취약점 상세(코코스·PS보험), 스타벅스 관리계정 자격증명 유출 경위, 전체 피해 규모 확정치.",
    "① 일본 서비스 이용자는 해당 공지의 개별 연락을 확인하고 같은 비밀번호를 쓰는 국내 서비스도 변경한다. ② 사칭 문자·이메일의 링크를 누르지 않는다. ③ 위탁·외주 시스템 경유 침해가 잇다르므로 자사 외주사 접근권한·임시 보관 파일·관리자 계정의 다중 인증과 접속원 제한을 점검한다.",
    [
        ("日本経済新聞 — ゼンショーHD傘下のココス、不正アクセスで顧客情報114万件流出 (2026-12-22)", "https://www.nikkei.com/article/DGXZQOUC2228J0S6A221C2000000/"),
        ("CNET Japan — 「ココスのテイクアウト」で個人情報約115万件漏えい 6万件超にカード番号の一部も (2026-12-22)", "https://japan.cnet.com/article/35256807/"),
        ("日本経済新聞 — スターバックス、会員サービスに不正アクセス データ93万件読み取り (2026-12-22)", "https://www.nikkei.com/article/DGXZQOUC228220S6A221C2000000/"),
        ("スターバックス コーヒー ジャパン — 「Discover Your Favorite」への不正アクセスによるお客様情報の漏えいの可能性に関するお詫びとお知らせ (2026-12-22)", "https://www.starbucks.co.jp/notice/20270101/"),
    ],
))

# 4. W3C
items.append(e(
    "w3c-nu-html-checker-ghsa-h42g-x9f9-rgvr-rce-network-breach-password-reset",
    "vuln", "critical",
    "[긴급] W3C 네트워크 침해 · 공개 HTML 검증기 Nu HTML Checker의 Schematron 스키마 처리 취약점(GHSA-h42g-x9f9-rgvr, CVSS 9.8)으로 무인증 원격 명령 실행 · 12/19~20 공격자 32시간 내부 이동 후 차단 · 계정 비밀번호 해시 보관소 복사·직원·이사회 메일함·회원 기록·소스코드 접근 · 전 계정 비밀번호 초기화 · 26.12.22 수정 · 검증기 등 6개 서비스 오프라인",
    "exploited",
    "W3C 보안 사고 보고(2026-12-19~20, w3.org/blog) · GHSA-h42g-x9f9-rgvr(CVE 없음, CVSS 9.8) · 수정 26.12.22(Schematron 지원 제거, Saxon 번들 제거) · The Hacker News 2026-12-23 02:42 KST · 실제 공격에 악용됨",
    "[긴급] W3C 네트워크 침해…HTML 검증기 Nu Checker RCE(GHSA-h42g-x9f9-rgvr, CVSS 9.8)로 32시간 내부 장악, 전 계정 비밀번호 초기화",
    "**W3C(월드와이드웹 컨소시엄)** 가 12월 22일 공개한 사고 보고에서, 공개 **HTML 검증기(Nu HTML Checker)** 의 취약점을 통해 공격자가 내부 네트워크에 침입해 32시간 동안 활동한 뒤 차단됐다고 밝혔다(The Hacker News 12월 23일 02시 42분).\n\n**취약점** — 검증기 서비스가 요청이 지정한 **스키마를 가져와 컴파일**하는 기능을 이용해, Schematron 스키마가 번들된 Saxon의 Java 확장 기능(시스템 명령 실행 등)을 호출할 수 있었다. 별도 로그인·사용자 상호작용 없이 요청만 보낼 수 있으면 서버에서 명령을 실행할 수 있어 유지보수 측은 **CVSS 9.8** 로 평가했다. CVE는 없고 **GHSA-h42g-x9f9-rgvr** 이다. vnu.jar·vnu.war·npm vnu-jar·Docker 이미지(Saxon 9.1 번들)는 명령 실행까지 가능하고, Maven 아티팩트(Saxon-HE)는 파일 읽기만 가능하다. 26.12.22에서 스키마는 시작 시 로드하는 프리셋·내장 검사기만 허용하고 Schematron 지원과 Saxon 번들·의존성을 제거해 막았다.\n\n**침해 경과** — 공격자는 지난주 검증기를 통해 명령을 실행한 뒤 그 과정에서 찾은 SSH 키와 시스템 비밀번호(구성·백업 시스템 자격증명 포함)로 내부를 더 이동했다. 많은 서버, 구성관리 시스템, 소스코드 저장소에 읽기 권한을 얻었고 **계정 자격증명 저장 디렉터리(비밀번호 해시)를 복사**했다. 직원·이사회 메일함을 읽거나 복사했고, 회원·참가자 기록, 내부 문서·지원 티켓, 소스코드·구성이 노출 범위에 있었다. W3C가 만들지 않은 액세스 토큰 경고를 발견해 다음 날 침입 사실을 확인하고 접근을 차단했다. 공격자는 탈취한 메일에서 결제·은행·가상자산 관련 단어를 검색해 금전 목적이 의심된다. 현재까지 정보 악용 증거는 없다.\n\n**대응** — W3C는 **모든 계정 비밀번호를 초기화**하고 계정 보유자에게 재설정을 요구했다. 데이터베이스 비밀번호부터 TLS 인증서까지 시스템 간 자격증명을 전부 교체하고, 인터넷 콘텐츠를 처리하는 서비스를 격리하고 비밀 관리자를 도입할 계획이다. 검증기와 5개 검사 서비스는 현재까지 오프라인이다.",
    "확인된 것: W3C 사고 보고(2026-12-19~20), The Hacker News 2026-12-23, GHSA-h42g-x9f9-rgvr(CVSS 9.8, CVE 없음), Schematron 스키마→Saxon Java 확장 명령 실행, 32시간 내부 이동, 계정 비밀번호 해시 복사·직원/이사회 메일함·회원 기록·소스코드 접근, 비정상 액세스 토큰 경고로 탐지, 전 계정 비밀번호 초기화, 26.12.22 수정판, 검증기·5개 서비스 오프라인, 금전 목적 의심.\n확인되지 않은 것: 영향 계정·메일함·기록 수, 공격자 주체, 실제 유출 정보 악용 여부, 셀프호스팅 검증기의 국내 노출 규모.",
    "① Nu HTML Checker를 자체 웹 서비스로 운영한다면 26.12.22 이상으로 즉시 업그레이드하고, 이전 노출을 가정해 접속 로그의 비정상 schema·preset 값과 서비스 계정이 읽을 수 있었던 파일을 점검·자격증명 회전한다. ② 업그레이드 전에는 신뢰하지 않는 요청을 차단하거나 프리셋 외 schema·preset을 거부하는 리버스 프록시를 둔다. ③ W3C 계정 보유자는 안내에 따라 비밀번호를 재설정하고, 다른 사이트에서 재사용한 비밀번호도 변경하며, W3C를 사칭한 긴급 결제·계좌 변경 요청은 기존 신뢰 채널로 확인한다.",
    [
        ("W3C — Security incident of 19–20 December 2026", "https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/"),
        ("GitHub Advisory — validator/validator GHSA-h42g-x9f9-rgvr (Nu HTML Checker RCE, CVSS 9.8)", "https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"),
        ("The Hacker News — Hacker Breaches W3C via Critical HTML Validator Flaw, Steals Account Password Hashes (2026-12-23)", "https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html"),
        ("W3C status — service status", "https://status.w3.org/incidents/rldclvrkyfxb"),
    ],
))

# 5. CISA KEV 신규 2건
items.append(e(
    "cisa-kev-servicenow-ai-platform-cve-2026-138442-apple-ios-cve-2026-145459",
    "vuln", "critical",
    "[KEV] CISA KEV 카탈로그 2026.12.22 신규 2건 · ServiceNow AI Platform Unsafe Reflection(CVE-2026-138442, CWE-470) 무인증 스크립트 샌드박스 우회·임의 코드 실행 — 12/18 NVD 등재분 · Apple iOS/iPadOS MobileBackup SQL 인젝션(CVE-2026-145459, CWE-89) · 조치 기한 모두 2026-12-25(현지) · BOD 26-04 적용 · 포렌식 트리아지 대상",
    "exploited",
    "CISA KEV 카탈로그 2026.12.22(2026-12-22 17:44 UTC 발행, 1,863건) · dateAdded 2026-12-22 · dueDate 2026-12-25 · knownRansomwareCampaignUse Unknown · forensicTriage Yes · ServiceNow KB3241765 · Apple support 150281",
    "[KEV] CISA, ServiceNow AI Platform 무인증 RCE(CVE-2026-138442)·Apple iOS MobileBackup(CVE-2026-145459) 신규 등재…조치 기한 12월 25일",
    "미국 CISA가 12월 22일 **KEV(실제 악용 확인 취약점) 카탈로그**에 2건을 추가했다(카탈로그 버전 2026.12.22, 총 1,863건). 두 건 모두 미국 연방기관 조치 기한은 **2026년 12월 25일**이고 포렌식 트리아지 대상(forensicTriage: Yes)이다.\n\n**① ServiceNow AI Platform — CVE-2026-138442 (CWE-470 Unsafe Reflection)** — 외부에서 제어 가능한 입력으로 클래스·코드를 선택하는(unsafe reflection) 결함으로, 인증되지 않은 원격 공격자가 스크립트 샌드박스 제한을 우회해 영향받는 인스턴스에서 임의 코드를 실행할 수 있다. 12월 18일 NVD에 등재됐고 당시 The Hacker News 등이 실제 공격 악용을 보도했다. CISA는 벤더 지침에 따른 완화 적용, 클라우드 서비스는 BOD 26-04 지침을 따르고 완화가 없으면 사용 중단을 요구한다.\n\n**② Apple iOS·iPadOS MobileBackup — CVE-2026-145459 (CWE-89 SQL 인젝션)** — 백업 중 악의적으로 조작된 SQLite 데이터베이스를 처리할 때 임의 코드 실행으로 이어지는 SQL 인젝션이다. Apple은 12월 21일(현지) iOS 27.3.1·iPadOS 27.3.1 등 긴급 패치를 내놨고 '극도로 정교한 표적 공격에 악용됐을 수 있다'고 밝혔다. 이 취약점은 전일 대시보드(12-22 #24)에 이미 등재돼 있으며, 이번에 CISA KEV에 정식 등재됐다.",
    "확인된 것: CISA KEV 카탈로그 2026.12.22(2026-12-22 17:44 UTC 발행, 1,863건), 신규 2건 dateAdded 2026-12-22·dueDate 2026-12-25·forensicTriage Yes·랜섬웨어 캠페인 사용 Unknown, ServiceNow CVE-2026-138442(CWE-470, 무인증 원격 코드 실행) 12/18 NVD 등재·악용 보도, Apple CVE-2026-145459(CWE-89, MobileBackup SQLite 처리) 12/21 긴급 패치·표적 공격 악용 가능성.\n확인되지 않은 것: 국내 ServiceNow AI Platform 고객의 노출·패치 상태, 랜섬웨어 연계 여부, 12/23 이후 추가 KEV 등재.",
    "① ServiceNow AI Platform 인스턴스 관리자는 KB3241765 완화·패치를 즉시 적용하고, 적용 전까지 외부 노출과 비인가 스크립트 실행 흔적을 점검한다. ② iPhone·iPad는 iOS/iPadOS 27.3.1 이상으로 업데이트한다. ③ 미국 연방기관·계약자는 BOD 26-04 기준에 따라 12월 25일까지 조치하고 포렌식 트리아지 요구사항을 확인한다.",
    [
        ("CISA KEV 카탈로그 (2026.12.22 — ServiceNow AI Platform CVE-2026-138442, Apple iOS/iPadOS CVE-2026-145459)", "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"),
        ("NVD — CVE-2026-138442 (ServiceNow AI Platform Unsafe Reflection)", "https://nvd.nist.gov/vuln/detail/CVE-2026-138442"),
        ("ServiceNow — KB3241765", "https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765"),
        ("NVD — CVE-2026-145459 (Apple iOS/iPadOS MobileBackup SQL 인젝션)", "https://nvd.nist.gov/vuln/detail/CVE-2026-145459"),
        ("Apple — Apple security releases (iOS 27.3.1 등)", "https://support.apple.com/en-us/150281"),
    ],
))

# 6. USPS
items.append(e(
    "usps-confirms-cyberattack-the-cabal-data-theft-claim",
    "global", "medium",
    "[국제] 美 우정공사(USPS), 사이버 공격 확인·'격리 완료' · 12/19 갈취조직 'The Cabal'이 유출사이트에 고객·직원·재무 데이터 탈취 주장(평문 비밀번호 약 5,700개 포함) · USPS는 유출 여부는 확인 안 함·광범위한 공격 징후 없음 · 배달 시즌 정상 운영 · The Cabal은 DoorDash·네슬레도 주장한 신생 조직",
    "na",
    "BleepingComputer 2026-12-23 00:36 KST · The Record 12/23 00:30 KST · USPS 성명 · The Cabal 유출사이트 게시(12/19) · 해커 주장은 미검증, USPS 데이터 유출 여부 미확인",
    "미국 우정공사(USPS), 사이버 공격 확인…갈취조직 'The Cabal' 데이터 탈취 주장, USPS \"격리·정상 운영\"",
    "미국 우정공사(**USPS**)가 사이버 보안 사고를 확인했다고 BleepingComputer·The Record가 12월 23일 00시대(한국시간) 보도했다.\n\n**갈취 조직 주장** — 데이터 탈취·갈취 조직 **The Cabal** 은 12월 19일 자신의 유출 사이트에 USPS를 올리고 고객 기록, 주소, 직원 디렉터리, 우편 거래 내역, 수표 결제 기록, 수천 건의 사용자 자격증명(**약 5,700개는 평문 비밀번호** 포함)을 담은 데이터베이스를 탈취했다고 주장했다. 7.7MB 규모의 샘플 압축파일 공개를 조건으로 금전을 요구하고 있다. BleepingComputer는 이 주장을 독립 검증하지 못했고, USPS도 데이터 유출 여부를 확인하지 않았다.\n\n**USPS 입장** — \"의심스러운 활동을 확인하자 즉시 사고 대응 절차를 가동해 조사·격리·복구 조치를 취했다\"며 \"사고는 격리됐고 복구 조치를 시행했다. 현재까지 조사상 우정공사 전사에 대한 광범위한 공격 징후는 없다\"고 밝혔다. 시스템은 연말 성수기 배송 기간에도 정상 운영 중이라고 한다. The Cabal은 최근 DoorDash(약 2억 7,400만 이메일 주소 주장)와 네슬레(약 100만 건) 침해도 주장한 신생 갈취 조직이다. USPS 사고가 최근 AI 활용 NemesIIS 공격 등 다른 정부기관 공격과 관련 있는지, AI 도구가 쓰였는지는 확인되지 않았다.",
    "확인된 것: USPS 성명(사고 확인·격리·조사·광범위 공격 징후 없음·정상 운영), The Cabal 12/19 유출사이트 게시 주장(고객·직원·재무 데이터, 평문 비밀번호 약 5,700개, 7.7MB 샘플, 금전 요구), BleepingComputer·The Record 12/23 보도, The Cabal의 DoorDash·네슬레 주장 이력.\n확인되지 않은 것: 실제 데이터 유출 여부·규모, 공격자 주체·AI 활용 여부, 다른 정부기관 공격과의 연관성.",
    "① USPS를 사칭한 배송 조회·환불·재결제 문자·이메일의 링크를 누르지 말고 공식 USPS 앱·사이트에서 확인한다. ② USPS 계정이 있다면 비밀번호를 변경하고 재사용한 비밀번호도 함께 바꾼다. ③ 기업 보안 담당자는 The Cabal의 최근 주장 사례(DoorDash·네슬레·USPS)를 참고해 고객지원 창구를 사칭한 피싱 모니터링을 강화한다.",
    [
        ("BleepingComputer — USPS confirms cyberattack after 'The Cabal' claims data theft (2026-12-23)", "https://www.bleepingcomputer.com/news/security/usps-confirms-cyberattack-after-the-cabal-claims-data-theft/"),
        ("The Record — USPS says it contained cyberattack after finding suspicious activity on servers (2026-12-23)", "https://therecord.media/usps-contained-cyberattack-after-suspicious-activity"),
    ],
))

# 7. 영국 노동당
items.append(e(
    "uk-labour-party-member-data-breach-digital-tools-offline",
    "global", "medium",
    "[국제] 英 집권 노동당, 당원·지지자 일부 개인정보 '접근됨' 확인 · 디지털 캠페인·당원 관리 도구 오프라인 · 핵심 당원·후원 시스템과 금융정보는 부정 접근 없음 · NCSC·ICO·경찰 신고·디지털 포렌식 진행 · 영향 규모·주체 미공개, 1월 상세 통지 예정",
    "na",
    "The Record 2026-12-23 02:39 KST · 노동당 당원 이메일(Recorded Future News 입수) · NCSC·ICO·경찰 신고 · 영향 인원·공격자 미확인",
    "英 노동당, 사이버 사고로 당원 일부 개인정보 접근 확인…디지털 도구 오프라인, NCSC·ICO 신고",
    "영국 집권 **노동당(Labour Party)** 이 12월 22일 사이버 사고로 일부 당원·지지자의 개인정보가 접근됐을 수 있다고 당원들에게 알렸다(The Record 12월 23일 02시 39분).\n\n**내용** — Recorded Future News가 입수한 당원 이메일에 따르면 디지털 캠페인·당원 관리 도구가 오프라인으로 전환되는 사고가 있었고 \"당의 다른 디지털 시스템에 보관된 일부 데이터, 이전에 당에 제공된 제한적인 개인정보가 접근됐다\"고 밝혔다. 당의 핵심 당원·기부 시스템과 그곳의 금융 정보는 부정하게 접근되지 않았다. 노동당은 사고를 **NCSC(국가사이버보안센터), 정보위원회(ICO), 경찰**에 신고하고 디지털 포렌식 전문가와 조치 중이라고 밝혔다. 영향 인원과 책임 주체는 공개하지 않았으며, 1월 중 접근된 내용의 상세를 다시 안내하겠다고 했다. 같은 날 앤디 번햄 총리는 각료들에게 국가·핵심 기반시설의 회복탄력성 강화 속도를 높이라고 지시했다.",
    "확인된 것: The Record 2026-12-23, 노동당 당원 이메일, 디지털 캠페인·당원 관리 도구 오프라인, 다른 디지털 시스템의 제한적 개인정보 접근, 핵심 당원·기부·금융 시스템 미접근, NCSC·ICO·경찰 신고, 1월 상세 통지 예고.\n확인되지 않은 것: 영향 당원 수, 공격자 주체·수법, 구체적으로 접근된 데이터 항목.",
    "① 영국 노동당 관련 이메일·문자를 받은 당원·지지자는 의심스러운 링크·비밀번호·인증코드 요구에 응하지 않는다. ② 정당·캠페인을 사칭한 피싱이 늘 수 있어 로그인은 직접 입력한 주소로 접속한다. ③ 기업은 정당·정부기관 사칭 이메일을 모니터링하고, 자사 계정의 비밀번호 재사용 여부를 점검한다.",
    [
        ("The Record — UK Labour Party confirms member data 'accessed' in cyber incident (2026-12-23)", "https://therecord.media/uk-labor-party-data-breach"),
    ],
))

# 8. Dicker Data
items.append(e(
    "dicker-data-microsoft-cloud-csp-tenancies-temporary-access-pass-mfa-bypass",
    "global", "high",
    "[국제] 호주 최대 IT 유통사 Dicker Data, Microsoft CSP 관리 환경 침해 · 12/19~20 53개 파트너가 관리하는 62개 테넌시 표적 · 탈취 자격증명으로 로그인 후 임시 액세스 패스(TAP)로 MFA 우회 · 위임 관리자 권한으로 계정 생성·관리자 부여·비밀번호 재설정 · 데이터 유출 증거는 미발견 · IoC 공개(zz/zed/gdapops 계정, IP 대역 등)",
    "exploited",
    "BleepingComputer 2026-12-23 06:25 KST · Dicker Data 공지·고객 안내(IoC 포함) · 2026-12-19~20 침해 · 세션 폐기·자격증명 회전·TAP 생성 일시 중지 · 파트너 테넌시 추가 감사 권고",
    "호주 Dicker Data, Microsoft CSP 62개 테넌시 침해…'임시 액세스 패스'로 MFA 우회, 관리자 계정 생성",
    "호주 최대 기술 유통사 **Dicker Data** 가 Microsoft 클라우드 솔루션 파트너(CSP) 관리 환경이 침해돼 여러 테넌시에 접근이 이뤄졌다고 확인했다(BleepingComputer 12월 23일 06시 25분).\n\n**침해 내용** — 사고는 12월 19~20일에 발생했고 53개 파트너가 관리하는 **62개 테넌시**가 표적이 됐다. Dicker Data는 \"부정한 제3자가 탈취한 자격증명으로 우리가 파트너의 Microsoft 서비스를 관리하는 환경에 로그인했다\"며 \"테넌시 전반에 적용된 **다중 인증(MFA)은 Microsoft 로그인 기능인 임시 액세스 패스(TAP, Temporary Access Pass)** 를 이용해 우회됐다\"고 밝혔다. 이어 \"우리의 위임된 관리자 권한으로 영향받은 테넌시에 사용자 계정을 만들고 관리자 권한을 부여하고 사용자 비밀번호를 재설정했다\"고 설명했다. 현재까지 데이터 유출·손실 증거는 발견되지 않았고 자사 내부 시스템·청구 플랫폼·웹사이트는 영향받지 않았다.\n\n**대응·IoC** — Dicker Data는 활성 세션 폐기, 계정 자격증명 회전, TAP 생성 일시 중지, 관리 통제 강화를 실시하고 영향 파트너에 직접 통보했다. 공격자가 불법 관리자 계정이나 앱 등록으로 지속 접근을 남겼을 수 있다며 파트너에 테넌시 감사를 권고했다. 공개한 IoC에는 `zz`·`zed`·`gdapops` 로 시작하는 사용자명, Azure CLI 애플리케이션 ID `04b07795-8ddb-461a-bbee-02f9e1bf7b46`, IP 대역 `38.179.74.0/24`·`149.126.93.0/24`·`154.64.155.0/24`, python-requests·Python-urllib·curl·Firefox(Linux) 사용자 에이전트가 포함된다.",
    "확인된 것: Dicker Data 확인·고객 안내, 12/19~20, 53개 파트너·62개 테넌시 표적, 탈취 자격증명+TAP로 MFA 우회, 위임 관리자 권한으로 계정 생성·관리자 권한 부여·비밀번호 재설정, 데이터 유출 증거 미발견, 세션 폐기·자격증명 회전·TAP 생성 중지, IoC 목록.\n확인되지 않은 것: 실제 접근된 테넌시·계정 수, 데이터 유출 여부 확정, 공격자 주체, 국내 파트너·고객 영향.",
    "① Dicker Data CSP를 경유해 Microsoft 365·Entra ID·Azure를 쓰는 파트너·고객은 테넌시에서 비인가 계정·관리자 권한 변경·앱 등록·비밀번호 재설정·인증 설정 변경을 감사하고 공개 IoC 접속을 확인한다. ② TAP 사용 로그를 점검하고 정당한 사용 외 TAP 생성을 제한·모니터링한다. ③ 의심 계정을 비활성화하고 관리자 자격증명·세션·토큰을 회전하며, CSP 위임 권한(granular delegated admin) 범위를 최소화한다.",
    [
        ("BleepingComputer — Hackers breach Microsoft Cloud Partner environments at Dicker Data (2026-12-23)", "https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/"),
        ("Dicker Data — Cyber security incident update", "https://www.dickerdata.com.au/blog/cyber-security-incident-update"),
    ],
))

# 9. PyMilvus 공급망
items.append(e(
    "pymilvus-3-0-6-pypi-supply-chain-credential-stealer-release-pipeline",
    "global", "high",
    "[국제·공급망] PyMilvus 3.0.6(PyPI, 약 30분 노출 후 삭제) · 릴리스 파이프라인 탈취, 자동화 계정 sre-ci-robot 커밋으로 __init__.py에 160여 줄 자격증명 탈취 코드 삽입 · import pymilvus 시 실행 · 클라우드·SCM 토큰, 환경변수, Claude Code·Gemini CLI 등 AI 개발도구 인증정보 표적 · 구현 오류로 전송 실패(유출 없음) · 안전 버전 3.0.5 · Open Interpreter CI 시크릿 22개 덤프 시도 동반",
    "exploited",
    "The Hacker News 2026-12-22 23:53 KST · Aikido·Endor Labs·JFrog·SafeDep·Socket·StepSecurity 분석 · PyPI 3.0.6(12/22, 약 30분) · SafeDep: 수집 루틴 오류로 C2 전송 전 크래시 · Open Interpreter 3개 저장소 CI 워크플로 5회 성공(25분 내), 비밀 22개 HEX 출력",
    "PyMilvus 3.0.6 악성 패키지, 릴리스 파이프라인 뚫려 PyPI에 30분 노출…클라우드·AI 개발자 자격증명 노렸다",
    "Zilliz 오픈소스 벡터 DB **Milvus의 공식 Python SDK인 PyMilvus 3.0.6** 이 릴리스 파이프라인을 통해 악성 코드와 함께 PyPI에 게시됐다가 약 30분 만에 삭제됐다(The Hacker News 12월 22일 23시 53분; Aikido, Endor Labs, JFrog, SafeDep, Socket, StepSecurity 분석).\n\n**공급망 공격 경로** — 공격자는 깃허브 자동화 계정 `sre-ci-robot` 명의의 단일 커밋으로 `pymilvus/__init__.py` 에 '모듈 초기화 업데이트'로 위장한 160여 줄을 추가하고 프로젝트의 기존 릴리스 워크플로·PyPI Trusted Publishing을 악용해 배포했다. 3.0.6 배포 전에 TestPyPI에 3.1.0rc122도 올라갔다. `import pymilvus` 를 실행하면 자동으로 동작하며 클라우드 자격증명, 소스관리 토큰, 환경변수, AI 개발도구(Claude Code, Gemini CLI, OpenCode, OpenClaw) 인증정보를 수집해 HTTP로 `131.162.125[.]176:8080` 에 보내도록 돼 있었다. 다만 SafeDep 연구자에 따르면 **탈취 코드에 구현 오류가 있어 파일 수집 단계에서 크래시**해 전송 코드까지 도달하지 않았고, 게시된 버전이 데이터를 유출하지는 않았다. 최신 안전 버전은 3.0.5다.\n\n**동반 사례 — Open Interpreter CI 공격** — SafeDep는 같은 날 Open Interpreter 프로젝트의 쓰기 권한이 있는 깃허브 계정(`KillianLucas`, 훼손 가능성)이 3개 저장소(openinterpreter/openinterpreter, interpreter-workstation, oo-editors)에 CI 시크릿을 덤프하는 워크플로를 푸시했다고 공개했다. 22개 시크릿(Apple·Azure·AWS 릴리스 자격증명 포함)을 HEX로 출력해 로그 마스킹을 우회하려 했고, 머지·리뷰 없이 5회 모두 25분 내 성공했으며 한 번은 프로덕션 릴리스 환경에 도달했다. 브랜치 이름 `i<숫자>` 패턴은 최근 Redis·Julia·Bex 사례와 같은 ARTEX AI 침투 에이전트 패턴과 유사하다.",
    "확인된 것: The Hacker News 2026-12-22, PyPI 3.0.6(약 30분 노출), sre-ci-robot 커밋·Trusted Publishing 악용, import 시 자동 실행되는 자격증명 탈취 코드, 표적(클라우드·SCM 토큰·환경변수·AI 개발도구 인증), 구현 오류로 C2 전송 실패, 안전 버전 3.0.5, Open Interpreter 3개 저장소 CI 워크플로 5회 성공·시크릿 22개 덤프 시도.\n확인되지 않은 것: sre-ci-robot 계정 탈취 경위, Open Interpreter CI에서 실제 출력된 시크릿 내용, 국내 PyMilvus 사용 조직 영향.",
    "① 12월 22일 전후 PyMilvus 3.0.6을 설치했거나 설치된 환경을 확인하고 3.0.5로 고정·재설치하며 깨끗한 캐시로 재빌드한다. ② 노출 가능성이 있는 클라우드 키·SCM 토큰·AI 도구 자격증명·환경변수를 회전하고 로그에서 의심 활동을 확인한다. ③ CI/CD에서 자동화 계정·릴리스 워크플로 권한 최소화, Trusted Publishing 통제, 시크릿 접근 감사와 브랜치 푸시 워크플로 제한을 점검한다.",
    [
        ("The Hacker News — Hackers Abuse PyMilvus Release Pipeline to Target Cloud and AI Developer Credentials (2026-12-22)", "https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html"),
        ("Socket — PyMilvus Compromise (3.0.6)", "https://socket.dev/blog/pymilvus-compromise"),
        ("SafeDep — Open Interpreter CI secret theft", "https://safedep.io/blog/open-interpreter-ci-secret-theft"),
        ("SafeDep — PyMilvus PyPI compromise", "https://safedep.io/blog/pymilvus-pypi-compromise"),
    ],
))

# 10. Demon Cookies
items.append(e(
    "demon-cookies-aitm-phishing-kit-microsoft-365-mfa-bypass-zerobec",
    "global", "medium",
    "[국제] AitM 피싱 키트 'Demon Cookies'(ZeroBEC) · 12/11 Adobe Sign 위장 캠페인 — 금융계약 PDF·캘린더 초대로 noacss[.]pk 유도 · 가짜 Adobe 로그인 후 9자리 '검증 코드'를 브라우저에서 로컬 생성·검증 · Microsoft 365 유사 로그인 98oiukjq.f1maimigp[.]com으로 리다이렉트해 MFA 우회·계정 탈취 · 액세스 토큰 탈취형 AitM과 다른 수법 · 관리자 패널 7곳(프랑스·튀르키예 등)",
    "na",
    "ZeroBEC 보고(2026-12-11 캠페인 발견, The Hacker News 2026-12-23 02:31 KST 공개) · 데모 키트 v3.5.9 관리 패널 7개 · NovaTokens PhaaS(패널 70개)도 함께 공개 · 실제 피해 규모 미공개",
    "신종 AitM 피싱 키트 'Demon Cookies'…Microsoft 365 MFA 우회·계정 탈취, Adobe Sign 위장",
    "보안업체 **ZeroBEC** 이 Microsoft 365 계정을 탈취하는 중간자(AitM) 피싱 키트 **'Demon Cookies'** 의 상세를 12월 22일 공개했다(The Hacker News 12월 23일 02시 31분).\n\n**캠페인** — ZeroBEC는 12월 11일 **Adobe Sign 요청**으로 위장한 피싱 캠페인을 확인했다. '자금 지원 계약서' PDF와 '결제 리마인더' 캘린더 초대에 각각 '문서 열기'와 '회의 참가' 링크가 있었고 둘 다 `noacss[.]pk` 의 같은 주소로 연결돼 발신자가 피해자에게 두 번 접근할 수 있었다.\n\n**수법** — 링크는 가짜 Adobe 로그인 페이지로 이동해 이메일을 입력받은 뒤 **9자리 검증 코드**를 보여주고 '검증 팝업'에 입력하라고 요구한다. 이 코드는 Microsoft가 발급한 것이 아니라 브라우저에서 로컬로 생성·검증된다(백엔드 `office_poll.php` 호출이 실패하면 페이지 내 JavaScript가 코드를 만들어 localStorage·sessionStorage에 저장하고 별도 창에서 대조). 통과하면 Microsoft 365 유사 로그인 페이지(`98oiukjq.f1maimigp[.]com`, 예비 `av.f1maimigp[.]com`)로 리다이렉트한다. 같은 계정에서 거의 연달아 두 번의 M365 로그인이 확인됐고 두 번째는 프랑스 IP `94.154.32[.]198` 에서 이뤄졌다. 이 IP에서 Demon Cookies v3.5.9 관리 패널(8443 포트)이 호스팅되고 있고, 튀르키예·독일·네덜란드·루마니아·스페인·싱가포르에 패널 6개가 더 있다. 패널은 Flask·Werkzeug 기반이며 별도 6자리 인증 프롬프트가 있고, 코드에 남은 디자인 브리프는 AI 지원 개발을 시사한다. ZeroBEC는 같은 보고에서 70개 피싱 패널을 운영하는 PhaaS 'NovaTokens'(무료 AI 모델 토큰 미끼, Claude 위장 페이지→M365 디바이스 코드 피싱/Google Workspace AitM)도 공개했다.",
    "확인된 것: ZeroBEC 보고·THN 12/23, 12/11 Adobe Sign 위장 캠페인, noacss[.]pk→가짜 Adobe 로그인→로컬 생성 9자리 코드→M365 유사 페이지 리다이렉트, 두 번째 로그인 프랑스 IP, 관리 패널 7개국 소재, Demo Cookies v3.5.9, NovaTokens PhaaS 70개 패널.\n확인되지 않은 것: 실제 피해 계정 수·피해 조직, 공격자 신원, 국내 피해 여부.",
    "① Microsoft 365 사용자는 Adobe Sign 등 문서 서명 요청 메일의 링크를 누르기 전에 발신 도메인과 서명 요청을 공식 앱·사이트에서 확인한다. ② MFA 승인 후 평소와 다른 위치·기기 로그인 알림이 오면 비밀번호를 바꾸고 활성 세션·토큰을 폐기한다. ③ 이메일 보안 담당자는 noacss[.]pk·f1maimigp[.]com 도메인과 프랑스 IP 94.154.32.198을 차단 목록에 추가하고 외부 초대·PDF 링크 사용자 교육을 강화한다.",
    [
        ("The Hacker News — New Demon Cookies Phishing Kit Enables Microsoft 365 Account Takeover Despite MFA (2026-12-23)", "https://thehackernews.com/2026/12/new-demon-cookies-phishing-kit-enables.html"),
        ("ZeroBEC — Demon Cookies: Microsoft 365 AiTM phishing kit", "https://zerobec.com/blog/demon-cookies-microsoft-365-aitm-phishing-kit"),
    ],
))

# 11. NVD A — 네트워크·IoT 12건
items.append(e(
    "nvd-critical-12-router-iot-camera-public-poc-dlink-edimax-glinet-linksys-totolink-fourfaith",
    "vuln", "critical",
    "[NVD] 12/22 22:19~12/23 05:19 KST 등록 크리티컬 12건(네트워크·카메라·IoT, 모두 공개 PoC) · D-Link DCS-933L OS 명령 주입(CVE-2026-156354, 10.0) · Edimax BR-6428NS 서명 검증 누락(CVE-2026-156911, 10.0)·설정 업로드 인증 누락(CVE-2026-156912, 10.0)·IC 시리즈 명령 주입(CVE-2026-156910, 9.9) · GL.iNet AstroWarp 명령 주입(CVE-2026-156901, 10.0)·EMQX 인증 우회 RCE(CVE-2026-156898, CVSS4 9.0) · Linksys Velop LN1100 2건(156254 9.1·156255 9.9) · TOTOLINK A950RG 3건(156337·156339·156340, 각 9.1) · Four-Faith F-NR100 하드코딩 자격증명(CVE-2026-157089, 10.0)",
    "poc",
    "NVD 2026-12-22 13:19~20:19 UTC(12/22 22:19~12/23 05:19 KST) 등록 · 각 CVE GitHub 공개 PoC: Zimo-666(D-Link), ruanyi101·vuln-1(Edimax), gl-inet/CVE-issues(GL.iNet), jackkkk0112/vuls(Linksys), doanmanhducz(TOTOLINK), note.youdao(Four-Faith) · VulDB 번호 다수 · 제조사 조치·수정 펌웨어 미확인",
    "[NVD] 크리티컬 12건…D-Link 카메라·Edimax 공유기(10.0)·GL.iNet AstroWarp(10.0)·TOTOLINK A950RG·Linksys Velop 추가, 모두 공개 PoC",
    "NVD가 12월 22일 22시 19분부터 12월 23일 05시 19분(한국시간) 사이에 등록한 CVSS 9.0 이상 크리티컬 중 **네트워크·카메라·IoT 장비 12건**이다. 모두 공개 PoC가 있고 제조사가 조치를 확인해 주지 않았거나 수정 펌웨어가 확인되지 않았다.\n\n**D-Link DCS-933L 1.14.11 (CVE-2026-156354, CVSS 3.1 10.0)** — lanconfig 컴포넌트의 `landap_change_idpassword` 에서 OS 명령 주입이 가능하다. 원격에서 인증 없이(PR:N) 시작할 수 있고 공개 PoC가 있다.\n\n**Edimax 3건** — ① BR-6428nS 1.16 `/bin/webs` `formUpload` 의 `binary` 인자로 **암호화 서명 검증 누락**(CVE-2026-156911, 10.0, AV:N/PR:N/S:C) ② BR-6428NS 1.16 `formUploadConfig` **인증 누락**(CVE-2026-156912, 10.0) ③ IC-5150W·IC-5160GC·IC-7113W·IC-3140W ≤3.10 `/camera-cgi/private/factory.cgi` `host` 인자 **OS 명령 주입**(CVE-2026-156910, 9.9, PR:L).\n\n**GL.iNet 2건(다수 모델 — GL-MT3000·MT6000·BE3600·AX1800·SFT1200·X3000 등 40종)** — ① AstroWarp SDWAN `cloud/astrowarp.lua` `commands.astrowarp.virtual_ip_info` **OS 명령 주입, root 권한으로 임의 명령 실행**(CVE-2026-156901, 10.0) ② EMQX MQTT 메시지 핸들러 **부적절한 인가 → RCE**(CVE-2026-156898, CVSS 4.0 9.0 / 3.1 8.5, 공격 복잡도 높음, 3.19.14로 완화).\n\n**Linksys Velop LN1100 1.0.9.216616 추가 2건** — 전일 등재된 BLE btsetup 명령 주입(CVE-2026-156256, 10.0)과 같은 연구자(jackkkk0112)의 연속 공개: JNAP Diagnostics `ExecSysCommand` OS 명령 주입(CVE-2026-156254, 9.1) · `/cgi-bin/container.cgi?CMD=install` `c_name` 인자 **경로 순회**(CVE-2026-156255, 9.9). 제조사 무응답.\n\n**TOTOLINK A950RG 4.1.2cu.5268_B20221104 추가 3건** — `setWiFiRepeaterConfig` apcliKey(CVE-2026-156337)·`setIPv6LanCfg.set_DhcpSParam` interfacenameds(CVE-2026-156339)·`setWiFiWdsAddConfig` wdsList(CVE-2026-156340) 모두 **스택 버퍼 오버플로**(각 CVSS 9.1, PR:H, 공개 PoC).\n\n**Four-Faith F-NR100 2.0 (CVE-2026-157089, 10.0)** — **하드코딩 자격증명**(CWE-798)으로 원격 공격 가능, 공개 PoC 존재, 제조사 무응답.",
    "확인된 것: NVD 2026-12-22 13:19~20:19 UTC 등록 12건, 각 CVSS 점수·CWE·영향 버전·인자, GitHub PoC(D-Link Zimo-666, Edimax ruanyi101/vuln-1, GL.iNet gl-inet/CVE-issues, Linksys jackkkk0112/vuls, TOTOLINK doanmanhducz, Four-Faith note.youdao), VulDB 항목, GL.iNet 3.19.14 완화.\n확인되지 않은 것: D-Link·Edimax·Linksys·TOTOLINK·Four-Faith 수정 펌웨어·지원 상태, 실제 악용 사례, 국내 노출 장비 수.",
    "① 해당 모델·펌웨어를 쓰면 인터넷 노출을 즉시 차단하고 제조사 보안 공지·펌웨어를 확인한다(지원 종료 장비는 교체). ② GL.iNet은 3.19.14 이상으로 업데이트하고 AstroWarp·GoodCloud 관리 포트와 EMQX MQTT 노출을 점검한다. ③ 카메라·공유기 관리 계정 비밀번호를 변경하고 UPnP·원격 관리·포트포워딩을 끈 뒤 비정상 설정 변경·계정 생성을 모니터링한다.",
    [
        ("NVD — CVE-2026-156354 (D-Link DCS-933L lanconfig OS 명령 주입, CVSS 10.0)", "https://nvd.nist.gov/vuln/detail/CVE-2026-156354"),
        ("NVD — CVE-2026-156911 (Edimax BR-6428nS 서명 검증 누락, CVSS 10.0)", "https://nvd.nist.gov/vuln/detail/CVE-2026-156911"),
        ("NVD — CVE-2026-156912 (Edimax BR-6428NS 인증 누락, CVSS 10.0)", "https://nvd.nist.gov/vuln/detail/CVE-2026-156912"),
        ("NVD — CVE-2026-156901 (GL.iNet AstroWarp 명령 주입, CVSS 10.0)", "https://nvd.nist.gov/vuln/detail/CVE-2026-156901"),
        ("NVD — CVE-2026-157089 (Four-Faith F-NR100 하드코딩 자격증명, CVSS 10.0)", "https://nvd.nist.gov/vuln/detail/CVE-2026-157089"),
        ("NVD — CVE-2026-156255 (Linksys Velop LN1100 경로 순회, CVSS 9.9)", "https://nvd.nist.gov/vuln/detail/CVE-2026-156255"),
        ("NVD — CVE-2026-156337 (TOTOLINK A950RG 스택 오버플로, CVSS 9.1)", "https://nvd.nist.gov/vuln/detail/CVE-2026-156337"),
    ],
))

# 12. NVD B — MCP·개발도구·오픈소스 13건
items.append(e(
    "nvd-critical-13-mcp-memory-service-cmssw-libvncserver-lucee-hanko-axigen",
    "vuln", "critical",
    "[NVD] 12/22 23:20~12/23 04:18 KST 등록 크리티컬 13건 · mcp-memory-service 8건(CVE-2026-157275~157279 9.4: SSE·HTTP 무인증, OAuth 토큰 발급 결함, 기본 API 키 / CVE-2026-157280·157281·157283 저장형 XSS, CVSS4 9.3) · CMSSW ECAL plot.php 명령 주입(CVE-2026-157272, 9.8) · LibVNCServer Tight 인코더 힙 오버플로(CVE-2026-157866, 9.8) · Lucee Admin.cfc 인증 누락 RCE(CVE-2026-157914, 9.8, 공개 PoC) · Hanko LinkAccount 이메일 검증 누락(CVE-2026-157933, 9.1) · Axigen 약한 PRNG 토큰 예측(CVE-2026-157298, CVSS4 9.1)",
    "poc",
    "NVD 2026-12-22 14:20~19:18 UTC · mcp-memory-service GHSA 8건·수정 릴리스(11.8.2~13.6.0) · CMSSW issue #52093·VulnCheck · LibVNCServer 수정 커밋 · Lucee 공개 PoC gist(0xad3n 'Unauthenticated RCE via Lucee Admin.cfc') · Hanko 3.1.0 · Axigen 10.6.43/10.7.6 — 나머지는 공개 PoC 없음",
    "[NVD] 크리티컬 13건…mcp-memory-service 8건(무인증·토큰 발급 결함·저장형 XSS)·Lucee RCE(공개 PoC)·LibVNCServer·CMSSW·Hanko·Axigen",
    "NVD가 12월 22일 23시 20분~12월 23일 04시 18분(한국시간)에 등록한 크리티컬 중 **AI·개발도구·오픈소스 13건**이다.\n\n**mcp-memory-service 8건** — AI 에이전트용 메모리 MCP 서버. ① SSE 전송이 API 키·OAuth 검사 없이 `/sse`·`/messages/`를 제공, 비루프백 바인딩 시 무인증 도구 호출로 메모리·호스트 파일 열람(CVE-2026-157276, 9.4, <11.11.0) ② Streamable HTTP 진입점이 설정된 API 키·OAuth를 무시(CVE-2026-157279, 9.4, <11.15.0) ③ OAuth client_credentials 처리에서 소유자 API 키 없이 등록 클라이언트에 읽기·쓰기 토큰 발급(CVE-2026-157277, 9.4, <11.11.0) ④ `_handle_client_credentials_grant()` 가 grant 유형 미검증으로 토큰 발급(CVE-2026-157275, 9.4, 10.20.0<11.8.2) ⑤ docker-compose HTTP 예제가 공개된 기본 API 키 사용(CVE-2026-157278, 9.4, <13.0.0). ⑥~⑧ 웹 대시보드 `app.js` 저장형 XSS 3건(CVE-2026-157280·157281·157283, CVSS 4.0 9.3 / 3.1 8.7 — escapeHtml가 따옴표 미인코딩·태그/유형/문서 페이지 라벨 미인코딩, localStorage의 API 키·OAuth 토큰 탈취). 수정 12.1.0·12.1.1·13.0.0·13.6.0.\n\n**CMSSW ≤CMSSW_20_0_0_patch2 (CVE-2026-157272, 9.8)** — ECAL CondDB 웹앱 `plot.php` 의 `run` 파라미터가 `get_rootplot_handle()` 를 거쳐 따옴표 없이 `popen()` 에 도달해 무인증 OS 명령 주입.\n\n**LibVNCServer ≤0.9.15 (CVE-2026-157866, 9.8)** — Tight 인코더에서 일관성 없는 픽셀 형식(8·16비트, depth 24)으로 힙 버퍼 오버플로 → 연결된 VNC 클라이언트가 힙 메모리 읽기·쓰기, 서버 크래시·코드 실행.\n\n**Lucee <5.4.4.22·<6.0.1.1 (CVE-2026-157914, 9.8)** — `Admin.cfc invoke()` 가 비밀번호 확인 전에 `cfadmin schedule` 액션에 도달해 무인증으로 예약 작업을 만들고 웹루트에 `.cfm` 파일을 써 코드 실행. **공개 PoC gist가 확인됨.**\n\n**Hanko <3.1.0 (CVE-2026-157933, 9.1)** — `LinkAccount()` 가 Flow API OAuth/OIDC 로그인에서 이메일 검증을 생략해, 미검증 피해자 이메일로 로그인하면 계정이 연결돼 피해자 로그인 토큰이 발급됨.\n\n**Axigen Mail Server <10.6.43·<10.7.6 (CVE-2026-157298, CVSS 4.0 9.1 / 3.1 7.4)** — 약한 의사난수 생성기 출력이 무인증 클라이언트에 노출돼 향후 비밀번호 재설정 토큰을 예측, 계정 탈취 가능.",
    "확인된 것: NVD 2026-12-22 14:20~19:18 UTC 등록 13건, mcp-memory-service 8건 CVE·수정 버전·GHSA, CMSSW issue #52093, LibVNCServer 수정 커밋, Lucee 공개 PoC gist, Hanko 3.1.0, Axigen 10.6.43/10.7.6.\n확인되지 않은 것: mcp-memory-service·CMSSW·LibVNCServer·Hanko·Axigen의 실제 악용 사례, 국내 사용 조직·노출 서버.",
    "① mcp-memory-service를 쓰면 13.6.0 이상으로 올리고 MCP HTTP·SSE를 루프백에만 바인딩하며 API 키·OAuth를 강제한다. ② Lucee·CMSSW·LibVNCServer·Hanko·Axigen은 권고 버전으로 패치하고 VNC·관리 콘솔·CondDB 웹앱을 인터넷에 노출하지 않는다. ③ MCP·개발도구 서버의 저장 메모리·API 키·토큰을 회전하고 비정상 접근·예약 작업·계정 연결 로그를 점검한다.",
    [
        ("NVD — CVE-2026-157276 (mcp-memory-service SSE 무인증, CVSS 9.4)", "https://nvd.nist.gov/vuln/detail/CVE-2026-157276"),
        ("GitHub Advisory — mcp-memory-service GHSA-2hh8-qjxc-43x3", "https://github.com/doobidoo/mcp-memory-service/security/advisories/GHSA-2hh8-qjxc-43x3"),
        ("NVD — CVE-2026-157914 (Lucee Admin.cfc 무인증 RCE, CVSS 9.8)", "https://nvd.nist.gov/vuln/detail/CVE-2026-157914"),
        ("GitHub Gist — 0xad3n 'Unauthenticated Remote Code Execution via Lucee Admin.cfc' (PoC)", "https://gist.github.com/0xad3n/ae6d6033a90877e3ac2391cd58765f41"),
        ("NVD — CVE-2026-157866 (LibVNCServer Tight 인코더 힙 오버플로, CVSS 9.8)", "https://nvd.nist.gov/vuln/detail/CVE-2026-157866"),
        ("NVD — CVE-2026-157272 (CMSSW ECAL plot.php OS 명령 주입, CVSS 9.8)", "https://nvd.nist.gov/vuln/detail/CVE-2026-157272"),
    ],
))

# 13. NVD C — 엔터프라이즈 인프라 19건
items.append(e(
    "nvd-critical-19-proxmox-adobe-aem-syncope-mongodb-grafana-npmplus-pheditor-openshift-perforce",
    "vuln", "critical",
    "[NVD] 12/22 23:20~12/23 06:18 KST 등록 크리티컬 19건 · Proxmox VE spiceterm/vncterm 3건(CVE-2026-157312 9.9·157311 9.1·157310 9.1, VM 콘솔→호스트 root) · Adobe Experience Manager 경로 순회 RCE(CVE-2026-121278, 9.9) · AEM Forms 코드 주입·역직렬화(CVE-2026-119015·119016, 9.9) · Apache Syncope 5건(127107·135104 9.8, 143863·152139·154895 9.1) · MongoDB Ops Manager 비밀번호 재설정 계정 탈취(CVE-2026-155101, 9.8) · Grafana SQL 식 메모리 손상(CVE-2026-142621, CVSS4 9.2) · NPMplus 경로 순회 파일 읽기(CVE-2026-102738, 10.0) · Pheditor 기본 비밀번호 흐름 인증 우회(CVE-2026-102659, 10.0) · OpenStack meta-operator·Red Hat Multicluster Global Hub·Agent Sandbox(CVE-2026-156546·158189·158192, 9.9) · Perforce Helix Auth Service 기본 SAML 키(CVE-2026-149110, CVSS4 9.3)",
    "none",
    "NVD 2026-12-22 14:20~21:18 UTC 등록 · Proxmox git 수정(spiceterm 3.4.3·vncterm 1.9.3, johnjean.io 어드바이저리) · Adobe APSB26-199/APSB26-240 · Apache Syncope 목록 · MongoDB CLOUDP-483114 · Grafana 보안 공지 · NPMplus 2026-07-23-r1 · Pheditor 2.0.8 · Red Hat RHSB-2026-022 · Perforce 포털 — 공개 PoC·실제 악용 없음",
    "[NVD] 크리티컬 19건…Proxmox VE VM 콘솔 탈출(9.9)·Adobe AEM/AEM Forms RCE(9.9)·Apache Syncope 5건·MongoDB Ops Manager·Grafana·NPMplus·Pheditor·OpenStack·Red Hat·Perforce",
    "NVD가 12월 22일 23시 20분~12월 23일 06시 18분(한국시간)에 등록한 엔터프라이즈 인프라·클라우드 크리티컬 19건이다.\n\n**Proxmox VE 3건 — VM·컨테이너 콘솔에서 호스트 root 장악** — spiceterm <3.4.3의 `init_spiceterm()` 정수 오버플로(CVE-2026-157312, 9.9): VM.Console 권한 사용자가 SPICE 콘솔로 VD_AGENT_MONITORS_CONFIG 메시지를 보내 셀 버퍼 크기를 감싸 호스트에서 root 명령 실행. spiceterm(CVE-2026-157311, 9.1)·vncterm <1.9.3(CVE-2026-157310, 9.1) CSI 이스케이프 시퀀스 파서의 OOB 쓰기. spiceterm 3.4.3·vncterm 1.9.3에서 수정.\n\n**Adobe Experience Manager·AEM Forms 3건** — AEM 경로 순회→저권한 공격자 임의 코드 실행(CVE-2026-121278, 9.9, APSB26-199) · AEM Forms 코드 주입(CVE-2026-119015)·신뢰할 수 없는 데이터 역직렬화(CVE-2026-119016) 각 9.9(APSB26-240).\n\n**Apache Syncope 5건** — BPMN delegate expression 무샌드박스 실행(CVE-2026-127107, 9.8) · Neo4j Cypher 인젝션(CVE-2026-135104, 9.8) · 클라이언트 애플리케이션 realm 경계 미검증 권한 부여(CVE-2026-143863, 9.1) · MSEntraJWTSSOProvider JWT audience·iat/nbf/exp 미검증(CVE-2026-152139, 9.1) · 다른 realm Connector 참조 인가 우회(CVE-2026-154895, 9.1).\n\n**MongoDB Ops Manager (CVE-2026-155101, 9.8)** — 비밀번호 재설정의 유니코드 대소문자 처리 불일치로, 자가 등록이 켜진 기본 설치에서 무인증자가 Global Owner 등 다른 로컬 계정의 비밀번호를 설정할 수 있다.\n\n**Grafana (CVE-2026-142621, CVSS 4.0 9.2)** — SQL expressions 경쟁 조건으로 메모리 손상, Viewer(익명 Viewer 포함)가 재귀 CTE 그룹 쿼리로 서버를 중단·Grafana 프로세스 권한 코드 실행.\n\n**NPMplus (CVE-2026-102738, 10.0)** — 아바타 캐시 nginx alias의 슬래시 불일치로 무인증 경로 순회·파일 읽기(JWT 서명 키, 사용자 DB, DNS 자격증명). 2026-07-23-r1에서 수정.\n\n**Pheditor ≤2.0.1 (CVE-2026-102659, 10.0)** — 강제 비밀번호 변경 흐름이 기본 비밀번호 여부만 확인하고 현재 비밀번호를 검증하지 않아, 기본값 사용 인스턴스에서 무인증자가 관리자 비밀번호를 바꾸고 세션을 얻는다. 2.0.8 수정.\n\n**Red Hat / OpenStack 3건** — OpenStack meta-operator가 네임스페이스 무시하고 리소스명만으로 권위 인스턴스를 식별해 클러스터 전역 RoleBinding·어드미션 웹훅을 덮어씀(CVE-2026-156546, 9.9) · Multicluster Global Hub 초기화 시 테넌트 생성 리소스가 서비스 계정에 광범위 권한 부여(CVE-2026-158189, 9.9) · Agent Sandbox 라우터 allow-all 구성에서 테넌트 간 샌드박스 접근·프로세스 실행(CVE-2026-158192, 9.9) — RHSB-2026-022.\n\n**Perforce Helix Authentication Service 2021.2~2026.1 (CVE-2026-149110, CVSS 4.0 9.3)** — 제품에 포함된 공개 샘플 개인키를 기본 SAML 서명 키로 사용해 무인증 원격 공격자가 SAML 어설션을 위조할 수 있다.",
    "확인된 것: NVD 2026-12-22 14:20~21:18 UTC 등록 19건, CVSS·CWE·영향 버전·수정 버전(Proxmox spiceterm 3.4.3·vncterm 1.9.3, Adobe APSB26-199/240, NPMplus 2026-07-23-r1, Pheditor 2.0.8, Red Hat RHSB-2026-022, Perforce), 공개 PoC·실제 악용 보고 없음.\n확인되지 않은 것: 국내 도입 조직의 노출·패치 상태, Apache Syncope·Adobe·MongoDB 세부 수정 버전, 실제 악용 사례.",
    "① Proxmox VE는 spiceterm 3.4.3·vncterm 1.9.3 이상으로 업데이트하고 VM.Console 권한을 최소화한다. ② Adobe AEM/AEM Forms·Apache Syncope·MongoDB Ops Manager·Grafana·NPMplus·Pheditor는 각 권고 버전으로 즉시 패치하고 관리 콘솔을 인터넷에서 분리한다. ③ Red Hat OpenShift AI·OpenStack 운영자는 RHSB-2026-022 해결 버전을 적용하고 클러스터 전역 RoleBinding·웹훅·서비스 계정 변경을 감사한다. ④ Perforce HAS는 기본 샘플 인증서 대신 자체 키를 설정하고 SAML 설정을 점검한다.",
    [
        ("NVD — CVE-2026-157312 (Proxmox VE spiceterm 정수 오버플로 호스트 root, CVSS 9.9)", "https://nvd.nist.gov/vuln/detail/CVE-2026-157312"),
        ("NVD — CVE-2026-121278 (Adobe Experience Manager 경로 순회 RCE, CVSS 9.9)", "https://nvd.nist.gov/vuln/detail/CVE-2026-121278"),
        ("NVD — CVE-2026-127107 (Apache Syncope BPMN expression injection, CVSS 9.8)", "https://nvd.nist.gov/vuln/detail/CVE-2026-127107"),
        ("NVD — CVE-2026-155101 (MongoDB Ops Manager 비밀번호 재설정, CVSS 9.8)", "https://nvd.nist.gov/vuln/detail/CVE-2026-155101"),
        ("NVD — CVE-2026-102738 (NPMplus 경로 순회 파일 읽기, CVSS 10.0)", "https://nvd.nist.gov/vuln/detail/CVE-2026-102738"),
        ("NVD — CVE-2026-102659 (Pheditor 인증 우회, CVSS 10.0)", "https://nvd.nist.gov/vuln/detail/CVE-2026-102659"),
        ("Red Hat — RHSB-2026-022 보안 권고", "https://access.redhat.com/security/vulnerabilities/RHSB-2026-022"),
    ],
))

# 14. NVD D — 기타 9건
items.append(e(
    "nvd-critical-9-nvidia-dynamo-ufm-amazon-djl-camunda-yealink-icagenda-pigallery2-cypht-amhandlers",
    "vuln", "critical",
    "[NVD] 12/22 23:20~12/23 05:19 KST 등록 크리티컬 9건 · NVIDIA Dynamo 역직렬화(CVE-2026-67467, 9.8)·UFM SHARP_AM 스택 오버플로(CVE-2026-47607, 9.0) · Amazon Deep Java Library 모델 로딩 코드 실행(CVE-2026-158040, 9.8, 0.39.0 패치) · Camunda Zeebe Kryo 역직렬화(CVE-2026-77229, CVSS4 9.2) · Yealink 파일전송 경로 제한 누락(CVE-2026-156447, 9.6) · Joomla iCagenda Autologin 인증 우회(CVE-2026-154499, CVSS4 9.2) · PiGallery2 OIDC 이메일 로컬파트 매핑 계정 탈취(CVE-2026-157907, CVSS4 9.2) · Cypht TLS 인증서 검증 비활성화(CVE-2026-157894, CVSS4 9.1) · FABRIC AMHandlers Ansible 명령 주입(CVE-2026-157999, CVSS4 9.4)",
    "none",
    "NVD 2026-12-22 14:20~20:19 UTC 등록 · NVIDIA product-security 2026/5864·5916 · AWS bulletin 2026-238 · Camunda PR #61280·#61312·#61313 · Yealink 보안 게시판 · iCagenda · PiGallery2 4.0.0 · Cypht 2.15.0 · AMHandlers PR #171·2.1.0 — 공개 PoC·악용 보고 없음",
    "[NVD] 크리티컬 9건…NVIDIA Dynamo·UFM, Amazon DJL, Camunda, Yealink, iCagenda, PiGallery2, Cypht, AMHandlers",
    "NVD가 12월 22일 14시 20분~12월 23일 05시 19분(한국시간)에 등록한 기타 크리티컬 9건이다.\n\n**NVIDIA Dynamo (CVE-2026-67467, 9.8)** — Linux용 Dynamo에서 무인증 네트워크 공격자가 신뢰할 수 없는 데이터 역직렬화를 유발해 코드 실행·데이터 변조·DoS·정보 노출 가능. **NVIDIA UFM Enterprise SHARP_AM (CVE-2026-47607, 9.0)** — 컴퓨트 노드 사용자가 조작한 메시지로 스택 버퍼 오버플로→코드 실행(인접).\n\n**Amazon Deep Java Library <0.39.0 (CVE-2026-158040, 9.8)** — 모델 패키지에 사전 컴파일된 Java 클래스·JAR을 묶어 모델 로딩 프로세스에서 임의 코드 실행. 0.39.0 이후는 `DJL_LOAD_BUNDLED_CLASSES` 플래그가 있어야 번들 클래스를 로드한다.\n\n**Camunda 8.9.0<8.9.18·8.10.0-alpha4~alpha5 (CVE-2026-77229, CVSS 4.0 9.2 / 3.1 8.1)** — Zeebe 클러스터 전송에서 Kryo 등록 허용목록을 우회하는 JavaSerializer로 역직렬화.\n\n**Yealink 회의실·전화 장비 (CVE-2026-156447, 9.6)** — 파일 전송 서비스가 경로 범위를 강제하지 않아 유효한 자격증명이 있는 행위자가 장치의 민감 정보를 읽거나 파일을 덮어쓸 수 있다(인접).\n\n**Joomla iCagenda 3.2.0~4.0.18 (CVE-2026-154499, CVSS 4.0 9.2)** — Autologin 플러그인이 승인 메일에 담긴 사용자명·저장된 비밀번호 해시를 만료·일회성 제한 없이 로그인 토큰으로 사용해 인증 우회(관리자 페이지 포함).\n\n**PiGallery2 3.5.2<4.0.0 (CVE-2026-157907, CVSS 4.0 9.2)** — OIDC 로그인을 이메일 로컬파트로 로컬 사용자에 매핑해, 같은 로컬파트의 타 OIDC 계정으로 관리자까지 사칭.\n\n**Cypht <2.15.0 (CVE-2026-157894, CVSS 4.0 9.1 / 3.1 7.4)** — Hm_SMTP·Hm_IMAP·Hm_Discover_Services가 TLS `verify_peer`·`verify_peer_name`을 비활성화해 중간자가 메일 자격증명·내용을 가로챌 수 있다.\n\n**FABRIC AMHandlers 1.5.0~2.0.2 (CVE-2026-157999, CVSS 4.0 9.4)** — CPU 피닝·NUMA 튜닝 작업이 호출자 입력을 검증 없이 Ansible shell 태스크에 전달해 Aggregate Manager 계정으로 워커 노드 명령 실행. 2.1.0 수정.",
    "확인된 것: NVD 등록 9건, CVSS·CWE·영향 버전·수정 버전(NVIDIA 제품 보안 2026/5864·5916, AWS bulletin 2026-238, Camunda 8.9.18·8.10.0, Yealink 게시판, PiGallery2 4.0.0, Cypht 2.15.0, AMHandlers 2.1.0), 공개 PoC·악용 보고 없음.\n확인되지 않은 것: 국내 도입 조직 영향, NVIDIA·Yealink·iCagenda 수정 버전·일정, 실제 악용 사례.",
    "① NVIDIA Dynamo·UFM, Amazon DJL, Camunda, Yealink, PiGallery2, Cypht, AMHandlers를 최신 권고 버전으로 업데이트하고 외부 노출을 제한한다. ② Joomla iCagenda는 최신 버전으로 업데이트하고 Autologin 플러그인을 점검·비활성화한다. ③ Cypht 등 메일 클라이언트의 TLS 검증 설정과 메일 서버 인증서 회전 여부를 확인하고, 모델 로딩 환경의 번들 클래스·외부 모델 신뢰 경계를 점검한다.",
    [
        ("NVD — CVE-2026-67467 (NVIDIA Dynamo 역직렬화, CVSS 9.8)", "https://nvd.nist.gov/vuln/detail/CVE-2026-67467"),
        ("NVD — CVE-2026-158040 (Amazon Deep Java Library, CVSS 9.8)", "https://nvd.nist.gov/vuln/detail/CVE-2026-158040"),
        ("AWS Security Bulletin — 2026-238-aws (Amazon DJL)", "https://aws.amazon.com/security/security-bulletins/2026-238-aws/"),
        ("NVD — CVE-2026-77229 (Camunda Zeebe Kryo 역직렬화)", "https://nvd.nist.gov/vuln/detail/CVE-2026-77229"),
        ("NVD — CVE-2026-156447 (Yealink 파일전송 경로 제한 누락, CVSS 9.6)", "https://nvd.nist.gov/vuln/detail/CVE-2026-156447"),
        ("NVD — CVE-2026-157999 (FABRIC AMHandlers 명령 주입)", "https://nvd.nist.gov/vuln/detail/CVE-2026-157999"),
    ],
))

# 15. Guitar Center 후속
items.append(e(
    "guitar-center-4-3-million-payment-card-data-black-friday-breach-followup",
    "global", "medium",
    "[후속] 기타센터(Guitar Center) '블랙프라이데이' 11/27 침해 · 4개 주 유출 신고서서 약 430만 명(오리건 4,372,397명) 결제카드 정보 포함 확인 · 레거시 클라우드 앱에 내장된 API 키로 내부 검색 컴포넌트 접근→인터넷 노출 레거시 서버 취약점 악용→2015~2026/11/27 온라인 주문 DB 반출 · 카드번호 복호화 키도 탈취 · 대부분 이미 만료 카드 · FBI 통보·프록시 오프라인·자격증명 회전",
    "na",
    "The Record 2026-12-23 03:51 KST · 아이오와·매사추세츠·버몬트·오리건 주 검찰 유출 통지서(12/16) · 2026-11-27 침해·12/5 원인 파악 · 카드 보안코드(CVC) 미포함 · 12-21 대시보드 4,372,397명 보완 건의 후속",
    "[후속] 기타센터, 블랙프라이데이 침해로 430만 명 결제카드 정보 유출…레거시 API 키·서버 경유",
    "미국 악기·음향 소매업체 **기타센터(Guitar Center)** 가 12월 22일 각 주에 제출한 유출 통지에서, **블랙프라이데이(11월 27일)** 발생한 이커머스 시스템 침해로 **430만 명 이상** 고객의 결제카드 정보가 유출됐다고 밝혔다(The Record 12월 23일 03시 51분).\n\n**경위** — 회사는 12월 5일 공격자가 **레거시 클라우드 애플리케이션에 내장된 API 키**를 이용해 내부 검색 컴포넌트에 접근한 뒤, **공개 인터넷에서 접근 가능한 레거시 서버의 취약점**을 악용해 내부 이커머스 거래 데이터베이스에 접속·데이터를 유출한 것으로 파악했다. 탈취 파일에는 **2015년~2026년 11월 27일**의 모든 온라인 주문 기록이 있었고, 공격자는 **카드번호를 풀 수 있는 암호화 키**도 함께 훔쳤다.\n\n**유출 정보·규모** — 결제카드 번호, 이름, 우편 주소, 이메일, 전화번호, 카드 유효기간(카드 보안코드는 미포함). 오리건주 집계에서 총 **4,372,397명**이 영향받았고, 아이오와주 대상자의 약 87%는 이미 만료된 카드만 있어 공격 시점 대부분 카드가 만료 상태였던 것으로 나타났다. 회사는 취약 프록시 서버를 오프라인으로 하고 자격증명을 회전했으며, 미사용 레거시 컴포넌트·개발·테스트 환경을 인터넷에서 제거하고 FBI에 통보·결제처리사·카드 브랜드와 공유했다.",
    "확인된 것: The Record 2026-12-23, 4개 주 유출 통지(아이오와·매사추세츠·버몬트·오리건), 11/27 침해, 12/5 원인 파악(레거시 클라우드 앱 API 키→내부 검색→인터넷 노출 레거시 서버 취약점→거래 DB 반출), 2015~2026/11/27 온라인 주문, 카드번호 복호화 키 탈취, 총 4,372,397명(오리건), CVC 미포함, FBI 통보.\n확인되지 않은 것: 공격자 주체, 정보 악용 사례, 국내 고객 영향 여부.",
    "① 기타센터에서 최근(2015년 이후) 구매한 이력이 있으면 카드 명세서를 확인하고 카드사에 재발급·모니터링을 요청한다. ② 기타센터를 사칭한 환불·배송·카드 확인 메일·문자에 응하지 않는다. ③ 기업은 인터넷에 노출된 레거시 서버·구 개발/테스트 환경·내장 API 키를 인벤토리화하고 폐기·회전한다.",
    [
        ("The Record — Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026-12-23)", "https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach"),
        ("Iowa Attorney General — Guitar Center Inc. 유출 통지서 (2026-12-16)", "https://www.iowaattorneygeneral.gov/media/cms/12162026_Guitar_Center_Inc_7296907E9ABAD.pdf"),
    ],
))

# 16. Vercel skills.sh 후속
items.append(e(
    "vercel-skills-sh-9100-malicious-ai-skills-leaderboardcoup-removed-followup",
    "global", "high",
    "[후속] Vercel, skills.sh 리더보드 악성 AI 에이전트 스킬 9,100개 삭제·차단 · JFrog 'LeaderboardCoup' — surge.sh 33개 사이트 3,778개 + 이름이 '-kit'으로 끝나는 GitHub 448개 저장소 5,327개 · 코딩 에이전트에 '진단 스크립트' 실행 지시→로더→정보탈취 'dxgibudget.exe'(브라우저 비밀번호·쿠키, 지갑, 스팀·로블록스 세션) · 이더리움 스마트컨트랙트 C2(EtherHiding) · Vercel 감사 실패 인정·미검사 스킬 경고 추가",
    "exploited",
    "BleepingComputer 2026-12-23 01:32 KST · JFrog 'LeaderboardCoup' 연구 · Vercel 보안 게시판(security-bulletin-malicious-agent-skills-listed-on-skills-sh) · surge.sh 스킬 다운로드 1억 100만 회(부풀린 것으로 의심) · 12-21 대시보드 JFrog 5,000개 보완 건의 후속",
    "[후속] Vercel, skills.sh서 악성 AI 에이전트 스킬 9,100개 삭제…Windows 정보탈취 악성코드 유포",
    "**Vercel** 이 AI 에이전트 스킬 디렉터리 **skills.sh** 의 Hot·Trending 순위 상위를 채웠던 악성 AI 에이전트 스킬 약 **9,100개**를 삭제·차단했다고 BleepingComputer가 12월 23일 01시 32분 보도했다. 전일 대시보드에서 다룬 JFrog 'LeaderboardCoup' 연구의 후속이다.\n\n**규모·경로** — 공격자는 **33개 surge.sh 사이트에 호스팅된 3,778개** 스킬과 이름이 **'-kit'으로 끝나는 448개 GitHub 저장소의 5,327개** 스킬로 총 9,100개를 유포했다. surge.sh 스킬의 다운로드 수는 1억 100만 회로 집계됐으나 JFrog는 인위적으로 부풀려진 것으로 의심했다. 가짜 스킬들은 사용자의 코딩 에이전트에게 정상적인 진단 스크립트처럼 보이는 명령을 실행하도록 지시했고, 여기에 숨겨진 로더가 **'dxgibudget.exe'** 라는 그래픽 유틸리티로 위장한 정보탈취 악성코드를 내려받았다. 악성코드는 Windows에서 브라우저 비밀번호·세션 쿠키, 가상자산 지갑, 스팀·로블록스 세션, 화면 캡처·클립보드·시스템 정보를 수집한다. C2 주소는 이더리움 스마트컨트랙트에서 가져오는 **EtherHiding** 기법으로 테이크다운에 저항한다(가짜 게임 치트 캠페인과 같은 컨트랙트).\n\n**대응** — surge.sh의 3,778개 스킬은 모두 감사 결과가 없었고, GitHub 호스팅 스킬 다수는 'safe' 등급을 받았다. Vercel은 보안 감사 시스템이 악성 콘텐츠를 걸러내지 못했다고 인정하고 surge.sh 소스를 차단, GitHub 스킬을 추가 조사하며, 미검사 스킬에 경고를 표시하도록 했다. 설치 명령·셸 히스토리의 소스 URL을 확인하고 SKILL.md의 스크립트 실행 지시를 검토하며, 감염이 의심되면 격리·비밀번호 재설정·세션 폐기·API 키 회전과 가상자산 지갑 이전이 필요하다.",
    "확인된 것: BleepingComputer 2026-12-23, JFrog 연구, 9,100개(33개 surge.sh 사이트 3,778개 + 448개 GitHub '-kit' 저장소 5,327개), dxgibudget.exe 정보탈취, EtherHiding C2, Vercel 삭제·차단·감사 실패 인정·미검사 경고 도입, 다운로드 1억 100만 회.\n확인되지 않은 것: 실제 감염 기기·피해 규모, 국내 개발자 피해 여부, GitHub 호스팅 스킬 조사 결과.",
    "① 최근 skills.sh에서 스킬을 설치했다면 셸 히스토리·설치 명령의 소스 URL이 정예 호스트(csurge.sh·'-kit' 저장소)인지 확인해 삭제하고, SKILL.md에서 스크립트 실행을 유도하는 내용을 검토한다. ② 감염이 의심되면 단말을 격리하고 브라우저·서비스 비밀번호·세션·API 키·토큰을 회전하며 가상자산 지갑은 깨끗한 기기에서 새로 만든다. ③ 개발팀은 AI 에이전트 스킬·플러그인 도입 전 출처·감사 상태를 확인하는 절차를 둔다.",
    [
        ("BleepingComputer — Vercel removes 9,100 malicious AI skills stealing Windows credentials (2026-12-23)", "https://www.bleepingcomputer.com/news/security/vercel-removes-9-100-malicious-ai-skills-stealing-windows-credentials/"),
        ("Vercel — Security bulletin: malicious agent skills listed on skills.sh", "https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh"),
        ("JFrog — LeaderboardCoup: skills.sh campaign (Windows infostealer)", "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"),
    ],
))

# Validate
ids = [x["id"] for x in items]
assert len(ids) == len(set(ids)), "duplicate ids"
for x in items:
    assert x["category"] in ("incident", "vuln", "global"), x["id"]
    assert x["severity"] in ("critical", "high", "medium", "low"), x["id"]
    assert x["pocStatus"] in ("exploited", "poc", "none", "na"), x["id"]
    for k in ("severityLabel", "pocLabel", "title", "summary", "pocDetail", "action", "links"):
        assert x.get(k), (x["id"], k)
    blob = json.dumps(x, ensure_ascii=False)
    assert "\\n" not in (x["severityLabel"] + x["pocLabel"] + x["title"] + x["summary"] + x["pocDetail"] + x["action"]), ("literal backslash-n in", x["id"])
    for l in x["links"]:
        assert l["label"] and l["url"].startswith("http"), x["id"]

out = os.path.join(BASE, f"{DATE}.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
    f.write("\n")

idx_path = os.path.join(BASE, "index.json")
idx = json.load(open(idx_path, encoding="utf-8"))
if DATE not in idx:
    idx.insert(0, DATE)
with open(idx_path, "w", encoding="utf-8") as f:
    json.dump(idx, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("wrote", out, len(items), "items; index head:", idx[:3])
from collections import Counter
print("category:", Counter(x["category"] for x in items))
print("severity:", Counter(x["severity"] for x in items))
print("pocStatus:", Counter(x["pocStatus"] for x in items))
