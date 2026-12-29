# -*- coding: utf-8 -*-
import json, os

BASE = os.path.join(os.path.dirname(__file__), "..", "data", "2026-12-29.json")
D = "2026-12-29"

new_items = []

# 1. Citrix Endpoint Management cloud breach
new_items.append({
    "id": "2026-12-29-citrix-endpoint-management-cloud-breach-cve-2026-90436-credential-rotation",
    "category": "global",
    "severity": "critical",
    "severityLabel": "[긴급·해외] Citrix Endpoint Management 클라우드 서비스 침해 — 12-24 CVE-2026-90436(Apache Axis 1.4)으로 서버 장악, 고객 데이터·자격증명 복사 · 전 CEM 클라우드 고객에 자격증명·인증서 교체 권고 · XenMobile Server 핫픽스(10.15 RP15·10.16 RP10)",
    "pocStatus": "poc",
    "pocLabel": "Citrix 커뮤니티 사고 공지(12-28) · 보안권고 CTX697472(12-28, Critical) · CVE-2026-90436(Apache Axis 1.x SOAP fault 역직렬화, CVSS 3.1 9.8) · CISA KEV 11-18 등재 · THN 12-29 · 침입 12-24, CEM 클라우드 고객 데이터·백업 복사, XenMobile Server 악용 관측",
    "title": "[긴급·해외] Citrix Endpoint Management 클라우드 침해…CVE-2026-90436으로 고객 데이터·자격증명 복사, 전 고객에 교체 권고",
    "summary": (
        "Citrix(Cloud Software Group)가 12월 28일 **Citrix Endpoint Management(CEM) 클라우드 서비스**의 프로덕션 환경이 **12월 24일** 공격자에게 침해돼 고객 데이터가 복사됐다고 공지했다(THN 12-29 보도). 공격자는 **CVE-2026-90436**(Apache Axis 1.4의 SOAP fault 역직렬화, CVSS 3.1 9.8)으로 **클라우드 서버 1대를 장악**한 뒤 서비스 자격증명, 고객 데이터베이스, 백업 데이터에까지 접근했다. Citrix는 공격자 접근을 차단하고 클라우드 환경을 **새 서버로 재구축**했으며 Citrix가 관리하던 비밀·인증서를 교체했지만, **고객이 직접 설정한 자격증명은 고객이 교체해야 한다**고 밝혔다.\n\n"
        "**노출 가능 정보** — 고객이 CEM에 저장해 기기 관리에 쓰는 정보로, 고객에 따라 **사용자명·이메일 주소·휴대전화번호**, **기기 정보(위치 이력 포함)**, **디렉터리·게이트웨이 설정**, **서비스에 설정된 자격증명·토큰·인증서·키**가 포함된다. Citrix는 영향받은 고객의 서비스 내 **모든 자격증명과 키를 암호화된 값까지 노출된 것으로 간주**한다고 밝혔다. 영향 고객사 수·공격자 신원·유출 데이터의 사용·복호화 여부는 공개되지 않았고, 다른 Citrix·Cloud Software Group 제품 침해 증거는 없다고 한다.\n\n"
        "**CVE-2026-90436** — Apache Axis 1.x(1.4까지)에서 SOAP fault를 역직렬화할 때 인증 검사 전에 클래스를 로드·생성할 수 있는 취약점이다. Apache는 11월 6일 공개하면서 단종된 1.x용 수정판은 계획이 없다고 밝혔고, 11월 중순부터 실제 공격(Atlassian Confluence Data Center·N-able N-central 연계)이 관측돼 CISA가 **11월 18일 KEV에 등재**(조치 기한 11월 21일)했다. Citrix 클라우드 침입은 KEV 등재 36일 뒤, 공개 48일 뒤에 일어났다.\n\n"
        "**XenMobile Server(자체 운영)** — 같은 결함이 고객이 직접 운영하는 XenMobile Server 공격에도 쓰인 것이 관측돼, Citrix는 **10.15 Rolling Patch 15 Hotfix** 또는 **10.16 Rolling Patch 10 Hotfix** 이상으로 올리라고 권고했다(보안권고 CTX697472, Critical). 기본 롤링 패치 릴리스 노트에는 보안 수정이 없어 **Hotfix가 적용됐는지** 반드시 확인해야 하며, NetScaler WAF 시그니처 갱신으로 완화할 수 있다. 클라우드 침해 데이터 유출 자체는 자체 운영 서버와 무관하다고 밝혔다."
    ),
    "pocDetail": (
        "확인된 것: Citrix 커뮤니티 'Notice of Security Incident: Citrix Endpoint Management Cloud Service'(12-28, Mohan Sekar) · Citrix 보안권고 CTX697472(12-28, Critical) · CVE-2026-90436(Apache Axis 1.x SOAP fault 역직렬화, 무인증 원격 클래스 인스턴스화, CVSS 3.1 9.8, Apache 11-06 공개, CISA KEV 11-18 등재) · 침입 12-24, CEM 클라우드 서버 1대 장악→서비스 자격증명·고객 DB·백업 접근 · 노출 가능 정보(사용자명·이메일·휴대전화번호, 기기 정보·위치 이력, 디렉터리·게이트웨이 설정, 자격증명·토큰·인증서·키) · 암호화된 값까지 노출 간주 · 서비스 재구축·Citrix 관리 비밀 교체 · 고객 조치 7항목(API 키·Apple VPP/DEP 토큰 회전, APNs 등 인증서 갱신, AD·Entra ID·LDAP bind 비밀번호 재설정, Wi-Fi·VPN 비밀번호 변경, 12-24 이후 등록 기기·계정 점검, 피싱 경고, 개인정보 통지 의무 검토) · XenMobile Server 10.15 RP15 Hotfix / 10.16 RP10 Hotfix 이상, 자체 운영 인스턴스 악용 관측 · THN 12-29 · CyberSIXT 12-28 17:55 UTC.\n"
        "확인되지 않은 것: 영향 고객사 수·유출 규모, 공격자 신원, 공격자가 데이터를 사용·복호화했는지, 클라우드가 노출된 기간, XenMobile 서버 공격 피해 수."
    ),
    "action": (
        "① CEM 클라우드 고객은 영향 통보 여부와 무관하게 즉시 ①CEM에 설정한 API 키·액세스 토큰(Apple VPP·DEP 토큰 포함) 회전 ②APNs 인증서 등 인증서 갱신·교체 ③CEM에 연결한 Active Directory·Microsoft Entra ID 자격증명과 LDAP bind 서비스 계정 비밀번호 재설정 ④기기 정책으로 배포한 Wi-Fi·VPN 비밀번호 변경 ⑤12월 24일 이후 CEM 등록 기기·계정의 미승인 활동 점검 ⑥이름·이메일·전화번호를 인용한 피싱 주의 안내 ⑦CEM 저장 데이터의 개인정보 해당 여부와 자체 통지 의무 검토를 수행한다. "
        "② APNs 인증서는 같은 기관명·Apple ID로 갱신해야 재등록을 피할 수 있다. "
        "③ XenMobile Server 자체 운영 기관은 10.15 Rolling Patch 15 Hotfix / 10.16 Rolling Patch 10 Hotfix 이상으로 즉시 올리고(기본 패치에 수정이 없음), 적용 전후 침해 흔적을 점검하며 NetScaler WAF 시그니처를 갱신한다. "
        "④ Apache Axis 1.x를 쓰는 다른 내부 제품(Confluence Data Center, RSA Authentication Manager 등)도 노출 여부를 점검한다."
    ),
    "links": [
        {"label": "Citrix Community — Notice of Security Incident: Citrix Endpoint Management Cloud Service (12-28)", "url": "https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/"},
        {"label": "Citrix Support — CTX697472: Citrix Security Advisory for Impact of CVE-2026-90436 on Citrix Endpoint Management - XenMobile Server (12-28)", "url": "https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX697472&articleTitle=Citrix_Security_Advisory_for_Impact_of_CVE_2026_90436_on_Citrix_Endpoint_Management_XenMobile_Server"},
        {"label": "The Hacker News — Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation (12-29)", "url": "https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html"}
    ],
    "date": D
})

# 2. mailcow 2026-12b SOGo path traversal active exploitation
new_items.append({
    "id": "2026-12-29-mailcow-2026-12b-sogo-path-traversal-active-exploitation-email",
    "category": "vuln",
    "severity": "critical",
    "severityLabel": "[긴급·해외] mailcow 2026-12b 긴급 업데이트 — SOGo 경로 조작 취약점 실제 악용 신고, 무인증 파일 읽기로 '서버 내 모든 메일함' 접근 가능 · CVE 없음 · Alinto 수정판 없음",
    "pocStatus": "poc",
    "pocLabel": "mailcow 2026-12b 릴리스 노트·악용 보고(12-28) · SOGo 경로 조작(CVE 미부여, SOGo 5.12.14 및 이전) · 실제 악용 보고 확인 · 영향 mailcow 2026-12(12-16)·2026-12a(12-17) 및 SOGo 쓰는 모든 구버전 · 컨테이너 sogo 5.12.14-2 / dovecot 2.3.21.1-7 · THN 12-29 12:01 KST",
    "title": "[긴급·해외] mailcow 2026-12b 긴급 업데이트…SOGo 경로 조작 취약점 실제 악용 신고, '서버 내 모든 메일함 접근 가능'",
    "summary": (
        "오픈소스 메일 서버 스위트 **mailcow**가 12월 28일 **2026-12b** 긴급 보안 업데이트를 공개했다. 기본으로 켜져 있는 웹메일·캘린더 서비스 **SOGo**의 경로 조작(path traversal) 취약점에 대한 **실제 악용 신고를 받았다**고 밝혔다. 무인증 공격자가 SOGo 컨테이너 안의 파일을 읽을 수 있고, 그 파일에 든 정보로 **서버의 모든 메일함에 접근**할 수 있다.\n\n"
        "**영향 범위와 패치** — 수정판은 **2026-12b뿐**이다. 이달 초 업데이트 **2026-12(12-16)·2026-12a(12-17)**와 SOGo가 켜진 그 이전 모든 설치는 다시 올려야 한다. 취약·수정 빌드 모두 SOGo 5.12.14를 탑재해 **버전 확인만으로는 구분되지 않는다** — 컨테이너 이미지 태그가 다르다: `sogo-mailcow` `5.12.14-1` → `5.12.14-2`, `dovecot-mailcow` `2.3.21.1-6` → `2.3.21.1-7`. `./update.sh`로 2026-12b로 올리면 된다.\n\n"
        "**왜 모든 메일함인가** — mailcow는 SOGo에 Dovecot 내부 마스터 자격증명을 넘기는데, Dovecot 마스터 사용자는 어떤 메일함으로도 로그인할 수 있다. SOGo 컨테이너에서 파일 1개를 읽으면 메일 저장소 전체의 열쇠를 얻는 구조다. 이번 업데이트는 SOPE(SOGo 기반 프레임워크) 패치 2건(리소스 이름·경로 검사, URL 디코딩 수정)과 함께, 생성된 마스터 자격증명을 **localhost와 SOGo 컨테이너에서만** 받도록 제한했다. `mailcow.conf`에서 `DOVECOT_MASTER_PASS`를 직접 설정한 서버는 업데이트 후 그 값도 변경해야 한다.\n\n"
        "**임시 조치** — 바로 올릴 수 없으면 `SKIP_SOGO=y`를 설정하고 `docker compose up -d`로 웹메일·CalDAV·CardDAV·ActiveSync를 끄거나, `data/conf/nginx/site.sogo-workaround.custom`에 제공된 nginx 규칙 3종(백슬래시·`%5c`·`%00`, 상위 경로 `../` 인코딩, 인코딩된 슬래시 차단)을 넣고 `docker compose restart` 한다.\n\n"
        "**맥락** — 이 결함에는 아직 **CVE가 없다**. 수정 패치는 GitHub에 **12월 9일 자**로 공개돼 19일 동안 SOGo 릴리스 없이 공개 소스에 있었고, 프로젝트는 스캐너가 쉽게 찾을 수 있었다고 밝혔다. SOGo 유지관리사 **Alinto는 이 패치를 아직 어떤 릴리스에도 넣지 않았고**(SOGo 릴리스는 11-24의 5.12.14가 마지막) mailcow 밖의 SOGo 서버에는 벤더 수정판이 없다. 이 취약점은 12-28 공개돼 5.12.13에서 고친 **무인증 SQL 인젝션 CVE-2026-160954**(CVSS 3.1 9.8 / 4.0 9.3)와는 별개다. 피해 서버 수·메일 열람 여부·탐지 지표는 공개되지 않았다."
    ),
    "pocDetail": (
        "확인된 것: mailcow 2026-12b 릴리스 노트('Critical security update, please update now', 12-28)와 악용 보고 · 취약점은 SOGo 경로 조작(CVE 미부여), 무인증으로 SOGo 컨테이너 파일 읽기→내부 Dovecot 마스터 자격증명→모든 메일함 접근 · 영향: mailcow 2026-12(12-16)·2026-12a(12-17) 및 SOGo 사용 구버전(최고 영향 버전 미명시) · 취약·수정 빌드 모두 SOGo 5.12.14, 컨테이너 태그 sogo 5.12.14-1→5.12.14-2, dovecot 2.3.21.1-6→2.3.21.1-7 · 임시조치 SKIP_SOGO=y 또는 nginx 규칙 3종 · 수동 DOVECOT_MASTER_PASS 변경 필요 · SOPE 패치 2건 GitHub 12-09 게시(출시까지 19일), Alinto 릴리스는 11-24 5.12.14가 마지막 · 별개 CVE-2026-160954(SOGo 무인증 SQLi, CVSS 3.1 9.8 / 4.0 9.3, 5.12.13에서 수정, CVE-2026-160955 경로 조작은 로그인 사용자 필요) · THN 12-29 12:01 KST, securityonline 12-28 · 제보 TeamAggroDEV.\n"
        "확인되지 않은 것: 피해 서버 수·공격자·메일 열람 여부·탐지용 로그 지표, 경로 조작 취약점의 CVE 번호."
    ),
    "action": (
        "① mailcow 운영자는 `./update.sh`로 **2026-12b**로 올리고, 버전이 아니라 이미지 태그(sogo 5.12.14-2, dovecot 2.3.21.1-7)로 적용을 확인한다. "
        "② `mailcow.conf`에 `DOVECOT_MASTER_PASS`를 직접 설정했다면 업데이트 후 변경하고 `docker compose up -d`로 반영한다. "
        "③ 즉시 업데이트가 어려우면 `SKIP_SOGO=y`+`docker compose up -d`로 SOGo를 끄거나 nginx 규칙 3종을 적용한다. "
        "④ 업데이트 후에도 nginx·SOGo 로그에서 백슬래시·`%2f`·`%00`·상위 경로 인코딩 요청과 비정상 메일함 접근을 점검한다. "
        "⑤ mailcow 밖에서 SOGo를 단독 운영하는 기관은 벤더 수정판이 없으므로 인터넷 노출을 막고 WAF·접근 제한을 적용하며, CVE-2026-160954(SQLi) 수정 여부(5.12.13 이상)도 함께 확인한다."
    ),
    "links": [
        {"label": "The Hacker News — mailcow Warns of Attacks Targeting SOGo Flaw That Can Expose Every Mailbox on a Server (12-29)", "url": "https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html"},
        {"label": "mailcow — Release 2026-12 (2026-12b critical security update)", "url": "https://mailcow.email/posts/2026/release-2026-12/"},
        {"label": "NVD — CVE-2026-160954 (SOGo 무인증 SQL 인젝션, 5.12.13에서 수정)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160954"}
    ],
    "date": D
})

# 3. NVD 11:25 KST batch critical 3
new_items.append({
    "id": "2026-12-29-nvd-critical-3-drytrix-timetracker-unmark-tunarr-1125-batch",
    "category": "vuln",
    "severity": "critical",
    "severityLabel": "[NVD·긴급] 11:25 KST 배치 크리티컬 3건 — DRYTRIX TimeTracker SAML 로그인 인증 우회 9.8(CVE-2026-161356) · Unmark 무인증 SQL 인젝션 9.1(CVE-2026-161347) · Tunarr 미디어 소스 자격증명 노출 8.6/9.2(CVE-2026-161355)",
    "pocStatus": "na",
    "pocLabel": "NVD 2026-12-29 02:25 UTC(11:25 KST) 배치 37건 중 CVSS 9.0+ 3건 · 3건 모두 VulnCheck CNA·GitHub 수정 커밋·수정판 공개, 공개 익스플로잇 코드 미확인 · CISA KEV(2026.12.28판 1,870건) 미등재 · 이번 구간 CISA KEV 신규 등재 없음",
    "title": "[NVD·긴급] 11:25 배치 크리티컬 3건…DRYTRIX TimeTracker SAML 인증 우회 9.8·Unmark 무인증 SQLi 9.1·Tunarr 자격증명 노출 8.6/9.2",
    "summary": (
        "NVD가 12월 29일 **11시 25분 KST(02:25 UTC)** 배치로 37건의 CVE를 공개했고, 이 중 CVSS 9.0 이상 크리티컬은 **3건**이다(같은 시간대 CISA KEV 신규 등재 없음, 2026.12.28판 1,870건 유지). 세 건 모두 CNA VulnCheck가 GitHub 수정 커밋·수정판과 함께 공개했고, 공개 익스플로잇 코드는 확인되지 않았다.\n\n"
        "**CVSS 9.8 — DRYTRIX TimeTracker 5.20.0 이상 5.23.0 미만 (CVE-2026-161356, CVSS 3.1 9.8 / 4.0 9.3, CWE-288)** — `AUTH_METHOD=saml`로 설정된 환경에서 `app/routes/auth.py`의 `login()` 뷰에 `POST /login`으로 **유효한 사용자명(예: admin)과 비밀번호 없이** 인증 세션을 얻을 수 있다. 2단계 인증을 쓰지 않는 계정이 대상이다. 수정판은 **5.23.0**(커밋 c5ff0eb).\n\n"
        "**CVSS 9.1 — Unmark 2026.2 미만 (CVE-2026-161347, CVSS 3.1 9.1 / 4.0 9.3, CWE-89)** — `Plain_Controller::getUserInfo()`가 `user_token` 파라미터를 SQL에 그대로 넣는 **무인증 SQL 인젝션**이다. DB의 모든 데이터(비공개 북마크, 비밀번호 재설정 토큰 포함)를 읽어 재설정 토큰으로 계정을 탈취할 수 있다. 수정판은 **2026.2**(커밋 ab3b594).\n\n"
        "**CVSS 8.6/9.2 — Tunarr 2026.12.1 미만 (CVE-2026-161355, CVSS 3.1 8.6 / 4.0 9.2, CWE-522)** — 무인증 공격자가 `PUT /api/media-sources/:id`에 새 accessToken 없이 요청해 Plex·Jellyfin·Emby 미디어 소스 URI를 자기 서버로 바꿔 저장된 **액세스 토큰을 가로챌 수 있다**. 수정판은 **v2026.12.1**(커밋 5abe0e6).\n\n"
        "**같은 배치의 주요 High** — Cua 0.36.3 미만 디버프스 명령 주입 8.8(CVE-2026-161349)·Twenty 2.38.0 미만 API 키 역할 상승 8.8(CVE-2026-161340)·Slidev 53.5.2 이하 CSRF 8.8(CVE-2026-161331)·**PaperCut SMTP 8.0.0~8.1.1 무인증 `/api/logs`로 저장된 SMTP 비밀번호 노출 8.7**(CVE-2026-161359, 8.1.2에서 수정)·getID3 1.9.29 미만 메모리 고갈 8.7·NewsBlur 권한 우회 8.7·Namingo Registrar 8.7·Langroid 8.6·2FAuth 8.6 등."
    ),
    "pocDetail": (
        "확인된 것: NVD 12-29 02:25 UTC 배치 37건 중 9.0+ 3건 — CVE-2026-161356 DRYTRIX TimeTracker 5.20.0~<5.23.0(AUTH_METHOD=saml 시 POST /login 무비밀번호 인증, 3.1 9.8/4.0 9.3, CWE-288, 수정 5.23.0), CVE-2026-161347 Unmark <2026.2(user_token 무인증 SQLi, 재설정 토큰으로 계정 탈취, 3.1 9.1/4.0 9.3, CWE-89, 수정 2026.2), CVE-2026-161355 Tunarr <2026.12.1(PUT /api/media-sources/:id URI 재바인딩으로 Plex·Jellyfin·Emby 토큰 탈취, 3.1 8.6/4.0 9.2, CWE-522, 수정 v2026.12.1) · 고위험: CVE-2026-161349 Cua 디버프스 명령 주입 8.8, CVE-2026-161340 Twenty 권한 상승 8.8, CVE-2026-161331 Slidev CSRF 8.8, CVE-2026-161359 PaperCut SMTP 저장 SMTP 비밀번호 노출 8.7(8.0.0~<8.1.2), CVE-2026-161361 getID3 8.7, CVE-2026-161354 NewsBlur 8.7, CVE-2026-161346 Namingo Registrar 8.7, CVE-2026-161362 Langroid 8.6, CVE-2026-161360 2FAuth 8.6 · 모두 VulnCheck CNA, GitHub 수정 커밋·릴리스 공개 · CISA KEV 1,870건 미등재.\n"
        "확인되지 않은 것: 공개 익스플로잇 코드·실제 악용 관측, CISA KEV 등재 여부(현재 미등재)."
    ),
    "action": (
        "① DRYTRIX TimeTracker는 5.23.0 이상으로 올리고, SAML 인증을 쓰는 인스턴스는 업데이트 전까지 `/login`의 비밀번호 없는 POST를 차단하거나 2FA를 강제한다. "
        "② Unmark는 2026.2 이상으로 올리고, 노출 기간이 길었던 인스턴스는 비밀번호 재설정 토큰과 사용자 비밀번호를 교체한다. "
        "③ Tunarr는 v2026.12.1 이상으로 올리고 Plex·Jellyfin·Emby 토큰을 재발급하며 미디어 소스 URI 변경 이력을 확인한다. "
        "④ PaperCut SMTP(별도 제품)도 8.1.2 이상으로 올리고 `/api/logs` 노출 여부와 저장된 SMTP 비밀번호를 점검한다. "
        "⑤ 8.x High 항목은 자산 대장에서 해당 제품(Cua·Twenty·Slidev·getID3·2FAuth·Langroid) 사용 여부를 확인해 패치 우선순위를 잡는다."
    ),
    "links": [
        {"label": "NVD — CVE-2026-161356 (DRYTRIX TimeTracker SAML 인증 우회, 9.8)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-161356"},
        {"label": "NVD — CVE-2026-161347 (Unmark 무인증 SQL 인젝션, 9.1)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-161347"},
        {"label": "NVD — CVE-2026-161355 (Tunarr 자격증명 노출, 8.6/9.2)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-161355"},
        {"label": "NVD — CVE-2026-161359 (PaperCut SMTP 저장 SMTP 비밀번호 노출, 8.7)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-161359"}
    ],
    "date": D
})

# 4. Kakaocloud follow-up + MSIT emergency meeting
new_items.append({
    "id": "2026-12-29-kakaocloud-breach-confirmed-mstic-emergency-cloud-security-meeting-followup",
    "category": "incident",
    "severity": "high",
    "severityLabel": "[후속·국내·클라우드] 카카오클라우드 침해 추가 확인 — 24일 20:16 관리자 계정 탈취, 이메일·사용자명·비밀번호(일부 해독)·액세스/시크릿 키 유출 정황 · 과기정통부 12-29 오후 클라우드 업계 긴급 보안점검 회의 소집",
    "pocStatus": "na",
    "pocLabel": "카카오엔터프라이즈 12-27 공지·12-29 추가 확인(연합 11:40·보안뉴스 11:10·바이라인 00:45) · 24일 오후 8시(8시16분)경 관리자 계정 탈취·내부 시스템 무단 접근 · KISA 신고 · 과기정통부 류제명 2차관 국회 과방위(12-29)에서 오후 긴급 보안점검 회의 밝힘 · 피해 규모 미공개",
    "title": "[후속·국내·클라우드] 카카오클라우드 침해 추가 확인…'24일 20:16 관리자 계정 탈취·일부 비밀번호 해독', 과기정통부 오늘 오후 클라우드 업계 긴급 보안점검",
    "summary": (
        "전일 수록한 카카오클라우드 침해에 대해 29일 카카오엔터프라이즈의 추가 확인 내용과 정부 대응이 나왔다(연합뉴스 11:40, 바이라인네트워크 00:45, 보안뉴스 11:10). 카카오엔터프라이즈는 **12월 24일 오후 8시 16분경** 외부 공격자가 비정상 접근해 **관리자 계정을 탈취**한 정황을 확인했고, 추가 분석에서 외부인이 권한 없이 **내부 시스템에 접근한 사실**도 확인했다. 지난 27일 홈페이지에 침해사고·개인정보 유출을 공지했다.\n\n"
        "**유출 정보** — 이메일 주소(아이디), 사용자명, 비밀번호다. 비밀번호는 일방향 암호화로 저장했으나 **공격자가 일부 비밀번호의 원문을 알아낸 정황**이 확인돼 해당 비밀번호를 모두 초기화했다. 고객사가 클라우드 서버·저장소 접근에 쓰는 **액세스 키(액세스키)와 시크릿 키 등 인증정보**도 유출 정황이 확인됐다(실제 고객사 데이터에 대한 추가 침해 여부는 미확인). 카카오엔터프라이즈는 공격 IP를 차단하고 침해에 이용된 계정의 비밀번호를 변경했으며, 유출 가능성이 있는 인증정보를 폐기·교체 중이다. KISA에 침해사고·개인정보 유출을 신고했고, 유출 이용자 수·피해 고객사 규모·계정 탈취 경로는 공개하지 않았다.\n\n"
        "**정부 대응** — 류제명 과학기술정보통신부 2차관은 29일 국회 과학기술정보방송통신위원회(과방위) '개인정보 유출 등 대규모 사이버 침해사고 관련 현안보고'에서 **\"오늘 오후 클라우드 관련 업계와 긴급 보안점검 회의를 할 계획\"**이라고 밝혔다. 네이버클라우드 침해로 공공기관 200여 곳이 영향을 받은 건에 대해서는 **국정원 중심**으로 대상 기관과 협의 중이라고 답했다. 류 차관은 \"7월 이후 AI를 활용한 사이버 공격이 전 세계 보안 당국자들 공통으로 다른 차원으로 전개되고 있다\"며 \"지난 18일 추가 조치를 발표했지만 아주 엄중한 상황\"이라고 말했다. 황정아 의원은 \"클라우드는 열쇠 하나로 수백 개 문이 열리는 곳\"이라며 연쇄 피해 위험을 지적했고, 류 차관은 화이트해커 활용·정보통신망법 개정 논의에 협의하겠다고 답했다.\n\n"
        "**맥락** — 한 달 사이 국내 주요 클라우드 3곳이 차례로 뚫렸다: NHN클라우드(11-29, 광주 IDC GPU 드라이버 취약점→NHN페이코 약 606만 명), 네이버클라우드(12-22, 공공기관용 NKS→고객사 200여 곳 관리자 계정 영향), 카카오클라우드(12-24)."
    ),
    "pocDetail": (
        "확인된 것: 카카오엔터프라이즈 12-27 공지·12-29 확인(연합뉴스 11:40, 파이낸셜뉴스 12:35, 보안뉴스 11:10, 바이라인네트워크 12-29 00:45) — 12-24 20:16경 비정상 접근·관리자 계정 탈취 정황, 내부 시스템 무단 접근 확인 · 유출 정보: 이메일 주소(아이디)·사용자명·비밀번호(일방향 암호화, 일부 원문 해독 정황→초기화) · 액세스키·시크릿키 등 인증정보 유출 정황 · 공격 IP 차단·계정 비밀번호 변경·인증정보 폐기/교체 · KISA 신고 · 피해 규모·고객사 수·탈취 경로 미공개 · 과기정통부 류제명 2차관, 12-29 국회 과방위에서 '오늘 오후 클라우드 업계 긴급 보안점검 회의' 밝힘(연합 11:04, 뉴시스 10:53, 뉴스1 11:01, 아주경제 10:51) · 네이버클라우드 공공기관 200여 곳은 국정원 중심 협의 · 7월 이후 AI 활용 공격 심화 진단·12-18 추가 조치 언급 · NHN(11-29)·네이버(12-22)·카카오(12-24) 한 달 새 3곳 침해.\n"
        "확인되지 않은 것: 유출 이용자 수·피해 고객사 수, 탈취된 관리자 계정이 사업자 측인지 고객사 측인지, 실제 고객사 데이터 추가 침해 여부, 오후 회의 결과·참석사."
    ),
    "action": (
        "① 카카오클라우드 이용 기관은 카카오클라우드 계정 비밀번호를 변경하고, 액세스 키·시크릿 키 등 기존 클라우드 인증정보를 폐기·재발급한다. "
        "② 접속 기록과 개인정보 조회·다운로드 이력, 승인하지 않은 계정·클라우드 자원 생성 여부를 점검한다. "
        "③ 다른 서비스와 같은 비밀번호를 쓰고 있다면 모두 변경하고, 카카오엔터프라이즈·클라우드 사칭 피싱에 주의한다. "
        "④ 클라우드 자격증명은 최소 권한·주기적 회전·IP 제한·다중인증을 적용하고, S3 등 저장소 키 노출 시 데이터 열람 로그까지 확인한다. "
        "⑤ 과기정통부 긴급 보안점검 회의 결과가 공개되면 국내 클라우드 사업자 이용 기관의 추가 조치를 확인한다."
    ),
    "links": [
        {"label": "연합뉴스 — 카카오클라우드도 해킹에 뚫렸다…개인·접속인증 정보 유출 (12-29 11:40)", "url": "https://www.yna.co.kr/view/AKR20261229086500017"},
        {"label": "연합뉴스 — 과기정통부, 오늘 클라우드 업계 긴급 소집…보안 위협 점검 (12-29 11:04)", "url": "https://www.yna.co.kr/view/AKR20261229073300017"},
        {"label": "뉴시스 — 잇단 'K클라우드 해킹'에…과기정통부, 오늘 오후 업계 긴급회의 소집 (12-29 10:53)", "url": "https://www.newsis.com/view/NISX20261229_0003927293"},
        {"label": "바이라인네트워크 — 카카오클라우드도 해킹, 개인정보에 접속 인증키까지 유출 정황 (12-29 00:45)", "url": "https://byline.network/2026/12/29-585/"}
    ],
    "date": D
})

# 5. Matrixcloud / Ottogi follow-up
new_items.append({
    "id": "2026-12-29-ottogi-matrixcloud-callcenter-breach-1621-followup",
    "category": "incident",
    "severity": "medium",
    "severityLabel": "[후속·국내·공급망] 매트릭스클라우드 콜센터 해킹 여파 확산 — 오뚜기·오뚜기라면 1,621건 유출(동원F&B 5,168건과 같은 시각·같은 경로), 합계 6,789건 · 통화 날짜·전화번호·통화 식별번호 3개 항목",
    "pocStatus": "na",
    "pocLabel": "오뚜기 12-29 공지(연합 11:39, 뉴시스 11:44, tv조선 11:22, 보안뉴스 10:13) · 매트릭스클라우드 서버 12-25 오전 11:36경 외부 침입 · 웹 프로그램 취약점 악용·음성콜백 녹음 파일 이름 목록/STT 처리 기록 조회 · 오뚜기 1,023건·오뚜기라면 598건 · KISA 신고",
    "title": "[후속·국내·공급망] 매트릭스클라우드 콜센터 해킹 여파 확산…오뚜기·오뚜기라면 1,621건 유출, 동원F&B와 합계 6,789건",
    "summary": (
        "콜센터 솔루션 운영사 **매트릭스클라우드** 서버 해킹의 여파가 이어지고 있다. 오뚜기는 **12월 29일** 콜센터 솔루션 운영업체 매트릭스클라우드 서버에 외부 침입이 발생해 고객 개인정보 **1,621건**(오뚜기 1,023건·오뚜기라면 598건)이 유출됐다고 밝혔다(연합뉴스 11:39, 뉴시스 11:44). 전날 공지한 동원F&B(**5,168건**)와 사고 시각이 같은 **12월 25일 오전 11시 36분경**이다. 두 회사 합계 **6,789건**이다.\n\n"
        "**유출 경로·항목** — 공격자는 25일 오전 서버의 **웹 프로그램 취약점**을 이용해 침입해 음성콜백 녹음 파일의 이름 목록(STT 처리 기록)을 가져갔고, 파일 이름에 전화번호가 포함돼 있었다(보안뉴스 10:13). 유출 항목은 **전화번호, 통화 식별번호, 통화 날짜** 3개다. 고객 이름·주소·상담 내용·통화 녹음 음성은 유출되지 않았다.\n\n"
        "**조치** — 매트릭스클라우드는 침입 경로를 차단하고 취약점을 수정했으며 내부 데이터베이스 접속 비밀번호를 변경했다. 오뚜기·오뚜기라면·매트릭스클라우드는 모두 KISA에 신고했고, 오뚜기는 유출 대상 고객에게 문자메시지로 개별 통지하며 추가 유출 여부를 확인 중이다. 스미싱·사칭 전화 등 2차 피해에 주의하라고 당부했다."
    ),
    "pocDetail": (
        "확인된 것: 오뚜기 12-29 공지·연합뉴스 11:39·뉴시스 11:44·tv조선 11:22·Aju Press 11:32·보안뉴스 10:13 · 매트릭스클라우드 서버 침입 12-25 11:36경(동원F&B와 동일 시각) · 웹 프로그램 취약점 악용, 음성콜백 녹음 파일 이름 목록(STT 처리 기록) 조회 · 유출 항목 전화번호·통화 식별번호·통화 날짜 · 이름·주소·상담 내용·녹음 음성 미유출 · 오뚜기 1,023건 + 오뚜기라면 598건 = 1,621건(동원F&B 5,168건과 합계 6,789건) · 침입 경로 차단·취약점 수정·DB 비밀번호 변경 · 3사 KISA 신고 · 개별 통지·스미싱 주의.\n"
        "확인되지 않은 것: 매트릭스클라우드의 다른 고객사 피해 규모(전체 피해 고객사 수), 공격자·유출 데이터의 악용 여부, 취약점 상세(CVE)."
    ),
    "action": (
        "① 콜센터·상담을 위탁한 기관은 위탁사 서버의 STT·녹음 파일 접근 통제, 파일 이름에 전화번호가 남지 않도록 하는 마스킹, 위탁사 계정 최소 권한·다중인증을 점검한다. "
        "② 전화번호·통화 날짜를 인용한 사칭 전화·문자(스미싱)에 주의하고, 상담 내용·녹음은 유출되지 않았음을 안내한다. "
        "③ 매트릭스클라우드 고객사는 위탁사 침해 시 이용자 통지·KISA 신고 의무 이행과 피해 범위 확인서를 요구한다. "
        "④ 콜센터 위탁 계약에서 침해 통지 시한·재발 방지 점검·보험 책임을 확인한다."
    ),
    "links": [
        {"label": "연합뉴스 — 오뚜기 고객 개인정보 1천621건 유출…콜센터 협력사 서버 해킹 (12-29 11:39)", "url": "https://www.yna.co.kr/view/AKR20261229088200030"},
        {"label": "뉴시스 — 오뚜기, 콜센터 운영업체 서버 외부 침입…개인정보 1621건 유출 (12-29 11:44)", "url": "https://www.newsis.com/view/NISX20261229_0003927411"},
        {"label": "TV조선 — 오뚜기도 개인정보 유출…외주 콜센터 서버 해킹에 1621건 털려 (12-29 11:22)", "url": "https://news.tvchosun.com/site/data/html_dir/2026/12/29/2026122990135.html"}
    ],
    "date": D
})

# 6. GS25 / Getsmart GSClass
new_items.append({
    "id": "2026-12-29-gs25-getsmart-gsclass-breach-store-owners-info",
    "category": "incident",
    "severity": "medium",
    "severityLabel": "[국내·유통] GS25 가맹점주 정보 유출 — 교육 플랫폼 운영사 겟스마트 'GS클래스' 해킹, 고객사 100여 곳 공용 LMS · 12-6 클라우드 접근 키 유출이 원인 · 12-13~14 약 11시간 관리자 사이트 무단 접속",
    "pocStatus": "na",
    "pocLabel": "겟스마트 12-16 공지·12-17 개별 통지(매일경제·뉴스핌 12-28, 뉴스투데이·보안뉴스 12-29) · 12-13 23:17~12-14 10:11 관리자 사이트 무단 접속·회원 정보 다운로드 · 12-6 외부 클라우드 관리 서비스 사고로 접근 키 유출 · 12-15 개보위·KISA 신고 · 피해 규모 미공개",
    "title": "[국내·유통] GS25 가맹점주 정보 유출…교육 플랫폼 운영사 겟스마트 'GS클래스' 해킹, 고객사 100여 곳 이용",
    "summary": (
        "GS리테일이 운영하는 편의점 **GS25 가맹점주**들의 개인정보 일부가 유출됐다. 점주 대상 온라인 교육 플랫폼 **'GS클래스'** 운영사 **겟스마트** 서버가 해킹을 당한 데 따른 공급망 사고다(매일경제·뉴스핌 12-28, 뉴스투데이·보안뉴스 12-29 10:05).\n\n"
        "**사고 경위** — 외부 공격자가 **12월 13일 오후 11시 17분~12월 14일 오전 10시 11분** 약 11시간 동안 교육 플랫폼 관리자 사이트에 무단 접속해 회원 정보를 내려받았다. 원인은 겟스마트가 이용하던 **외부 클라우드 관리 서비스에서 12월 6일 보안 사고로 유출된 접근 키**가 이번 공격에 악용된 것으로 파악됐다. 겟스마트는 14일 오후 4시 사고를 인지해 경로를 차단하고, 15일 개인정보보호위원회·KISA에 신고했으며 17일 피해 회원에게 유출 사실을 알렸다.\n\n"
        "**유출 항목** — 아이디·이름·휴대전화번호·이메일·생년월일, 사번·소속 회사·부서·직급·재직 상태, 수강 신청 내역·시험 결과·학습 기록·1대1 문의 내용 등이고 일부 회원은 암호화된 비밀번호 값도 유출됐다. 주민등록번호·계좌번호·카드번호·주소는 유출되지 않았다고 겟스마트는 밝혔다.\n\n"
        "**범위** — 겟스마트는 GS리테일을 포함해 **100여 개 기업**이 이용하는 기업용 LMS다. GS리테일은 \"GS25는 해당 플랫폼 이용 100여 개 업체 중 하나\"라며 겟스마트와 **계약 해지 절차를 검토 중**이라고 밝혔다. 전체 피해 규모와 GS25 점주 피해 인원은 공개되지 않았다. GS리테일은 지난해 GS샵·GS25 개인정보 유출(약 166만 명)로 지난 8월 과징금 128억 3,600만 원을 부과받은 바 있다. 전날 수록한 CU스쿨(위탁사 위솝) 4만 8,469명 유출과 함께 편의점 교육·점포 관리 플랫폼 해킹이 잇따르고 있다."
    ),
    "pocDetail": (
        "확인된 것: 매일경제 12-28·뉴스핌 12-28 18:10·뉴스투데이 12-29 11:00·보안뉴스 12-29 10:05 · 겟스마트 GS클래스, 12-13 23:17~12-14 10:11 관리자 사이트 무단 접속·회원 정보 다운로드 · 원인은 12-6 외부 클라우드 관리 서비스 사고로 유출된 클라우드 접근 키 · 12-14 16시 인지, 12-15 개보위·KISA 신고, 12-16 공지·12-17 개별 통지 · 유출 항목(아이디·이름·휴대전화번호·이메일·생년월일, 사번·회사·부서·직급·재직 상태, 수강 내역·시험 점수·학습 기록·1:1 문의, 일부 암호화 비밀번호) · 주민등록번호·계좌번호·카드번호·주소 미유출 · 고객사 100여 곳(GS리테일 포함)·GS25 점포 1.8만여 곳 · GS리테일 계약 해지 절차 검토 · 전체 피해 규모 미공개.\n"
        "확인되지 않은 것: 전체 피해 회원 수·GS25 점주 피해 인원, 유출에 악용된 클라우드 관리 서비스 업체명, 관리자 사이트 취약점 상세."
    ),
    "action": (
        "① GS25 점주와 겟스마트를 쓰는 기업 임직원은 같은 비밀번호를 쓰는 다른 서비스의 비밀번호를 변경하고, 사번·부서·수강 내역을 인용한 사칭 메일·문자에 주의한다. "
        "② 기업은 외부 LMS·교육 플랫폼 위탁 시 위탁사가 쓰는 클라우드 관리 서비스의 접근 키 보관·회전·다중인증·최소 권한을 확인한다. "
        "③ GS리테일 등 발주사는 수탁사 침해 시 이용자 통지·감독 책임과 계약 해지·손해배상 조항을 점검한다. "
        "④ 위탁 운영사 계정의 관리자 사이트 접근 IP 제한·이상 행위 탐지·대량 다운로드 차단을 적용한다."
    ),
    "links": [
        {"label": "매일경제 — [단독] 고객정보 털려 128억 과징금 맞았는데…GS25, 이번엔 점주 정보 샜다 (12-28)", "url": "https://www.mk.co.kr/news/business/12244213"},
        {"label": "뉴스핌 — GS25 이용 교육 플랫폼 운영사 해킹...점주 정보 일부 유출 (12-28 18:10)", "url": "https://www.newspim.com/news/view/20261228001097"},
        {"label": "뉴스투데이 — GS25 점주 정보 유출...기업 교육 플랫폼 잇단 해킹 (12-29 11:00)", "url": "https://www.news2day.co.kr/article/20261229500141"}
    ],
    "date": D
})

# 7. KISA MongoDB Ops Manager advisory
new_items.append({
    "id": "2026-12-29-kisa-mongodb-ops-manager-cve-2026-155101-advisory",
    "category": "vuln",
    "severity": "high",
    "severityLabel": "[국내·권고] KISA 보호나라, MongoDB Ops Manager CVE-2026-155101 긴급 업데이트 권고(12-29) — 대소문자만 다른 '쌍둥이' 계정 등록으로 Global Owner 비밀번호 재설정 가능 · CVSS 4.0 9.3 / 3.1 9.8 · 공개 PoC 있음 · KEV 미등재",
    "pocStatus": "poc",
    "pocLabel": "KISA 보호나라 'MongoDB 제품 보안 업데이트 권고'(2026-12-29 게시, 제2706호) · CVE-2026-155101(CWE-178, CVSS 4.0 9.3 / 3.1 9.8) · NVD 게시 12-22 · 영향 8.0.0~8.0.28·9.0.0~9.0.2 → 8.0.29·9.0.3 · 공개 PoC 게시(THN 12-24 업데이트) · 실제 악용 보고 없음 · CISA KEV 미등재",
    "title": "[국내·권고] KISA 보호나라, MongoDB Ops Manager CVE-2026-155101 긴급 업데이트 권고…'대소문자 쌍둥이' 계정으로 Global Owner 비밀번호 재설정",
    "summary": (
        "KISA 보호나라&KrCERT/CC가 **12월 29일** 'MongoDB 제품 보안 업데이트 권고'(게시물 제2706호)를 올려 **MongoDB Ops Manager**의 **CVE-2026-155101**에 대한 업데이트를 권고했다.\n\n"
        "**취약점** — Ops Manager의 비밀번호 재설정 기능에서 대소문자 유니코드 문자를 처리하는 방식이 달라 생기는 **대소문자 구분 부적절(CWE-178)** 결함이다. MongoDB는 \"**case-fold twin(대소문자만 다른 쌍둥이)의 재설정 토큰이 Global Owner의 비밀번호를 설정한다**\"고 요약했다. 사용자 **자가 등록(self-registration)이 켜진 설치(기본값)** 에서 무인증 공격자가 대상 계정 이름과 대소문자만 다른 계정을 등록해 그 재설정 토큰으로 다른 로컬 계정, 나아가 **Global Owner**의 비밀번호를 덮어쓴다. Ops Manager 콘솔의 모든 조직·프로젝트 데이터를 읽고 바꾸며 원 소유자의 접근을 차단할 수 있다. CVSS는 벤더 기준 **4.0 9.3 / 3.1 9.8**(Critical)이다.\n\n"
        "**영향·해결 버전** — Ops Manager **9.0.0 이상 9.0.3 미만 → 9.0.3 이상**, **8.0.0 이상 8.0.29 미만 → 8.0.29 이상**. MongoDB가 12월 22일 자사 보안 프로그램에서 발견해 공개했고, NVD에는 12-22 게시됐으며, 이후 **공개 PoC 코드가 게시**됐다(THN 12-24 업데이트). 실제 악용은 보고되지 않았고 CISA KEV에도 없다. KISA는 영향 버전 사용자에게 업데이트 수행을 권고하며 NVD·KEV 확인 기준을 제시했다.\n\n"
        "**완화·점검** — 즉시 패치가 어려우면 `mms.user.invitationOnly=true`로 자가 등록을 끄고(초대 전용이 공격을 완전히 막는지는 벤더가 밝히지 않아 수정판 대체는 아님), 콘솔 접근을 VPN·내부망으로 제한하며, 감사 로그에서 관리자와 유사한 유니코드 표기의 신규 계정 등록과 예상치 못한 비밀번호 재설정(`PASSWORD_RESET_EMAIL_SENT_AUDIT`·`PASSWORD_RESET_AUDIT`·`PASSWORD_UPDATED_AUDIT`)을 점검해야 한다."
    ),
    "pocDetail": (
        "확인된 것: KISA 보호나라 'MongoDB 제품 보안 업데이트 권고'(2026-12-29 게시·디지털위협대응본부 취약점관리센터) · CVE-2026-155101 Ops Manager Improper Handling of Case Sensitivity(CWE-178), CVSS 4.0 9.3 / 3.1 9.8 · 영향 9.0.0~9.0.3 미만·8.0.0~8.0.29 미만, 해결 9.0.3·8.0.29 이상 · 자가 등록이 기본 활성인 설치에서 case-fold twin 계정의 재설정 토큰으로 다른 로컬 계정·Global Owner 비밀번호 설정 · 콘솔 전체 관리 권한·데이터 열람·변경 · NVD 게시 12-22 · 공개 PoC 게시(THN 12-24 업데이트) · 실제 악용 보고 없음 · CISA KEV 미등재 · 완화 mms.user.invitationOnly=true·접근 제한·감사 로그 점검.\n"
        "확인되지 않은 것: 실제 악용 사례, 공개 PoC의 동작 검증, 초대 전용 설정의 완전 차단 여부, 국내 Ops Manager 설치·노출 현황."
    ),
    "action": (
        "① MongoDB Ops Manager 운영 기관은 9.0.3 이상(9.x)·8.0.29 이상(8.x)으로 즉시 업데이트하고 실행 버전을 재확인한다. "
        "② 즉시 패치가 어려우면 `mms.user.invitationOnly=true`로 자가 등록을 끄고 콘솔을 VPN·내부망으로 제한한다. "
        "③ 감사 로그에서 관리자 이름과 대소문자·유니코드만 다른 신규 계정, 예상치 못한 비밀번호 재설정 이벤트와 로그인 기록을 점검하고 Global Owner 비밀번호를 교체한다. "
        "④ 인터넷에 노출된 Ops Manager 콘솔이 있는지 자산 검색으로 확인한다."
    ),
    "links": [
        {"label": "KISA 보호나라 — MongoDB 제품 보안 업데이트 권고 (2026-12-29)", "url": "https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205023&nttId=73346"},
        {"label": "NVD — CVE-2026-155101 (MongoDB Ops Manager 인증 우회, 9.3/9.8)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-155101"},
        {"label": "The Hacker News — Critical MongoDB Ops Manager Flaw Lets Unauthenticated Attackers Reset Admin Passwords (12-23, 12-24 업데이트)", "url": "https://thehackernews.com/2026/12/critical-mongodb-ops-manager-flaw-lets.html"}
    ],
    "date": D
})

# 8. Canadian Blood Services
new_items.append({
    "id": "2026-12-29-canadian-blood-services-cybersecurity-incident-booking-offline-walk-in-appeal",
    "category": "global",
    "severity": "high",
    "severityLabel": "[해외·보건] 캐나다 혈액원(Canadian Blood Services), 사이버 사고로 예약 시스템 오프라인…성탄 연휴 헌혈자 '워크인' 긴급 호소 · 12-21 사고, 개인 건강정보 유출 증거 없음",
    "pocStatus": "na",
    "pocLabel": "Canadian Blood Services 12-28(현지) 발표·CBC·Global News·Canadian Press 12-28 · 12-21 네트워크 무단 접근 연계 기술 문제, 예약·계획 시스템 오프라인 · 헌혈센터·이동 헌혈 정상, 워크인 긴급 호소 · 개인 건강정보 유출·오용 증거 없음 · 당국 통보·전문가 지원",
    "title": "[해외·보건] 캐나다 혈액원, 사이버 사고로 예약 시스템 오프라인…성탄 연휴 헌혈자 '워크인' 긴급 호소",
    "summary": (
        "캐나다의 혈액 공급 기관 **Canadian Blood Services(CBS)** 가 **12월 21일** 사이버 사고로 예약·계획 시스템을 오프라인으로 내렸고, **12월 28일(현지)** 성탄 연휴 헌혈 부족을 우려해 **워크인 헌혈자**를 긴급 호소했다(CBC·Global News·Canadian Press 12-28).\n\n"
        "**경위** — CBS는 네트워크 무단 접근과 연계된 기술 문제를 12월 21일 확인하고 일부 시스템 접근을 차단했으며, **예약 시스템은 12월 28일에도 오프라인**이다. 헌혈센터와 이동 헌혈은 정상 운영 중이고 기존 예약자는 예약대로 방문하면 된다. CBS는 \"예약 시스템이 없어 인력·재고·채혈 계획에 필요한 가시성을 잃었다\"며 \"연휴 시즌은 원래 헌혈이 가장 어려운 시기인데 사고가 최악의 시점에 났다\"고 밝혔다(CEO Graham Sher).\n\n"
        "**영향** — 현재 병원은 필요한 혈액제품을 보유하고 있으나, 채혈 차질이 이어지면 **국가 혈액 재고**에 압박이 올 수 있다고 경고했다. 모든 혈액형이 필요하지만 특히 **O-형(응급 시 사용)** 이 중요하다. CBS는 지금까지 **개인 건강정보가 침해됐거나 정보가 오용됐다는 증거는 없다**고 밝혔다. 당국에 통보했고 사이버 전문가와 복구 작업 중이며, 헌혈센터·운영시간 안내용 임시 웹페이지를 열었다. CBS는 퀘벡을 제외한 모든 주·준주에 혈액제품을 공급한다."
    ),
    "pocDetail": (
        "확인된 것: Canadian Blood Services 12-28(현지) 발표·CBC 12-28·Global News 12-28·Canadian Press/CityNews 12-28·CBC 12-23 · 12-21 네트워크 무단 접근 연계 기술 문제, 일부 시스템(예약·계획) 오프라인, 12-28에도 예약 불가 · 헌혈센터·이동 헌혈 운영, 기존 예약 유지, 워크인 긴급 호소 · CEO Graham Sher · 병원 재고는 현재 충분, 지속 시 국가 재고 압박 · O-형 특히 중요 · 개인 건강정보 침해·오용 증거 없음 · 당국 통보·전문가 투입.\n"
        "확인되지 않은 것: 사고 원인·공격자·랜섬웨어 여부, 시스템 복구 시점, 영향받은 시스템 전체 범위, 예약 데이터 유출 여부."
    ),
    "action": (
        "① 캐나다에 거주·체류하는 임직원·가족은 CBS를 사칭한 예약·기부 요청 연락에 주의하고, 예약은 CBS 공식 임시 페이지·전화로 확인한다. "
        "② 의료·보건 기관은 예약·채혈 계획 시스템이 멈출 때를 대비해 수기 접수·전화 예약·재고 파악 절차와 복구 우선순위를 점검한다. "
        "③ 핵심 공급망 기관은 네트워크 세분화와 오프라인 백업으로 운영 지속성을 확보하고, 사고 중에도 대국민 대체 채널을 즉시 열 수 있게 준비한다."
    ),
    "links": [
        {"label": "CBC News — Canadian Blood Services issues urgent call for walk-in donors after cybersecurity incident (12-28)", "url": "https://www.cbc.ca/news/canada/nova-scotia/canadian-blood-services-walk-in-donors-cybersecurity-9.7475905"},
        {"label": "Global News — Canadian Blood Services urges walk-ins amid cyberattack online bookings outage (12-28)", "url": "https://globalnews.ca/news/12208438/canadian-blood-services-walk-in-donors-needed-cybersecurity-incident/"},
        {"label": "CityNews (The Canadian Press) — Canadian Blood Services makes urgent appeal for donors amid cybersecurity incident (12-28)", "url": "https://toronto.citynews.ca/2026/12/28/canadian-blood-services-makes-urgent-appeal-for-donors-amid-cybersecurity-incident/"}
    ],
    "date": D
})

# 9. Booster KiwiSaver NZ breach
new_items.append({
    "id": "2026-12-29-booster-kiwisaver-new-zealand-breach-ird-numbers",
    "category": "global",
    "severity": "high",
    "severityLabel": "[해외·금융] 뉴질랜드 KiwiSaver 'Booster' 침해 — 회원 이름·주소·IRD 번호·PIR·회원번호·과거 잔액 노출 가능, 20만 회원 중 피해 규모 미공개 · 12-27 발견, 로그인 정보·자금 미접근",
    "pocStatus": "na",
    "pocLabel": "Booster 공지(12-28, 12-29 14:15 NZDT 갱신) · 12-27 침해 발견, 시스템 무단 접근으로 과거 고객 정보 열람 · 이름·주소·IRD 번호·PIR·회원번호·과거 잔액 · 로그인 정보·자금 미접근 · 개인정보위원회 등 통보 · 회원 20만 명 이상 · 12-29 일부 서비스 오프라인",
    "title": "[해외·금융] 뉴질랜드 KiwiSaver 'Booster' 침해…회원 이름·주소·IRD 번호·과거 잔액 노출, 피해 규모 미공개",
    "summary": (
        "뉴질랜드의 KiwiSaver·연금 운용사 **Booster**가 **12월 27일** 시스템 무단 접근으로 일부 고객의 과거 정보가 노출됐다고 밝혔다(12-28 공지·개별 통지, 12-29 14:15 NZDT 갱신). Booster는 정부가 지정한 **디폴트 KiwiSaver 제공사**로 회원이 **20만 명 이상**이다.\n\n"
        "**노출 가능 정보** — 이름과 주소, **IRD 번호(뉴질랜드 세금번호)와 투자세율(PIR)**, 회원번호, **과거 KiwiSaver·연금 잔액**이다. Booster는 개별 고객 계정에 대한 로그인이 아니었고 **로그인 정보와 고객 자금은 접근되지 않았다**고 밝혔다. 피해 고객 수·침입 경로·접근 기간·유출 데이터의 게시 여부는 공개되지 않았고, 아직 오용 증거는 없으나 배제할 수 없다고 했다.\n\n"
        "**조치·현황** — Booster는 무단 접근을 차단하고 영향을 받은 고객에게 직접 통지했으며, 뉴질랜드 개인정보위원회와 관계기관에 통보했다. 추가 보안 작업으로 **12월 29일 일부 서비스가 오프라인** 상태다. IRD 번호와 잔액은 이름·주소와 결합되면 사칭·신용 사기·정교한 피싱에 쓰일 수 있고, Booster를 사칭한 메시지가 실제 정보를 인용할 수 있다고 경고했다. Booster는 올해 5월에도 다른 곳에서 유출된 비밀번호로 약 1,387개 계정에 무단 로그인된 사고가 있었다."
    ),
    "pocDetail": (
        "확인된 것: Booster 공지 'Our data security incident: what happened and what you can do'(12-28, 12-29 14:15 NZDT 갱신) · 12-27 침해 발견, 시스템 무단 접근으로 과거 고객 정보 열람 · 이름·주소·IRD 번호·PIR·회원번호·과거 KiwiSaver/연금 잔액 · 개별 계정 로그인·로그인 정보·고객 자금 미접근 · 영향 고객 직접 통지 · 개인정보위원회 등 통보 · 회원 20만 명 이상·디폴트 제공사 · 12-29 일부 서비스 오프라인 · 오용 증거 없음(배제 불가) · 5월 약 1,387개 계정 무단 로그인 사고 전력 · 1News 12-28·Gizmo Times 12-29.\n"
        "확인되지 않은 것: 피해 고객 수, 침입 경로·접근 기간, 데이터 유출·게시 여부, 5월 사고와의 연관성, 공격자 신원."
    ),
    "action": (
        "① Booster 고객은 IRD 번호·잔액을 인용한 이메일·문자·전화를 Booster 공식 번호(0800 336 338)나 웹사이트에서 직접 확인하고 링크를 누르지 않는다. "
        "② IRD 번호 오용이 의심되면 Inland Revenue에 확인하고, 신용 기록 동결(IDCARE 안내)을 검토하며, mybooster 2단계 인증을 켠다. "
        "③ 금융·연금 기관은 과거 고객 데이터의 보관 범위를 줄이고, IRD 번호 등 식별자 조회에 다중인증·이상 조회 탐지를 적용한다."
    ),
    "links": [
        {"label": "Booster — Our data security incident: what happened and what you can do (12-28, 12-29 갱신)", "url": "https://www.booster.co.nz/blog/our-data-security-incident-what-happened-and-what-you-can-do"},
        {"label": "1News — KiwiSaver provider Booster hit by cyber attack (12-28)", "url": "https://www.1news.co.nz/2026/12/28/kiwisaver-provider-booster-hit-by-cyber-attack/"},
        {"label": "CyberSIXT — Booster data breach: KiwiSaver customers' records accessed (12-28)", "url": "https://cybersixt.com/originals/booster-kiwisaver-data-breach"}
    ],
    "date": D
})

with open(BASE, "r", encoding="utf-8") as f:
    data = json.load(f)

existing_ids = {x["id"] for x in data}
for it in new_items:
    assert it["id"] not in existing_ids, it["id"]
    assert it["links"] and all(l.get("url", "").startswith("http") for l in it["links"]), it["id"]
    data.append(it)

with open(BASE, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("total", len(data))
