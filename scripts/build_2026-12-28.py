# -*- coding: utf-8 -*-
"""2026-12-28 모닝 스캔 — data/2026-12-28.json 신규 작성 및 index.json 맨 앞에 날짜 추가."""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")

DATE = "2026-12-28"

NEW_ITEMS = [
    # 1. NVD 크리티컬 14건
    {
        "id": "2026-12-28-nvd-critical-14-dlink-linksys-hestiacp-easypanel-opencoop-sadfile-brook-web-omxremote-agent-orchestrator-golife-nasa-cryptolib",
        "category": "vuln",
        "severity": "critical",
        "severityLabel": "[NVD] 크리티컬 14건(12-27 22:18~12-28 06:18 KST 등재, 176건 중 CVSS 9.0+) · D-Link DCS-6501LH·Linksys E5600 10.0 · Easypanel 4건·HestiaCP 9.9 · SadFile·brook-web 9.8 · OpenCOOP MCP 인증 누락 9.3 · NASA CryptoLib 9.1 · 대부분 공개 PoC·익스플로잇 공개",
        "pocStatus": "poc",
        "pocLabel": "NVD 2026-12-27 13:18~21:18 UTC(12-27 22:18~12-28 06:18 KST) 7개 배치 176건 중 CVSS 9.0+ 14건 · VulDB·VulnCheck 권고에 공개 PoC·익스플로잇 명시(개별 GitHub 저장소·PDF) · 실제 악용·CISA KEV 등재 보고 없음(CISA KEV 2026.12.23 카탈로그)",
        "title": "[NVD] 크리티컬 14건…D-Link·Linksys 10.0, Easypanel 4건·HestiaCP 9.9, SadFile·brook-web 9.8, OpenCOOP MCP 인증 누락 9.3",
        "summary": "NVD가 12월 27일 13시 18분~21시 18분 UTC(12월 27일 22시 18분~12월 28일 06시 18분 KST) 사이 7차례 배치로 176건의 CVE를 공개했고, 이 중 CVSS 9.0 이상 크리티컬은 14건이다. 대부분 공개 PoC·익스플로잇이 함께 공개됐다.\n\n**CVSS 10.0 크리티컬 2건** — ① **D-Link DCS-6501LH 3.03.02**(CVE-2026-160176): aoni_ipc 컴포넌트의 `mydlink_set_hostname`에서 OS 명령 주입. 원격에서 공격 가능하며 공개 익스플로잇이 있다. ② **Linksys E5600 1.1.0.26**(CVE-2026-160180): mod_session 컴포넌트의 부적절한 인증으로 원격 우회가 가능하다. 두 제품 모두 펌웨어 업데이트나 인터넷 직접 노출 차단이 필요하다.\n\n**CVSS 9.9 크리티컬 5건** — ③ **HestiaCP ≤1.10.5**(CVE-2026-160185): `/bin/v-change-web-domain-ftp-path`의 ftp_path 인자 OS 명령 주입, 1.10.6에서 수정(GHSA-jhgf-cvhh-vr4x). ④~⑦ **Easypanel 4건**(CVE-2026-160307·160308·160309·160310, 2.30.0~2.32.0): `/ws/containerShell` 인증 누락, tRPC `projects.getDockerContainers` 인증 누락, `/ws/serviceLogs`의 composeInternalService OS 명령 주입, `/api/upload-code` serviceName 경로 순회. 개발사에 사전 통보했지만 응답이 없었고 공개 PoC PDF가 게시됐다.\n\n**CVSS 9.8·9.6·9.3·9.1** — ⑧ **SadFile ≤2.0**(CVE-2026-160551, 9.8): `islogin()`이 리다이렉트 후에도 실행을 이어가 인증을 우회, `function/api.php`·`postshare.php`로 저장소 키 조회·관리자 비밀번호 변경·공유 생성이 가능하다. ⑨ **brook-web ≤1.1**(CVE-2026-160555, 9.8): `/api/addport` AddPort 리소스의 username·password에 셸 메타문자를 넣어 `os.system()`으로 명령을 실행한다. ⑩ **OrchestratorInc agent-orchestrator ≤0.14.5**(CVE-2026-160196, 9.6): Terminal Mux WebSocket `terminalMuxHandler` 인증 누락, 0.14.6에서 수정. ⑪ **GoYourLife GOLiFE CARE X 2.02.05**(CVE-2026-160242, 9.6): BLE 펌웨어 명령 핸들러의 범위 밖 쓰기(로컬 네트워크 공격, 단종 제품). ⑫ **OpenCOOP opencode-plugin <1.15.0**(CVE-2026-160567, 9.3): host 모드에서 `/mcp`·`/sse`·`/messages` MCP 도구 호출에 인증이 없어 `read_file`·`write_file`로 작업공간 파일을 읽고 덮어쓰거나 `/ui/api`로 설정·팀 초대를 만들 수 있다(1.15.0 수정, GHSA-8627-5r8q-pp5p). ⑬ **omxremote ≤0.2.0**(CVE-2026-160556, 9.1): `httpRemoveFile()` 경로 순회로 미디어 디렉터리 밖 파일·디렉터리를 삭제한다. ⑭ **NASA CryptoLib ≤1.5.2**(CVE-2026-160579, 9.1): `Crypto_increment()`가 넘친 SA IV 카운터를 0으로 되돌려 AES-GCM nonce가 재사용된다(약 2^32 프레임 후 평문 관계 복원·인증 프레임 위조 가능).\n\n이 14건 모두 CISA KEV에는 없고 실제 악용 보도도 확인되지 않았다. CISA KEV 카탈로그는 2026.12.23판 그대로이며, VulnCheck KEV에는 12-26 Evidian Web Access Manager 계정 탈취(CVE-2026-146670, 9.8) 등이 추가돼 있다.",
        "pocDetail": "확인된 것: NVD 12-27 13:18·14:19·15:18·17:18·18:19·20:19·21:18 UTC 배치 176건 중 CVSS 9.0+ 14건, 각 CVE의 설명에 '공개 익스플로잇·PoC 공개' 명시(VulDB 465490·465495·465500·465508·465531·465578~465581, VulnCheck 권고 5건, GitHub 공개 저장소, HestiaCP GHSA-jhgf-cvhh-vr4x·OpenCOOP GHSA-8627-5r8q-pp5p). CISA KEV 신규 없음(카탈로그 2026.12.23).\n확인되지 않은 것: 실제 악용 사례, CISA KEV 등재, 각 제품의 패치 적용·현장 노출 규모(Easypanel·D-Link·Linksys·GOLiFE·SadFile·brook-web·omxremote는 수정판 미확인).",
        "action": "① 인터넷에 노출된 D-Link DCS-6501LH·Linksys E5600 공유기·카메라는 최신 펌웨어를 확인하고, 없으면 외부 접속을 차단한다. ② HestiaCP는 1.10.6, agent-orchestrator는 0.14.6, OpenCOOP opencode-plugin은 1.15.0으로 즉시 올린다. ③ Easypanel·SadFile·brook-web·omxremote·GOLiFE CARE X처럼 수정판이 확인되지 않은 제품은 인터넷 노출을 끊거나 사용을 중지한다. ④ NASA CryptoLib 사용자는 IV 카운터 롤오버·세션 재사용 여부를 점검하고 1.5.3 이상 배포 여부를 추적한다.",
        "links": [
            {"label": "NVD — CVE-2026-160176 D-Link DCS-6501LH OS 명령 주입 (10.0)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160176"},
            {"label": "NVD — CVE-2026-160180 Linksys E5600 부적절한 인증 (10.0)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160180"},
            {"label": "NVD — CVE-2026-160185 HestiaCP OS 명령 주입 (9.9, 1.10.6 수정)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160185"},
            {"label": "NVD — CVE-2026-160307 Easypanel containerShell 인증 누락 (9.9)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160307"},
            {"label": "NVD — CVE-2026-160567 OpenCOOP MCP 인증 누락 (9.3, 1.15.0 수정)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160567"},
            {"label": "NVD — CVE-2026-160551 SadFile 인증 우회 (9.8)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160551"},
            {"label": "NVD — CVE-2026-160579 NASA CryptoLib AES-GCM nonce 재사용 (9.1)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160579"},
        ],
    },
    # 2. LG CNS 기술지원 시스템
    {
        "id": "2026-12-28-lg-cns-tech-support-six-services-breach-chatgpt-enterprise-factova-devon",
        "category": "incident",
        "severity": "high",
        "severityLabel": "[국내·공급망] LG CNS 기술지원 문의응대 시스템 비인가 접근(12-19경) → 팩토바·데브온·라이프케어·EAP·DAP-MLDL·챗GPT 엔터프라이즈 6개 서비스군 이용자 사번·이름 유출 가능 · 투썸플레이스 G-CSS 사고와 같은 날 확인(연관성 미확인) · 피해 기업·규모 미공개",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-28 06:04(LG CNS 공식 홈페이지 안내문 확인) · 12-19경 비인가 접근·일부 개인정보 유출 또는 유출 가능성 확인 · 비인가 경로 차단·로그 분석 중 · KISA 신고",
        "title": "[국내·공급망] LG CNS 기술지원 시스템도 뚫렸다…챗GPT 엔터프라이즈·팩토바 등 6개 서비스군 사번·이름 유출 가능",
        "summary": "**LG CNS**가 기업용 AI·스마트팩토리·소프트웨어 개발 등 주요 IT 서비스의 **기술지원 문의응대 시스템**에서 외부 비인가 접근을 확인하고, 해당 6개 서비스군 이용자를 대상으로 개인정보 유출 및 유출 가능성 안내를 게시했다고 데일리시큐가 12월 28일 06시 04분 보도했다.\n\n**대상 서비스** — ▲**팩토바(FACTOVA**, Control·MES·View) ▲**데브온(DevOn**, BizActor·NCD) ▲**라이프케어** ▲**EAP** ▲**DAP-MLDL** ▲**챗GPT 엔터프라이즈(ChatGPT Enterprise)** 등 6개 서비스군이다. 특히 기업용 생성형 AI 서비스인 챗GPT 엔터프라이즈와 통합 스마트팩토리 플랫폼 팩토바가 포함됐다.\n\n**경위·범위** — LG CNS에 따르면 이들 서비스의 기술지원 문의응대 시스템에서 외부의 비인가 접근 정황이 발견됐고, 지난 **12월 19일경** 시스템에서 관리하던 일부 개인정보가 유출됐거나 유출됐을 가능성이 확인됐다. 현재까지 공개된 유출·유출 가능 항목은 **사번과 이름 등**이며, 구체적인 피해 기업 명단·전체 피해 인원·유출 범위는 공개되지 않았다. 회사는 비인가 접근 의심 경로를 차단하고 보안을 강화했으며, 접속기록·보안 로그를 분석해 유출 여부와 영향 범위를 조사 중이다.\n\n**앞선 사고와의 관계** — 지난 27일에는 같은 LG CNS의 인사시스템 운영 지원서비스(**G-CSS**)에 대한 외부 불법 접근으로 **투썸플레이스** 전·현직 임직원의 주민등록번호·급여 지급내역 등이 유출된 사실이 확인됐다. 두 사고의 침해 확인 시점은 모두 12월 19일이지만 연관성은 공식적으로 확인되지 않았다. 오픈AI 자체 시스템이나 고객의 AI 대화 내용·제조시설 운영정보가 유출됐다는 사실도 확인되지 않았다.",
        "pocDetail": "확인된 것: 데일리시큐 2026-12-28 06:04(LG CNS 공식 홈페이지 안내문 확인), 대상 6개 서비스군(팩토바·데브온·라이프케어·EAP·DAP-MLDL·챗GPT 엔터프라이즈), 12-19경 기술지원 문의응대 시스템 비인가 접근, 사번·이름 등 유출 또는 유출 가능성, 의심 경로 차단·로그 분석 중. 맥락: 12-27 투썸플레이스·LG CNS G-CSS 사고(12-19 19:14 확인).\n확인되지 않은 것: 피해 기업 명단, 전체 피해 인원, 유출 항목 전체, 기술지원 기록·첨부파일·시스템 구성 정보 침해 여부, G-CSS 사고와의 연관성, 오픈AI 시스템 침해 여부.",
        "action": "① LG CNS 팩토바·데브온·라이프케어·EAP·DAP-MLDL·챗GPT 엔터프라이즈를 쓰는 기업은 이용자 계정 비밀번호를 바꾸고, LG CNS·협력사를 사칭한 기술지원·장애 처리 메일에 주의한다. ② 위탁사 기술지원 시스템에 고객 개인정보가 남지 않도록 최소 수집·파기와 접근 권한을 점검한다. ③ LG CNS는 사고 경위·영향 범위를 구체적으로 공지하고 동일 시점에 확인된 G-CSS 사고와의 연관성을 함께 설명한다.",
        "links": [
            {"label": "데일리시큐 — LG CNS, 기업용 챗GPT·스마트팩토리 기술지원 시스템 해킹…개인정보 유출 우려 (2026-12-28 06:04)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210533"},
            {"label": "매일경제 — [단독] 투썸 임직원 주민번호 등 유출…위탁사 LG CNS 뚫렸다 (2026-12-27 19:29)", "url": "https://www.mk.co.kr/news/business/12243792"},
        ],
    },
    # 3. 티맥스티베로·티맥스소프트
    {
        "id": "2026-12-28-tmax-tibero-tmaxsoft-gtims-db-unauthorized-lookup-employee-contractor-accounts",
        "category": "incident",
        "severity": "high",
        "severityLabel": "[국내·공급망] 티맥스티베로 사내 업무시스템 GTIMS 비인가 DB 조회(12-21 23:03) → 티맥스소프트도 같은 날·같은 방식·같은 5개 항목 공지 · 이름·사번·회사 이메일·휴대전화·단방향 해시 비밀번호 · KISA 신고·접근 권한 회수 · 실제 반출 여부 미확인",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-27 22:04·22:48(양사 공식 홈페이지 안내문 비교) · 12-21 23:03 의심 시점·12-22 21시경 인지·12-24 공지 · 웹 검색 기능 통한 비인가 DB 조회 · KISA 침해사고 신고",
        "title": "[국내] 티맥스티베로·티맥스소프트 GTIMS 비인가 DB 조회…이름·사번·회사 이메일·휴대전화·해시 비밀번호 유출 가능",
        "summary": "DBMS 전문기업 **티맥스티베로**와 기업용 소프트웨어 기업 **티맥스소프트**가 나란히 개인정보 유출 가능성을 공지했다고 데일리시큐가 12월 27일 22시 04분·22시 48분 보도했다. 양사의 공지 내용이 사고 시점·침해 방식·유출 가능 항목까지 일치해 **동일한 침해사고의 영향**을 받았을 가능성이 제기된다.\n\n**경위** — 티맥스티베로는 지난 **12월 24일** 사내 업무용 시스템인 **GTIMS**에서 비인가 데이터베이스 조회 정황이 확인돼 임직원·협력사 계정정보가 유출됐을 가능성이 있다고 밝혔다. 티맥스소프트는 12월 22일 오후 9시경 관계사로부터 \"관계사가 운영하는 서비스의 DB에 비인가 조회가 발생했다\"는 사실을 전달받아 24일 공지했다. 양사가 밝힌 사고 의심 시점은 **12월 21일 오후 11시 3분경**이며, 침해 방식은 **웹 서비스 검색 기능을 통한 비인가 DB 조회**다.\n\n**유출 가능 항목** — ▲이름 ▲사번 ▲회사 이메일 ▲휴대전화번호 ▲단방향 해시 처리된 비밀번호 등 5개 항목이다. 실제 외부 반출 여부, 전체 피해 인원, 관계사·협력사별 피해 범위는 아직 공개되지 않았다. 양사는 관련 사이트 운영 중단, DB 계정 접근 권한 회수, 비밀번호 변경 등을 했고 한국인터넷진흥원(KISA)에 침해사고를 신고했다. 티맥스티베로는 이번 사고가 사내 업무용 시스템에서 발생한 것으로 자사 제품 및 고객사 시스템과는 관련이 없다고 밝혔다.\n\n**주의점** — 사번·회사 이메일·휴대전화번호가 실제 유출되면 임직원·협력사를 겨냥한 스피어피싱과 계정 탈취에 쓰일 수 있다. 비밀번호가 단방향 해시 처리됐어도 알고리즘·솔트에 따라 안전성이 달라진다. GTIMS를 공동 이용하는 관계사·협력사 범위가 피해 규모의 핵심이다.",
        "pocDetail": "확인된 것: 데일리시큐 12-27 22:04·22:48(양사 공지문 확인), 티맥스티베로 GTIMS·티맥스소프트 관계사 서비스 DB 비인가 조회, 의심 시점 12-21 23:03, 인지 12-22 21시경·공지 12-24, 유출 가능 항목 5개(이름·사번·회사 이메일·휴대전화번호·단방향 해시 비밀번호), 웹 검색 기능 악용, 사이트 운영 중단·권한 회수·KISA 신고, 티맥스티베로 \"자사 제품·고객사 시스템 무관\".\n확인되지 않은 것: 실제 외부 반출 여부, 전체 피해 인원, 공동 이용 관계사·협력사 명단, 해시 알고리즘·솔트, 양사 사고의 동일성 공식 확인, 침입 취약점.",
        "action": "① 티맥스티베로·티맥스소프트 임직원·협력사 관계자는 회사 계정과 같은 비밀번호를 쓰는 외부 서비스의 비밀번호를 함께 바꾼다. ② 사번·회사 이메일·휴대전화를 언급하는 기술지원·인사·거래처 사칭 메일·문자에 주의한다. ③ 웹 검색 기능처럼 외부 입력이 DB 조회로 이어지는 경로에 권한 검사·파라미터 바인딩·조회량 제한을 적용하고, 응답에 비밀번호 해시를 포함하지 않게 한다.",
        "links": [
            {"label": "데일리시큐 — 티맥스소프트, 관계사 시스템 침해로 개인정보 유출 가능성…사번·비밀번호 등 5개 항목 (2026-12-27 22:04)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210530"},
            {"label": "데일리시큐 — 티맥스티베로·티맥스소프트 개인정보 유출 가능성…관계사 시스템 침해 여파 주목 (2026-12-27 22:48)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210531"},
        ],
    },
    # 4. 웹젠 뮤 온라인
    {
        "id": "2026-12-28-webzen-mu-online-global-hack-account-id-email",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내] 웹젠 글로벌 '뮤 온라인' 12월 초 비인가 접근 → 12-25 개인정보 유출 공식 확인 · 계정 아이디·이메일 주소 2개 항목 · 비밀번호·인증 토큰·결제정보 유출 증거 없음 · 12-17 '뮤 모나크' 운영관리 서버 침해에 이어 두 번째 서비스",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-28 06:29(글로벌 뮤 온라인 공식 홈페이지 공지 확인) · 12-25 유출 공지·12-23 침해 정황 공지·비밀번호 변경 권고 · 피해 규모·침입 경로 미공개",
        "title": "[국내] 웹젠 '뮤 온라인'도 해킹…계정 아이디·이메일 유출 확인, '뮤 모나크' 이어 두 번째",
        "summary": "국내 게임기업 **웹젠(WEBZEN)**이 모바일 게임 '뮤 모나크'에 이어 글로벌 온라인 게임 **'뮤 온라인(MU Online)'**에서도 외부 해킹으로 이용자 개인정보가 유출됐다고 데일리시큐가 12월 28일 06시 29분 단독 보도했다.\n\n**경위** — 웹젠은 이달 초 외부인의 비인가 접근으로 보안 침해사고가 발생했고, 지난 **12월 25일** 글로벌 뮤 온라인 공식 홈페이지에 일부 이용자의 개인정보가 유출된 사실을 확인해 공지했다. 앞서 23일에는 외부 침입 정황을 공개하고 이용자에게 비밀번호 변경을 권고했으며, 이틀 뒤 유출을 공식화했다.\n\n**유출 항목** — 현재까지 확인된 것은 **계정 아이디와 이메일 주소** 2개다. 비밀번호·인증 토큰·결제정보는 외부 접근이나 유출을 뒷받침하는 증거가 발견되지 않았다. 정확한 침입 경로, 악용된 취약점, 전체 피해 이용자 수, 국가별 피해 현황은 공개되지 않았다.\n\n**앞선 사고** — 앞서 웹젠은 지난 17일 '뮤 모나크' 운영관리 서버에서 비정상 접근 정황을 발견했다. 공격자가 보안 취약점을 악용해 관리 서버에 접근·데이터를 반출했고, 내부 계정번호·캐릭터 정보·누적 충전금액·유료 상품 구매내역·게임 접속기록과 일부 이용자 IP 주소가 유출됐다. 두 사고의 동일 공격 조직·취약점 연관성과 다른 게임 서비스 영향 여부는 확인되지 않았다. 웹젠은 비밀번호 변경과 다른 사이트와 겹치는 비밀번호를 함께 변경하도록 권고했다.",
        "pocDetail": "확인된 것: 데일리시큐 12-28 06:29, 뮤 온라인 공지 12-25·침해 정황 공지 12-23, 12월 초 비인가 접근, 유출 항목(계정 아이디·이메일), 비밀번호·인증 토큰·결제정보 유출 증거 없음, 뮤 모나크 12-17 운영관리 서버 침해(내부 계정번호·캐릭터 정보·충전금액·구매내역·접속기록·일부 IP).\n확인되지 않은 것: 침입 경로·취약점, 전체 피해 이용자 수, 국가별 피해, 두 사고의 연관성, 다른 게임 서비스 영향 여부, 실질 2차 피해.",
        "action": "① 웹젠 계정 비밀번호를 바꾸고 다른 사이트와 겹치는 비밀번호도 함께 바꾼다. ② 계정 아이디·이메일을 언급하는 게임 아이템·복구 사칭 메일과 링크에 주의하고 2단계 인증을 켠다. ③ 웹젠은 뮤 모나크·뮤 온라인 외 다른 서비스의 공통 인증 인프라 침해 여부를 점검해 공개한다.",
        "links": [
            {"label": "데일리시큐 — [단독] 게임사 웹젠, '뮤 모나크' 이어 글로벌 '뮤 온라인'도 해킹…계정 아이디·이메일 유출 확인 (2026-12-28 06:29)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210538"},
        ],
    },
    # 5. 블루칩스 기프트코인
    {
        "id": "2026-12-28-bluechips-giftcoin-repeated-breach-three-times-1435-trade-history-store-keys",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내] 선결제·기프트카드 '기프트코인' 운영사 블루칩스, 2025-09~2026-12 세 차례 부정 접속 · 11-08 과거 관리자 계정으로 회원 1,435명 거래내역 파일 다운로드 · 12-23 약 930명분 유출 추정 · 매장 포인트 잔액·암호화 비밀키·계정 공개키 포함 · KISA·개보위 신고",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-28 06:15(블루칩스 공식 유출 안내문 확인) · 12-26 공지 · 2025-09-30·2026-11-08·2026-12-23 3차례 · 관리자 2단계 인증 적용·회원 검색 기능 제거 · KISA·개인정보보호위원회 신고",
        "title": "[국내] 블루칩스 기프트코인, 1년 넘게 세 차례 침해…회원 1,435명 거래내역·매장 포인트·암호화 비밀키 유출",
        "summary": "카페·음식점 선결제 및 기프트카드 관리 플랫폼 **기프트코인(GiftCoin)**을 운영하는 **블루칩스**에서 외부인의 반복적인 시스템 무단 접근으로 회원·매장 정보가 유출된 사실이 확인됐다고 데일리시큐가 12월 28일 06시 15분 보도했다. 회사는 12월 26일 공지를 통해 **2025년 9월부터 2026년 12월까지 세 차례** 부정 접속이 있었다고 밝혔다.\n\n**세 차례 침해** — ① **2025년 9월 30일**: 관리자 계정을 포함한 5개 계정에서 부정 로그인이 발생했고, 한 계정에서 100GCO 포인트가 다른 전화번호로 이전됐다. 서버 기록이 남아 있지 않아 당시 유출 범위는 파악되지 않았다. ② **2026년 11월 8일**: 외부인이 과거 관리자 계정을 이용해 회원 약 **1,435명**의 정보가 담긴 거래내역 파일을 내려받았다. ③ **2026년 12월 23일 11시 26분~14시 54분**: 회원 검색·매장 조회 기능을 악용해 정보를 탈취, 최대 약 **930명분**의 회원정보가 유출된 것으로 추정된다(중복 가능성).\n\n**유출 항목** — 회원은 별명·이메일·휴대전화번호·거래금액·거래내역·계정 식별값 등, 매장은 매장명·주소·위치정보·매장 설정정보·포인트 발행 및 잔액정보·계정 공개키와 **암호화된 비밀키** 등이다. 주민등록번호와 신용카드 번호는 수집·저장하지 않는다고 밝혔다. 회사는 공격 접속 주소·계정을 차단하고 일반 회원의 회원 검색 기능을 제거했으며 관리자 로그인에 2단계 인증을 적용하고 KISA·개인정보보호위원회에 신고했다.",
        "pocDetail": "확인된 것: 데일리시큐 12-28 06:15, 블루칩스 12-26 공지, 3차례 부정 접속(2025-09-30 5개 계정·100GCO 이전, 2026-11-08 관리자 계정으로 회원 1,435명 거래내역 파일 다운로드, 2026-12-23 11:26~14:54 회원 검색·매장 조회 악용 최대 930명분 추정), 유출 항목(회원: 별명·이메일·휴대전화·거래금액·거래내역·계정 식별값 / 매장: 매장명·주소·위치·설정·포인트 발행·잔액·공개키·암호화 비밀키), 회원 검색 기능 제거·관리자 2단계 인증·KISA·개보위 신고.\n확인되지 않은 것: 정확한 피해 인원(중복 가능), 2025년 유출 범위, 암호화 비밀키 복호화 가능성, 포인트 부정 거래·추가 피해 여부, 침입 경로.",
        "action": "① 기프트코인 회원은 같은 비밀번호를 쓰는 다른 서비스의 비밀번호를 바꾸고, 선결제 잔액·포인트 거래내역을 확인한다. ② 매장 운영자는 포인트 발행·정산 계정의 비밀번호와 연동 키를 교체하고 이상 정산을 점검한다. ③ 블루칩스는 2025년 9월 침해 시점의 계정·권한을 전수 조사하고 장기 미사용 관리자 계정을 회수한다.",
        "links": [
            {"label": "데일리시큐 — 블루칩스 기프트코인, 1년 넘게 세 차례 침해…회원 거래내역·매장 비밀키 유출 (2026-12-28 06:15)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210534"},
        ],
    },
    # 6. 티피카
    {
        "id": "2026-12-28-typica-agileware-vendor-test-server-2101-customers-8-fields",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내·위탁] 커피 생두 거래 플랫폼 티피카, 전 위탁업체 일본 애자일웨어 테스트 서버 취약점으로 고객정보 2,101건 유출 · 계약 종료(7월) 후 삭제 요청했던 데이터가 남아 유출 · 매장명·성명·이메일·전화·주소·VAT·EORI 등 8개 항목 · 카드·비밀번호 제외",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-28 06:33(티피카 한국어 공식 홈페이지 12-22 안내문 확인) · 11-14 애자일웨어 침해·12-03 통보·12-21 포함 확인 · 애자일웨어 반출 약 148.9MB · 일본 개인정보보호위원회 등 감독기관 보고",
        "title": "[국내·위탁] 커피거래 플랫폼 티피카 고객정보 2,101건 유출…계약 종료한 위탁사 서버에 남아 있던 데이터",
        "summary": "글로벌 커피 생두 직거래 플랫폼 **티피카(TYPICA)**가 이전 위탁업체의 해킹으로 고객정보 **2,101건**이 유출됐다고 12월 22일 한국어 공식 홈페이지에 공지하고 사과문을 게시했다. 데일리시큐가 12월 28일 06시 33분 보도했다.\n\n**경위** — 지난 **11월 14일** 이전 시스템 운영 위탁업체인 일본 IT기업 **애자일웨어(Agileware)**가 외부 해킹을 받아 보관 중이던 데이터 일부가 외부로 반출됐다. 티피카는 12월 3일 애자일웨어로부터 침해 사실을 통보받고, 10일 유출 가능 범위를 전달받아, 21일 외부 반출 데이터에 자사 고객정보가 포함된 것을 확인했다. 애자일웨어에 따르면 공격자는 외부에 공개된 **테스트 서버의 보안 취약점**을 악용해 내부 서버 인증정보를 탈취한 뒤 데이터 저장 영역에 접근했고, 전체 반출 규모는 약 **148.9MB**다.\n\n**유출 범위** — 2021년 3월~2023년 9월 티피카 기존 플랫폼을 이용한 일부 고객이다. 항목은 ▲매장명 ▲성명 ▲이메일 주소 ▲전화번호 ▲청구서 수신인명 ▲매장 주소 ▲부가가치세 식별번호(VAT) ▲경제운영자 등록·식별번호(EORI) 등 8개다. 신용카드 정보와 비밀번호는 포함되지 않았다.\n\n**계약 종료 후 파기 허점** — 티피카는 지난 7월 애자일웨어와 계약을 종료하면서 기존 고객 데이터 삭제를 요청했지만 일부 데이터가 삭제되지 않은 채 남아 약 4개월 뒤 해킹으로 유출됐다. 티피카는 계약 종료 시 삭제 여부를 철저히 확인하고 이전 위탁업체에 자사 데이터가 남아 있는지 점검하겠다고 밝혔다. 전체 유출 데이터에 국내 고객정보가 포함됐는지와 국내 피해 규모는 공개되지 않았다. 회사는 연락처가 확인된 고객에게 개별 통지하고 일본 개인정보보호위원회 등 감독기관에도 보고했다.",
        "pocDetail": "확인된 것: 데일리시큐 12-28 06:33, 티피카 12-22 한국어 공지, 11-14 애자일웨어 침해(공개 테스트 서버 취약점→내부 서버 인증정보 탈취→저장 영역 접근), 반출 약 148.9MB, 12-03 통보·12-10 범위 전달·12-21 고객정보 포함 확인, 유출 2,101건·8개 항목(매장명·성명·이메일·전화·청구서 수신인명·매장 주소·VAT·EORI), 카드·비밀번호 제외, 7월 계약 종료 후 미삭제 데이터.\n확인되지 않은 것: 국내 고객 피해 규모, 침해 취약점 상세, 공격 주체, 실제 2차 피해(BEC·사칭 청구서) 여부.",
        "action": "① 티피카 거래처는 청구서 수신인·입금 계좌 변경 요청을 공식 연락처로 재확인한다(BEC 주의). ② 위탁계약 종료 기업은 위탁사 시스템에서 개인정보가 실제로 삭제(파기)됐는지 문서·점검으로 확인한다. ③ 위탁사는 외부에 공개된 테스트 서버의 취약점·인증정보 노출을 점검하고 운영 서버와 분리한다.",
        "links": [
            {"label": "데일리시큐 — 글로벌 커피 거래 플랫폼 티피카, 고객정보 2,101건 유출…계약 종료된 위탁업체에 개인정보 남아 있었다 (2026-12-28 06:33)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210539"},
        ],
    },
    # 7. 한국수산회
    {
        "id": "2026-12-28-korea-fisheries-association-export-platform-28-days-intrusion",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내] 한국수산회 수산식품 수출지원 플랫폼 외부 침입 정황 · 11-26~12-23 28일간 유출 의심 · 이름·휴대전화번호·이메일 주소 3개 항목 · 12-23 서버 점검 중 발견·12-25 공지 · KISA 신고·실제 반출 미확인",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-28 06:21(한국수산회 12-25 공지·내외경제TV 보도 인용) · 12-23 발견 · 외부 접근 경로 차단·긴급 보안 조치 · KISA 침해사고 신고",
        "title": "[국내] 한국수산회 수산식품 수출지원 플랫폼 침해…11-26~12-23 28일간 이름·휴대전화·이메일 유출 가능",
        "summary": "국내 수산식품 기업의 해외시장 진출·수출을 지원하는 **한국수산회 수산식품 수출지원 플랫폼**에서 외부 침입 정황이 확인됐다고 데일리시큐가 12월 28일 06시 21분 보도했다. 한국수산회는 지난 **12월 25일** 플랫폼 공지사항을 통해 개인정보 유출 가능성을 안내했다.\n\n**경위·범위** — 한국수산회는 **12월 23일** 서버 점검 과정에서 외부 침입 정황을 발견했다. 유출 의심 기간은 **11월 26일부터 12월 23일까지 총 28일**이다. 유출 가능 항목은 이용자 **이름, 휴대전화번호, 이메일 주소** 3개다. 실제 개인정보가 외부로 반출됐는지는 아직 확인되지 않았다.\n\n**영향** — 플랫폼은 국내 수산식품 수출기업의 해외시장 개척·지원사업 신청·해외 바이어 발굴을 지원하며, 기업회원 개인정보와 기업 대표자·담당자 정보를 관리한다. 연락처·이메일이 유출되면 수출기업 임직원을 겨냥한 거래처 사칭·표적형 피싱에 악용될 수 있다. 회사는 침해 정황 발견 직후 외부 접근 경로를 차단하고 긴급 보안 조치를 시행했으며 한국인터넷진흥원(KISA)에 신고해 경위와 범위를 조사 중이다. 전체 피해 대상 인원, 침입 경로, 구체적 취약점은 공개되지 않았다.",
        "pocDetail": "확인된 것: 데일리시큐 12-28 06:21, 한국수산회 12-25 공지·내외경제TV 보도, 12-23 서버 점검 중 외부 침입 정황 발견, 유출 의심 기간 11-26~12-23(28일), 유출 가능 항목 3개(이름·휴대전화번호·이메일 주소), 외부 접근 경로 차단·KISA 신고.\n확인되지 않은 것: 실제 외부 반출 여부, 전체 피해 인원, 침입 경로·취약점, 기업 거래정보·사업 신청 서류·수출 자료 침해 여부, 피해 기업 명단.",
        "action": "① 수산식품 수출기업 담당자는 거래처·한국수산회를 사칭한 사업 신청·바이어 소개·첨부파일 메일에 주의한다. ② 한국수산회는 28일간의 접속·조회 로그를 보존해 비정상 조회 경로와 영향 계정을 특정한다. ③ 공공·협회 지원 플랫폼은 서버 점검 시 외부 노출 포트·계정 권한과 웹 취약점을 함께 점검한다.",
        "links": [
            {"label": "데일리시큐 — 한국수산회 수산식품 수출지원 플랫폼 침해…28일간 개인정보 유출 가능성 (2026-12-28 06:21)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210537"},
        ],
    },
    # 8. 더프롭
    {
        "id": "2026-12-28-theprop-film-drama-prop-rental-breach-staff-attendance-schedules",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내] 영화·드라마 소품 렌탈 '더프롭' 렌탈 관리 시스템 보안 설정 미흡으로 12-21 23:53~23:58 5분간 외부 전송 · 고객 담당자명·작품명·전화·대여품목·기간·금액·메모 + 근무자 출근기록·근무표·재고조사 기록 · 주민번호·계좌·카드 제외",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-28 06:19(더프롭 공식 홈페이지 유출 안내문 확인) · 12-24 21:50 인지·22:27 차단·인증 강화·관계기관 신고 · 12-27~2027-01-31 홈페이지 공지",
        "title": "[국내] 촬영 소품 렌탈 '더프롭' 해킹…고객 대여내역·작품명과 함께 근무자 출근기록·근무표까지 유출",
        "summary": "영화·드라마·광고·전시용 촬영 소품 전문 렌탈기업 **더프롭**에서 개인정보 유출 사고가 발생했다고 데일리시큐가 12월 28일 06시 19분 보도했다. 대여 고객 개인정보뿐 아니라 회사 근무자들의 **출근 기록과 근무표** 등 내부 업무정보도 유출됐다.\n\n**경위** — 사고는 지난 **12월 21일 오후 11시 53분부터 58분까지 약 5분간** 발생했다. 회사는 렌탈 관리 시스템의 일부 보안 설정 미흡으로 발생한 외부 비인가 접근 과정에서 고객정보가 외부로 전송됐다고 밝혔다. 사흘 뒤인 **12월 24일 오후 9시 50분경** 유출 사실을 인지하고, 37분 뒤인 오후 10시 27분 외부 접근을 차단하고 인증 체계를 강화했으며 관계기관 신고를 마쳤다.\n\n**유출 항목** — 고객정보는 담당자 이름, 업체 및 **작품명**, 전화번호, 대여 품목, 대여 기간, 금액, 관련 메모이며 메모에 주소가 포함된 고객은 주소도 유출됐다. 여기에 회사에서 근무한 사람의 이름, 출근기록, 근무표, 재고조사 기록도 포함됐다. 주민등록번호·계좌번호·신용카드 정보는 유출 항목에 포함되지 않았다. 회사는 연락처가 확보된 고객에게 문자로 개별 통지하고, 12월 27일부터 2027년 1월 31일까지 홈페이지에 유출 사실을 공지할 예정이다.",
        "pocDetail": "확인된 것: 데일리시큐 12-28 06:19, 더프롭 공식 안내문, 12-21 23:53~23:58 약 5분간 침해, 12-24 21:50 인지·22:27 차단, 렌탈 관리 시스템 보안 설정 미흡, 유출 항목(담당자 이름·업체·작품명·전화·대여 품목·기간·금액·메모·일부 주소, 근무자 이름·출근기록·근무표·재고조사 기록), 주민번호·계좌·카드 제외, 관계기관 신고·12-27~2027-01-31 공지.\n확인되지 않은 것: 전체 피해 고객·근무자 수, 미공개 제작 프로젝트·촬영 일정 노출 여부, 제작사 피해, 침입 경로·취약점.",
        "action": "① 더프롭 이용 제작사·광고사는 작품명·촬영 일정을 언급하는 사칭 연락과 첨부파일을 조심한다. ② 더프롭 근무자·전 근무자는 이름·근무표가 노출됐으므로 근무 이력을 언급하는 전화·문자에 주의한다. ③ 렌탈·예약 시스템은 기본 인증·접근 권한 설정을 점검하고 외부 전송이 가능한 설정을 최소화한다.",
        "links": [
            {"label": "데일리시큐 — 영화·드라마 소품 렌탈업체 더프롭 해킹…고객정보에 근무자 출근기록·근무표까지 유출 (2026-12-28 06:19)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210536"},
        ],
    },
    # 9. 위라이드 서울전차
    {
        "id": "2026-12-28-weride-seoul-tram-homepage-server-breach-unauthorized-files-since-june",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내] 서울전차 운영사 위라이드 홈페이지 서버 침해 · 12-04 점검 중 비인가 파일 발견, 최초 설치 흔적 6월·일부 실행 흔적 · 회원 이름·이메일·전화·암호화 비밀번호 등 유출 가능 · 다운로드 기록 미확인 · KISA 신고·예약 취소 전액 환불·새 서버 이전",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-28 06:17(서울전차 공식 홈페이지 다국어 공지 확인) · 12-04 발견·KISA 신고·12-07 공지·12-09 추가 공지 · 데이터 외부 다운로드 기록은 미확인",
        "title": "[국내] 서울전차 운영사 위라이드 홈페이지 서버 침해…6월부터 비인가 파일 설치·일부 실행 흔적",
        "summary": "서울 도심 관광 서비스 **서울전차(Seoul Tram)**를 운영하는 **위라이드**에서 홈페이지 서버 침해사고가 발생해 이용자 개인정보가 유출됐을 가능성이 제기됐다고 데일리시큐가 12월 28일 06시 17분 보도했다. 위라이드는 지난 12월 7일부터 한국어·영어·중국어 간체·번체로 유출 가능성을 안내하고 있다.\n\n**경위** — 위라이드는 **12월 4일** 홈페이지 서버 점검 과정에서 허가받지 않은 파일이 설치된 사실을 확인했다. 해당 파일의 가장 이른 설치 흔적은 **올해 6월 무렵**이며, 일부 파일은 실제 서버에서 실행된 흔적도 발견됐다. 다만 회원정보가 담긴 데이터를 외부로 내려받은 기록은 아직 확인되지 않아 회사는 유출 가능성을 배제할 수 없어 선제적으로 안내한다고 설명했다.\n\n**유출 가능 항목** — 이름, 이메일 주소, 전화번호, 암호화된 비밀번호 등이다. 주문·예약·문의 서비스를 이용한 일부 고객은 주소, 예약정보, 환불내역, 문의 내용, 접속·알림 관련 기술정보도 영향 범위에 포함될 수 있다. 회사는 의심 파일을 격리하고 공격 경로를 차단했으며, 서버·결제·이메일 연동 비밀번호와 인증키를 교체하고 새 서버로 이전할 계획이다. 12월 4일 KISA에 침해사고를 신고했고, 9일에는 예약을 취소하려는 고객에게 취소 수수료 없이 전액 환불하겠다고 안내했다.",
        "pocDetail": "확인된 것: 데일리시큐 12-28 06:17, 서울전차 공식 홈페이지 다국어 공지(12-07~), 12-04 서버 점검 중 비인가 파일 발견·6월 무렵 설치 흔적·일부 실행 흔적, 유출 가능 항목(이름·이메일·전화·암호화 비밀번호, 일부 주소·예약·환불·문의·접속 정보), 외부 다운로드 기록 미확인, KISA 신고(12-04)·전액 환불 안내(12-09)·인증키 교체·새 서버 이전.\n확인되지 않은 것: 침입 경로, 비인가 파일 종류, 실제 정보 반출 여부, 피해 규모, 외국인 관광객 피해.",
        "action": "① 서울전차 예약·회원 계정의 비밀번호를 바꾸고 같은 비밀번호를 쓰는 다른 서비스도 함께 바꾼다. ② 위라이드·서울전차를 사칭한 예약 취소·환불 안내 링크에 주의하고 공식 채널로 확인한다. ③ 위라이드는 6월 이후 서버 접속 로그와 예약·결제 연동 키 노출 범위를 점검해 새 서버 이전 전에 전수 교체한다.",
        "links": [
            {"label": "데일리시큐 — 서울전차 운영사 위라이드, 홈페이지 침해사고…6개월 전부터 비인가 파일 설치 흔적 (2026-12-28 06:17)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210535"},
        ],
    },
    # 10. 교원웰스 (스펙트라 후속)
    {
        "id": "2026-12-28-kyowon-wells-spectra-chatbot-breach-encrypted-name-followup",
        "category": "incident",
        "severity": "medium",
        "severityLabel": "[국내·후속] 생활가전 렌탈 교원웰스, 상담 솔루션 위탁업체 스펙트라 해킹 여파로 카카오 채팅상담 고객 '암호화된 고객 성명' 유출 가능 · 12-09 통보·12-11 공지 · 스펙트라는 누적 고객사 400여 곳 · 실제 반출·피해 규모 미확인",
        "pocStatus": "na",
        "pocLabel": "데일리시큐 2026-12-27 21:55(교원웰스 공식 홈페이지 안내문 확인) · 12-09 스펙트라 통보·12-11 유출 가능성 공지 · 스펙트라 12-02 서버 침해·KISA 신고(12월 초 보도)",
        "title": "[국내·후속] 스펙트라 해킹 여파 교원웰스까지…카카오 채팅상담 고객 '암호화된 성명' 유출 가능",
        "summary": "생활가전 렌탈 브랜드 **교원웰스(Wells)**가 고객 상담 솔루션 위탁업체 **스펙트라(Spectra)**의 해킹 사고로 고객 개인정보 유출 가능성을 공식 안내한 사실이 확인됐다고 데일리시큐가 12월 27일 21시 55분 보도했다.\n\n**경위** — 교원웰스는 지난 **12월 9일** 스펙트라로부터 침해사고 관련 내용을 전달받고 **12월 11일** 고객 개인정보 유출 가능성 안내문을 홈페이지에 게시했다. 영향 가능 대상은 교원웰스 공식 **카카오 채팅상담** 서비스를 이용한 고객이며, 유출 가능 항목은 **암호화된 고객 성명**이다. 실제 외부 반출 여부와 피해 고객 규모는 아직 확인되지 않았다.\n\n**배경** — 스펙트라는 지난 12월 2일 자사 운영 서버에 대한 외부인의 비인가 접근을 확인하고 KISA에 침해사고를 신고했다. 이후 스펙트라 상담 시스템을 이용한 포털 네이트에서 고객 이메일 주소 유출 문제가 발생한 데 이어 교원웰스도 유출 가능성을 안내했다. 스펙트라는 누적 고객사 **400여 곳** 이상을 확보한 기업용 상담·AI 커뮤니케이션 솔루션 업체다. 교원웰스 자체 시스템이나 카카오 플랫폼이 직접 침해됐다는 사실은 확인되지 않았다.",
        "pocDetail": "확인된 것: 데일리시큐 12-27 21:55, 교원웰스 안내문(12-11), 12-09 스펙트라 통보, 대상 카카오 채팅상담 고객·유출 가능 항목 '암호화된 고객 성명', 스펙트라 12-02 침해·KISA 신고·누적 고객사 400여 곳, 네이트 이메일 유출 전례.\n확인되지 않은 것: 실제 외부 반출 여부, 피해 고객 수, 암호화 방식·복호화 가능성, 스펙트라 전체 피해 고객사 규모·유출 범위, 다른 피해 기업.",
        "action": "① 교원웰스를 사칭해 렌탈료·정수기 관리·상담 이력을 언급하는 전화·문자·메일에 주의한다. ② 위탁 상담·챗봇 솔루션을 쓰는 기업은 위탁사 침해 시 고객 안내·신고 절차를 미리 정하고, 상담 이력에 남는 개인정보를 최소화한다. ③ 스펙트라는 전체 피해 고객사와 유출 범위를 확정해 추가 피해 여부를 공개한다.",
        "links": [
            {"label": "데일리시큐 — 스펙트라 해킹 여파 교원웰스까지…카카오 상담 고객 개인정보 유출 가능성 (2026-12-27 21:55)", "url": "https://www.dailysecu.com/news/articleView.html?idxno=210529"},
        ],
    },
    # 11. SMB CVE-2026-126983 — 이탈리아 ACN 활성 악용 경보
    {
        "id": "2026-12-28-smb-cve-2026-126983-italy-acn-active-exploitation-windows-unpatched-followup",
        "category": "vuln",
        "severity": "high",
        "severityLabel": "[후속·해외·긴급] 이탈리아 국가사이버안보청 ACN(CSIRT Italia), 12-26 경보로 SMB CVE-2026-126983 '활성 악용 확인' 발표(AL01/261226/CSIRT-ITA) · MS ADV260003은 여전히 '악용 없음'·패치 개발 중, Windows 11 23H2~26H2·서버 2022/2025 미패치 · 공개 PoC 있음 · CISA KEV 미등재",
        "pocStatus": "poc",
        "pocLabel": "ACN(CSIRT Italia) 2026-12-26 15:15 UTC(12-27 00:15 KST) 경보 'Rilevato sfruttamento attivo in rete' · MS ADV260003 12-23 개정 1판(악용 No) · 공개 PoC(GitHub dinosn/CVE-2026-126983, 12-24~) · CISA KEV 미등재 · NHS England 12-24 중간 등급 경보",
        "title": "[후속·해외] SMB CVE-2026-126983 이탈리아 ACN \"활성 악용 확인\"…Windows 패치는 여전히 없음",
        "summary": "이탈리아 국가사이버안보청(**ACN**·CSIRT Italia)이 **12월 26일** 경보(AL01/261226/CSIRT-ITA)를 내고 SMB 프로토콜 **CVE-2026-126983**의 **활성 악용**을 확인했다고 알렸다. 경보의 CVE 표는 악용 상태를 'Presente(있음)'로 표시하지만 표적·규모·시점은 밝히지 않았다. 마이크로소프트의 권고 **ADV260003**은 12월 23일 이후 그대로이며 여전히 '악용 없음(Exploited: No)'·'악용 가능성 낮음'으로 표시되고, Windows 보안 업데이트는 '개발 중'으로 날짜 없이 미출시다.\n\n**취약점** — SMB 3.1.1의 **AES-128-GMAC 서명 논스(nonce) 재사용** 결함이다. 세션이 새 연결에 바인딩(SMB Multichannel)될 때 메시지 ID가 다시 시작되면서 같은 키·논스로 서명이 재사용된다. 경로상의 중간자가 서명 두 개를 모으면 인증 서브키(GHASH 키)를 복원해 유효한 서명이 붙은 요청·응답을 위조하고, 로그인한 사용자 권한으로 파일을 읽거나 수정·삭제할 수 있다. 마이크로소프트 CVSS 3.1 7.4, Samba 8.1. 영향은 Windows 11 23H2~26H2, Windows Server 2022·2025(Server Core 포함)와 Samba 4.15.0 이상이며, Windows 10·Server 2019 이하는 해당 서명 방식을 협상하지 않는다.\n\n**조치** — Windows 패치가 나오기 전까지 마이크로소프트가 제시한 3가지 완화책 중 하나를 적용해야 한다: ① **SMB 암호화 강제**(RDMA 환경에서는 이것만 가능), ② 서명 알고리즘 순서에서 **AES-GMAC 제거**(AES-CMAC로 대체, RDMA에서는 블루스크린 0x27 위험), ③ **SMB Multichannel 비활성화**. Samba는 4.25.3·4.24.10·4.23.14(및 12월 17일 후속 릴리스)에서 수정됐다. CISA KEV에는 아직 오르지 않았고, 공개 PoC는 12월 24일부터 GitHub에 있으며 NHS England는 PoC 존재 주장을 인지하고 있다고 밝혔다.",
        "pocDetail": "확인된 것: ACN(CSIRT Italia) 12-26 경보 AL01/261226/CSIRT-ITA(활성 악용 'Presente'), MS ADV260003(12-23, CVSS 3.1 7.4, Exploited No, 패치 미출시), 공개 PoC(GitHub dinosn/CVE-2026-126983, 12-24), Samba 4.25.3·4.24.10·4.23.14 수정, MITM 필요·Multichannel 세션 바인딩 논스 재사용, 3가지 완화책과 RDMA 0x27 위험, CISA KEV 미등재.\n확인되지 않은 것: ACN이 본 악용 표적·규모·시점, Wanna/랜섬웨어 연계 여부, Windows 패치 출시일(다음 Patch Tuesday 2027-01-12 포함 여부 미확정).",
        "action": "① Windows 파일 서버 관리자는 SMB 암호화를 강제하거나 AES-GMAC을 서명 알고리즘에서 제거하고(SMB over RDMA는 암호화만), TCP 445를 신뢰 구간으로 제한한다. ② Samba는 4.25.3·4.24.10·4.23.14 이상으로 올린다. ③ SMB 트래픽 구간의 ARP 스푸핑·릴레이·비정상 호스트 응답 등 중간자 징후를 점검하고, Windows 패치가 나오면 즉시 적용한다.",
        "links": [
            {"label": "ACN(CSIRT Italia) — Rilevato sfruttamento attivo in rete della CVE-2026-126983 presente nel protocollo SMB (2026-12-26) [Aggregated official source]", "url": "https://officially.news/p/01a2b2fb-b193-7af9-9b86-82aa945e8d10"},
            {"label": "Microsoft MSRC — ADV260003 SMB AES-GMAC Signing Nonce Reuse (2026-12-23)", "url": "https://msrc.microsoft.com/update-guide/vulnerability/ADV260003"},
            {"label": "Rescana — Microsoft Windows SMB Signing Flaw… Mitigate Now (2026-12-27 갱신, ACN 경보 반영)", "url": "https://www.rescana.com/post/microsoft-windows-smb-aes-gmac-signing-nonce-reuse-forge-signed-traffic-mitigate-now"},
            {"label": "BleepingComputer — Microsoft shares mitigations for unpatched Windows SMB flaw (2026-12-24)", "url": "https://www.bleepingcomputer.com/news/security/microsoft-shares-mitigations-for-unpatched-windows-smb-flaw/"},
        ],
    },
    # 12. Vodafone UK
    {
        "id": "2026-12-28-vodafone-uk-breach-bank-details-25000-customers",
        "category": "global",
        "severity": "high",
        "severityLabel": "[해외] 보다폰 UK, 12-22 침해 확인 후 2만5천 명 미만 고객 통지 · 이메일·연락처·계좌번호·정렬코드(sort code)·부분 카드정보·계정정보(최근 기기 구매) 접근 가능 · PIN·비밀번호·온라인뱅킹 로그인 제외 · ICO 신고 · 침입 경로·반출 미공개",
        "pocStatus": "na",
        "pocLabel": "Vodafone 대변인 확인·고객 통지문 · BleepingComputer 12-27 16:40 UTC(12-28 01:40 KST), The Guardian 12-27 15:18 UTC, ISPreview 12-27 12:19 UTC, TNW · 12-22 비인가 접근·즉시 해당 시스템 오프라인",
        "title": "[해외] 보다폰 UK, 2만5천 명 미만 고객 정보 유출…계좌번호·정렬코드·부분 카드정보 포함",
        "summary": "영국 통신사 **보다폰 UK(Vodafone UK)**가 약 **2만5천 명 미만** 고객의 개인정보가 유출될 수 있는 데이터 침해를 확인했다. 12월 27일 고객들에게 유출 통지를 보내면서 확인됐고, 보다폰이 BleepingComputer·ISPreview에 사실을 확인했다.\n\n**경위** — 보다폰은 **12월 22일** 자사 시스템 일부에 대한 비인가 접근을 확인하고 즉시 해당 시스템을 오프라인으로 전환했다. 조사 결과 외부 제3자가 일부 고객에 대한 제한된 정보에 접근한 것으로 확인됐다. 피해 고객 수는 2만5천 명 미만이며 고객별로 접근된 항목이 다르다. 침입 경로와 데이터 반출 여부는 공개되지 않았다.\n\n**유출 가능 항목** — 고객 통지문(Reddit 공유)에 따르면 ▲이메일 주소·연락처 ▲부분 결제 카드 정보 ▲**은행 계좌번호와 정렬코드(sort code)** ▲최근 기기 구매를 포함한 보다폰 계정 정보다. PIN, 온라인 뱅킹 로그인 정보, 비밀번호는 포함되지 않았다. 보다폰은 사고 이후 추가 의심 활동이 없었고 통신 서비스에는 영향이 없었으며 영국 정보보호위원회(ICO)와 규제당국에 신고했다고 밝혔다.\n\n**혼선** — 통지 메일을 받은 일부 고객은 이를 피싱으로 의심했고, 일부는 상담원이 계정이 안전하다고 말했다고 전했다. 일부 고객은 계정 PIN이 재설정돼 로그인이 어려웠다고 보고했지만 보다폰은 이를 언급하지 않았다. 영국에서는 이달 하그리브스 랜스다운·AJ벨·피델리티 인터내셔널에 이어 대형 금융·통신사 침해가 이어지고 있다.",
        "pocDetail": "확인된 것: 보다폰 대변인 확인·고객 통지문, BleepingComputer 12-27 16:40 UTC, Guardian 12-27, ISPreview 12-27, 12-22 비인가 접근·시스템 오프라인, 2만5천 명 미만, 유출 가능 항목(이메일·연락처·부분 카드정보·계좌번호·sort code·계정정보), PIN·비밀번호·온라인뱅킹 로그인 제외, ICO 신고, 통신 서비스 무영향, 추가 의심 활동 없음.\n확인되지 않은 것: 침입 경로·공격자·반출 여부, 고객별 정확한 피해 항목, 계정 PIN 재설정 원인, 지연 통지(5일) 사유.",
        "action": "① 영국 보다폰 고객은 계좌번호·sort code가 노출될 수 있으므로 은행 거래 내역을 확인하고, 보다폰·은행·통신사를 사칭해 PIN·인증번호·송금을 요구하는 연락에 주의한다. ② 보다폰을 사칭한 이메일은 공식 앱·191(영국 내 무료)로 확인한다. ③ 통신·금융기업은 고객 계좌·결제 정보를 담은 시스템의 접근 권한·암호화·이상 접근 탐지를 재점검한다.",
        "links": [
            {"label": "BleepingComputer — Vodafone data breach exposes banking details of some UK customers (2026-12-27 16:40 UTC)", "url": "https://www.bleepingcomputer.com/news/security/vodafone-data-breach-exposes-banking-details-of-some-uk-customers/"},
            {"label": "The Guardian — Vodafone says 'limited information about some customers' accessed in cyber-attack (2026-12-27)", "url": "https://www.theguardian.com/business/2026/dec/27/vodafone-says-limited-information-about-some-customers-affected-by-cyber-attack"},
            {"label": "ISPreview — Vodafone UK confirms data breach of some customer details UPDATE2 (2026-12-27)", "url": "https://www.ispreview.co.uk/index.php/2026/12/vodafone-uk-confirms-data-breach-of-some-customer-details.html"},
            {"label": "The Next Web — Vodafone UK says a breach may have exposed some customers' bank details (2026-12-27)", "url": "https://thenextweb.com/news/vodafone-uk-data-breach-bank-details-customers"},
        ],
    },
    # 13. J&T Banka
    {
        "id": "2026-12-28-jt-banka-czech-slovakia-cyberattacks-online-banking-restricted-120000",
        "category": "global",
        "severity": "high",
        "severityLabel": "[해외·금융] 체코 J&T Banka, 수일간 사이버공격에 인터넷·모바일뱅킹·거래 처리 일시 제한 · 체코·슬로바키아 고객 12만 명 영향 · 카드·ATM 사용 가능·금전적 피해 없음 · 복구 일정 미정·규제·수사기관 접촉 · 최근 Roklen·Penta Bank도 유사 장애",
        "pocStatus": "na",
        "pocLabel": "J&T Banka 대변인(마르틴 테사르) 발표 · ČTK·iDNES 12-27 18:11 CET, ČT24 12-27 17:09 UTC, TASR 12-27 19:28, CyberSIXT 17:24 UTC · 예방적 조치·공격 유형·데이터 접근 여부 미공개",
        "title": "[해외·금융] 체코 J&T Banka 사이버공격에 인터넷·모바일 뱅킹 중단…체코·슬로바키아 고객 12만 명 영향",
        "summary": "체코 민영·기업 전문은행 **J&T Banka**가 최근 수일간 사이버공격을 받아 비상 보안 조치로 **인터넷·모바일 뱅킹 접속과 거래 처리를 일시 제한**했다고 12월 27일(일) 밝혔다. 영향은 체코 본점과 슬로바키아 지점의 고객 **모두 12만 명**에 해당한다.\n\n**현재 상태** — 대변인 마르틴 테사르(Martin Tesař)는 \"고객 자금을 보호하기 위한 예방적 조치\"라며 \"서비스 운영이 안전해지는 대로 순차적으로 재개하겠다\"고 말했다. 고객의 **금전적 손실은 없었고**, **카드 결제와 ATM 출금은 계속 가능**하다. 그룹의 크로아티아·독일 은행은 이번 조치의 직접 영향권이 아니다. 은행은 규제·수사기관과 접촉 중이며 서비스 복구 일정은 제시하지 않았다.\n\n**미확인 사항** — 은행은 공격 유형(트래픽 폭주형 DDoS인지 시스템 침입인지), 시스템 진입·고객 데이터 접근 여부, 공격 주체를 밝히지 않았다. ČTK는 최근 체코 금융권에서 **Roklen**, **Penta Bank** 등 다른 금융회사도 유사한 문제를 겪었다고 전했다. Patria Finance는 영향 고객에게 로그인 정보를 변경하라고 안내했다.",
        "pocDetail": "확인된 것: J&T Banka 12-27 발표·대변인 발언, ČTK·iDNES·ČT24·TASR 보도, 인터넷·모바일뱅킹·거래 처리 일시 제한, 체코·슬로바키아 고객 12만 명, 카드·ATM 정상, 금전적 손실 없음, 규제·수사기관 접촉, 크로아티아·독일 법인 무영향, 최근 Roklen·Penta Bank 유사 장애.\n확인되지 않은 것: 공격 유형·공격자·시스템 침입 여부·고객 데이터 접근 여부, 복구 일정, DDoS와의 연관성.",
        "action": "① J&T Banka 고객은 급한 이체는 개인 banker나 고객센터로 확인하고, 은행을 사칭해 로그인 정보·인증번호를 요청하는 메시지에 주의한다. ② 은행은 온라인뱅킹 중단 중에도 자금·계좌 안전을 명확히 안내하고 복구 전 보안 점검을 완료한다. ③ 금융기관은 최근 유럽 금융권 연쇄 공격을 참고해 인터넷뱅킹 앞단 트래픽 방어와 이상 거래 탐지를 점검한다.",
        "links": [
            {"label": "ČT24 — J&T Banka čelí kyberútokům, omezila internetové i mobilní bankovnictví (2026-12-27)", "url": "https://ct24.ceskatelevize.cz/clanek/domaci/jt-banka-celi-kyberutokum-omezila-internetove-i-mobilni-bankovnictvi-380780"},
            {"label": "iDNES — J&T Banka čelí kyberútokům, omezila internetové a mobilní bankovnictví (2026-12-27 18:11)", "url": "https://www.idnes.cz/ekonomika/domaci/j-t-banka-celi-kyberutokum-omezila-internetove-a-mobilni-bankovnictvi.A261227_180851_ekonomika_remy"},
            {"label": "TASR — J&T Bank Restricts Some Services Following Cyber Attacks (2026-12-27)", "url": "https://www.tasr.sk/tasr-clanok/TASR:2026122700000244"},
            {"label": "CyberSIXT — J&T Banka cyberattack: Czech bank shuts online banking (2026-12-27 17:24 UTC)", "url": "https://cybersixt.com/originals/jt-banka-cyberattack"},
        ],
    },
    # 14. Bank of Cyprus
    {
        "id": "2026-12-28-bank-of-cyprus-suspends-web-banking-joey-insurance-apps-suspicious-activity",
        "category": "global",
        "severity": "high",
        "severityLabel": "[해외·금융] 키프로스 최대은행 Bank of Cyprus, 12-27 의심 활동 탐지 후 웹뱅킹·Joey 앱·myGenikes·myEurolife 앱·포털 일시 중단 · '사고 봉쇄'·개인정보 유출·무단 거래 징후 없음 · 모바일뱅킹·카드 정상",
        "pocStatus": "na",
        "pocLabel": "Bank of Cyprus 성명 · Cyprus Mail 12-27 11:18, CNA(cyprusbusinessnews) 11:30, Politis 13:11, ink 09:03, DPA/Yahoo 20:48 UTC · 사이버공격 연관 가능성 · 조사 중",
        "title": "[해외·금융] 키프로스은행, 의심 활동에 웹뱅킹·조이 앱·보험 서비스 일시 중단…고객 데이터 유출 징후 없어",
        "summary": "키프로스 최대 금융기관 **Bank of Cyprus**가 12월 27일(일) 보안 시스템이 탐지한 **의심 활동**이 사이버공격과 연관될 가능성이 있다며 **웹뱅킹(Web Banking), Joey 앱, 일부 보험 서비스(myGenikes 앱·myEurolife 앱·myEurolife 포털)**를 예방적으로 일시 중단했다.\n\n**은행 발표** — 은행은 사이버보안팀이 즉시 대응해 사고를 **봉쇄(contained)**했다고 밝혔다. 현재까지의 조사에서는 **개인정보 유출이나 무단 거래 징후가 확인되지 않았다**. **모바일뱅킹 앱은 정상 운영** 중이고, Joey 카드를 포함한 카드 거래도 계속 이용할 수 있다. 중단한 서비스는 필요한 보안 점검이 끝난 뒤 복구되며 시간이 걸릴 수 있다고 밝혔다.\n\n**당국·업계** — 키프로스 은행협회 대변인 안드레아스 코스투리스는 공영방송 RIK에서 진정을 호소하며 은행들이 다양한 위협에 잘 대비돼 있다고 말했고, 로그인 정보를 제3자에게 알려주지 말라고 당부했다. 공격 주체·침입 경로·영향 범위는 아직 확인되지 않았다.",
        "pocDetail": "확인된 것: Bank of Cyprus 12-27 성명, Cyprus Mail·CNA·Politis·ink·DPA 보도, 12-27 의심 활동 탐지, 웹뱅킹·Joey 앱·myGenikes·myEurolife 앱·포털 중단, 모바일뱅킹·카드(Joey 포함) 정상, 사고 봉쇄·개인정보 유출·무단 거래 징후 없음, 보안 점검 후 복구.\n확인되지 않은 것: 공격 주체·침입 경로·공격 유형, 실제 데이터 접근 여부, 복구 시점, 고객 수 영향.",
        "action": "① 키프로스은행 고객은 중단된 웹뱅킹·보험 앱 복구 공지를 공식 채널에서 확인하고, 은행을 사칭한 로그인 정보·인증번호 요청에 응하지 않는다. ② 은행·보험사는 웹·앱 서비스별 예방적 차단과 고객 안내 체계를 점검한다. ③ 복구 후에는 로그인 기록과 거래 내역을 확인한다.",
        "links": [
            {"label": "Cyprus Mail — Bank of Cyprus suspends services after suspected cyberattack (2026-12-27 11:18)", "url": "https://cyprus-mail.com/2026/12/27/bank-of-cyprus-suspends-services-after-suspected-cyberattack"},
            {"label": "Cyprus Business News — Bank of Cyprus temporarily suspends services due to possible cyberattack (2026-12-27 11:30)", "url": "https://www.cbn.com.cy/article/137776/bank-of-cyprus-temporarily-suspends-services-due-to-possible-cyberattack"},
            {"label": "Politis — Bank of Cyprus Suspends Web Banking After Detecting Possible Cyberattack (2026-12-27 13:11)", "url": "https://www.en.politis.com.cy/news/1089660/bank-of-cyprus-suspends-web-banking-after-detecting-possible-cyberattack"},
            {"label": "ink — Bank of Cyprus: Suspicious activity may be linked to cyberattack – Specific services suspended (2026-12-27 09:03)", "url": "https://ink.com/en/articles/694101/bank-cyprus-suspicious-activity-may-be-linked-cyberattack-specific-services-suspended"},
        ],
    },
    # 15. Maybank Singapore
    {
        "id": "2026-12-28-maybank-singapore-web-banking-breach-1160-customers-227000-sgd",
        "category": "global",
        "severity": "high",
        "severityLabel": "[해외·금융] 메이뱅크 싱가포르, 웹뱅킹(Maybank2u SG) 침해로 1,160명 영향·138명 계좌에서 무단 이체 총 S$22만7천 · 12-24 이상 활동 탐지·웹뱅킹 12-25부터 제한 · 전 고객 이체 한도 임시 조정·전액 환급 약속 · MAS·CSA·경찰 조사",
        "pocStatus": "na",
        "pocLabel": "Maybank Singapore 12-27 공지 · CNA 12-27 23:17(12-28 01:17 갱신), Business Times 22:49, Straits Times 23:13, MAS 성명 · 12-24 탐지·12-25 웹뱅킹 제한 · 침입 경로·공격자 미공개",
        "title": "[해외·금융] 메이뱅크 싱가포르 웹뱅킹 침해…138명 계좌서 22만7천 싱가포르달러 무단 이체, 1,160명 영향",
        "summary": "**메이뱅크 싱가포르(Maybank Singapore)**가 웹뱅킹 플랫폼 **Maybank2u SG**에 대한 사이버보안 사고를 12월 27일 공지했다. 약 **1,160명** 고객의 계좌에서 무단 활동이 있었고, 이 중 **138명**의 계좌에서 무단 자금 이체가 발생해 총 **S$227,000**(약 2억2천만 원대)이 빠져나갔다.\n\n**경위** — 은행은 **12월 24일** 일부 개인 고객 계좌에서 비정상 활동·거래를 탐지하고 즉시 **Maybank2u SG 웹뱅킹 접속을 일시 중단**했다(12월 25일부터 제한). 모든 개인·기업 고객의 FAST 이체·PayNow, 전신송금, PayNow Overseas, Scan & Pay(DuitNow) 이체 한도를 임시 조정하고 이상 거래 모니터링을 강화했다.\n\n**조치·현황** — 은행은 영향 고객에게 연락했고 무단 이체 피해를 입은 고객에게 **환급(reimburse)**하겠다고 밝혔다. 모바일뱅킹·카드·ATM·셀프서비스는 임시 조정된 한도 내에서 계속 이용할 수 있으며, 일부 지점 운영 시간을 연장했다. 싱가포르통화청(MAS)은 사고를 인지하고 메이뱅크와 조사·봉쇄·개선 및 고객 지원을 면밀히 추진 중이라며 모든 금융기관에 유사 공격 대비 강화를 당부했다. 은행은 MAS·CSA·싱가포르 경찰과 조사 중이며 침입 경로와 공격자는 공개하지 않았다.",
        "pocDetail": "확인된 것: Maybank Singapore 12-27 공지, CNA·Business Times·Straits Times 보도, 12-24 비정상 활동 탐지, 12-25부터 Maybank2u SG 웹뱅킹 제한, 1,160명 무단 활동·138명 무단 이체 S$227,000, 이체 한도 임시 조정(FAST·PayNow·전신·PayNow Overseas·DuitNow), 환급 약속, 모바일·카드·ATM 정상, MAS·CSA·경찰 조사, MAS 금융기관 경계 당부.\n확인되지 않은 것: 침입 경로·취약점, 공격자, 웹뱅킹 복구 일정, 1,160명 중 추가 피해 여부, 고객 데이터·자격증명 접근 여부.",
        "action": "① 싱가포르 메이뱅크 고객은 계좌 거래 내역을 확인하고 의심 거래는 즉시 신고한다. ② '디지털 뱅킹 복구'를 사칭해 비밀번호·OTP를 요청하는 메시지에 속지 않는다. ③ 은행·금융기관은 웹뱅킹 세션·이체 한도·이상 거래 탐지를 점검하고, 해외 금융권 연쇄 침해를 참고해 단계적 추가 인증을 검토한다.",
        "links": [
            {"label": "Maybank Singapore — Update on Temporary Banking Service Disruption and Restrictions (2026-12-27)", "url": "https://www.maybank2u.com.sg/en/personal/about_us/important-notices/2026/update-temporary-unavailability-maybank2u-online-banking.page"},
            {"label": "CNA — Maybank Singapore hit by cyber breach; S$227,000 in unauthorised fund transfers detected (2026-12-27)", "url": "https://www.channelnewsasia.com/singapore/maybank-cyber-breach-227000-unauthorised-fund-transfers-6738401"},
            {"label": "The Business Times — Maybank2u SG hit by cyberattack; 1,160 customers affected (2026-12-27 22:49)", "url": "https://www.businesstimes.com.sg/companies-markets/banking-finance/maybank-singapore-hit-cyberattack-unauthorised-fund-transfers-total-s227000"},
            {"label": "The Straits Times — Maybank Singapore hit by cyberattack; unauthorised fund transfers total $227,000 (2026-12-27 23:13)", "url": "https://www.straitstimes.com/singapore/maybank-singapore-hit-by-cyberattack-unauthorised-fund-transfers-total-227000"},
        ],
    },
    # 16. New Zealand Police
    {
        "id": "2026-12-28-new-zealand-police-riod-third-party-system-christmas-eve-attack",
        "category": "global",
        "severity": "high",
        "severityLabel": "[해외·공공] 뉴질랜드 경찰, 크리스마스 이브(12-24) 외부 업체 제공 시스템에서 의심 활동 탐지·시스템 종료·공격 봉쇄 · '공격자 일부 정보 확보' 파악 · 핵심 운영 시스템 무영향 · RNZ \"대상은 실시간 정보 운영 시스템 RIOD\" · 업체·공격자 미공개",
        "pocStatus": "na",
        "pocLabel": "뉴질랜드 경찰 CIO 매트 윈터 성명 · RNZ 2026-12-27 16:41 NZDT(12-27 12:41 KST), hacked.com 12-27 09:35 UTC, newswire.co.nz · 시스템명 비공식(RNZ 보도)·피해 정보 종류 미확인",
        "title": "[해외·공공] 뉴질랜드 경찰, 크리스마스 이브 외부 업체 운영 시스템 공격…일부 정보 유출 가능성",
        "summary": "**뉴질랜드 경찰**이 크리스마스 이브인 **12월 24일** 경찰이 이용하는 외부 업체 제공 시스템에서 의심 활동을 탐지하고 해당 시스템을 종료해 공격을 봉쇄했지만, 공격자들이 그 사이 **일부 정보를 확보했을 가능성**이 있다고 밝혔다. RNZ가 12월 27일(일) 보도했다.\n\n**경찰 발표** — 경찰 최고정보책임자(CIO) **매트 윈터(Matt Winter)**는 \"업체가 경찰 사이버보안센터와 함께 대상 시스템을 종료하고 공격을 봉쇄했다. 공격을 조기에 막았다고 보지만 그동안 공격자가 일부 정보를 확보한 것으로 보인다\"며 \"확인 중이며 정보의 성격을 파악하고 있다. 경찰의 핵심 운영 시스템은 영향받지 않았다\"고 말했다.\n\n**대상 시스템** — RNZ는 이 시스템이 **실시간 정보 운영 배치 시스템(RIOD, Real-time Intelligence Operational Deployment)**으로 이해하고 있다고 전했다. 경찰 공개 문서는 RIOD를 \"상황 인식 제고와 계획·협업을 위한 단일 진실 원천 기반 공통 운영 상황판\"이자 \"새로운 이슈·위험·추세를 파악·감독하는 핵심 도구\"로 설명한다. 윈터는 시스템명과 업체명을 밝히지 않았고, 피해 정보의 종류·규모·민감도와 공격 주체, 침입 경로도 공개되지 않았다. 경찰·국가안보 담당 장관 마크 미첼은 \"사이버 공격은 계속되는 위협이며 경찰이 신속히 봉쇄했다고 확신한다\"고 말했다.",
        "pocDetail": "확인된 것: 뉴질랜드 경찰 CIO 매트 윈터 성명, RNZ 12-27 보도, 12-24 의심 활동→업체·경찰 사이버보안센터가 시스템 종료·공격 봉쇄, 공격자 일부 정보 확보 가능성, 핵심 운영 시스템 무영향, RNZ가 RIOD로 이해, 장관 마크 미첼 발언.\n확인되지 않은 것: 시스템명·업체명(경찰 미확인), 확보된 정보의 종류·규모·민감도, 공격 주체·침입 경로, 시스템 복구 여부, 피해자(시민·경찰관) 범위.",
        "action": "① 뉴질랜드 경찰에 정보를 제공한 사람은 경찰·정부기관을 사칭한 연락에 주의하고 공식 채널로 확인한다. ② 공공기관은 외부 업체 운영 시스템의 접근 권한·데이터 최소화·공급망 계약 조항을 점검한다. ③ 경찰은 12-24 이후 해당 시스템 접속 기록과 공격자 확보 가능 정보 범위를 확인해 공개한다.",
        "links": [
            {"label": "RNZ — Hackers 'retrieve information' in attack on police system (2026-12-27 16:41 NZDT)", "url": "https://www.rnz.co.nz/news/crime-and-justice/3372393/hackers-retrieve-information-in-attack-on-police-system"},
            {"label": "hacked.com — New Zealand Police suspect data theft in Christmas Eve attack (2026-12-27 09:35 UTC)", "url": "https://hacked.com/news/new-zealand-police-christmas-eve-cyberattack/"},
            {"label": "newswire.co.nz — New Zealand Police hack, what is known about the attack (2026-12-28)", "url": "https://newswire.co.nz/2026/12/new-zealand-police-hackers-supplier-system-christmas-eve/"},
        ],
    },
    # 17. Mistral AI Vibe
    {
        "id": "2026-12-28-mistral-ai-vibe-sandboxes-nov3-4-intrusion-github-code-credentials",
        "category": "global",
        "severity": "medium",
        "severityLabel": "[해외·AI] 프랑스 미스트랄 AI, 'Vibe' 샌드박스 11-03~04 생성분에 외부 침입 확인 · GitHub 소스코드·업로드 파일·Vibe 세션 내용·이력 노출 가능 · 12-24 고객 이메일 통지·12-27 언론 보도 · 무단 접근 차단·자격증명 교체 권고 · 공개 성명·영향 규모 없음",
        "pocStatus": "na",
        "pocLabel": "Mistral AI 고객 이메일 12-24(Fuites Infos·Cyberattaque.org 입수) · ActuIA 12-27 15:58 UTC, CyberSIXT 12:32 UTC, hacked.com 16:11 UTC, TMC Insight 13:53 UTC · 11-03~04 생성 샌드박스 한정·Vibe Code Web은 GitHub 토큰 보유",
        "title": "[해외·AI] 미스트랄 AI 'Vibe' 샌드박스 침해…11월 3~4일 작업 환경의 GitHub 코드·업로드 파일·세션 이력 노출 가능",
        "summary": "프랑스 AI 기업 **미스트랄 AI(Mistral AI)**가 코딩·업무 비서 **Vibe**(옛 Le Chat) 이용자에게 보낸 **12월 24일** 이메일을 통해, **11월 3~4일** 생성된 임시 작업공간(**샌드박스**) 일부에 신원 미상의 제3자가 무단 접근한 사실을 조사로 확인했다고 알렸다. 프랑스 매체 Fuites Infos·Cyberattaque.org가 통지를 입수해 12월 27일 보도했다.\n\n**범위** — 샌드박스는 Vibe Code·Vibe Work가 작업을 수행하는 동안 임시로 생성했다가 삭제하는 격리된 클라우드 환경이다. 침해 시점에 활성화돼 있던 **11월 3~4일 생성 샌드박스 일부**만 영향받았고, 그 이전·이후 생성분이나 11월 4일 이후 Vibe와 공유한 정보는 영향이 없다고 회사는 설명했다. 다만 \"각 샌드박스에 어떤 데이터가 있었는지, 실제로 무엇이 복사됐는지 정확히 확인할 수 없다\"고 밝혔다.\n\n**노출 가능 데이터** — 이용 방식에 따라 ▲**GitHub 저장소 소스코드** ▲Vibe에 업로드한 파일 ▲**Vibe 세션 내용과 대화 이력** 등이 포함될 수 있다. 회사는 이미 무단 접근을 차단하고 인프라 보안을 강화했으며, 영향 이용자에게 해당 환경에 있던 비밀번호·키·토큰을 교체하고 계정의 이상 활동을 확인하라고 권고했다. 미스트랄 문서에 따르면 **Vibe Code Web 샌드박스는 선택한 저장소에 코드를 푸시할 수 있는 GitHub 액세스 토큰**을 기본으로 보유한다. 미스트랄은 공개 성명이나 보안 공지를 내지 않았고, 영향 이용자 수와 침입 경로는 알려지지 않았다.",
        "pocDetail": "확인된 것: Mistral AI 12-24 고객 이메일(Fuites Infos·Cyberattaque.org 입수), ActuIA·CyberSIXT·hacked.com·TMC Insight 12-27 보도, 11-03~04 생성 샌드박스 일부 무단 접근, 가능 데이터(GitHub 소스코드·업로드 파일·Vibe 세션 내용·이력), 이전·이후 샌드박스 및 11-04 이후 공유 정보 무영향, 접근 차단·자격증명 교체 권고, Vibe Code Web GitHub 토큰 보유.\n확인되지 않은 것: 영향 이용자 수, 침입 경로·시점·발견일, 실제 복사·유출 여부, GitHub 토큰 악용 여부, 공격 주체. 미스트랄 공개 성명·보안 공지 없음.",
        "action": "① 11월 초 Vibe 샌드박스를 사용한 개발자는 GitHub 토큰·API 키·비밀번호를 교체하고, GitHub 설정에서 Mistral 앱 권한과 11월 3일 이후 생성된 브랜치·푸시를 점검한다. ② Vibe 샌드박스에는 운영 비밀정보 대신 최소 권한의 테스트 자격증명만 넣는다. ③ 기업은 AI 코딩 에이전트 샌드박스에 자동 부여되는 토큰의 범위·만료·회수 정책을 점검한다.",
        "links": [
            {"label": "ActuIA — Mistral AI warns some Vibe users of an intrusion in early November (2026-12-27 15:58 UTC)", "url": "https://www.actuia.com/en/news/mistral-ai-warns-some-vibe-users-of-an-intrusion-in-early-november/"},
            {"label": "CyberSIXT — Mistral AI data breach: intruder reached Vibe coding sandboxes (2026-12-27 12:32 UTC)", "url": "https://cybersixt.com/originals/mistral-ai-vibe-data-breach"},
            {"label": "hacked.com — Mistral Vibe security notice covers November 3 and 4 sandboxes (2026-12-27 16:11 UTC)", "url": "https://hacked.com/news/mistral-vibe-sandbox-access-notification/"},
            {"label": "TMC Insight — Vibe Sandbox Breach May Have Exposed Mistral AI Users' Code (2026-12-27 13:53 UTC)", "url": "https://insight.tmcnet.com/insight/vibe-sandbox-breach-may-have-exposed-mistral-ai-users-code-f230ec"},
        ],
    },
    # 18. Freshdesk
    {
        "id": "2026-12-28-freshdesk-production-database-breach-support-tickets-credentials",
        "category": "global",
        "severity": "medium",
        "severityLabel": "[해외·공급망] 상담·헬프데스크 SaaS 'Freshdesk', 12-20~21 운영 DB 무단 접근·쿼리 조회 확인 · 지원 티켓 제목·본문·대화 일부와 인증·비밀 정보 접근 가능 · 로그로 반출 범위 특정 불가 → '유출됐을 수 있음' 전제 권고 · 영향 기업 수 미공개",
        "pocStatus": "na",
        "pocLabel": "Freshworks 'Freshdesk Security Notification - FAQ' 12-23 17:48 갱신 · BreachHistory 12-27 12:32 UTC, French Breaches 17:57 UTC · 12-20~21 인지·취약점 조치·조사 중 · 데이터 공개 유출 증거 없음",
        "title": "[해외·공급망] 헬프데스크 'Freshdesk' 운영 DB 침해…고객 지원 티켓 내용·인증 정보 접근 가능",
        "summary": "상담·헬프데스크 SaaS **Freshdesk**를 운영하는 **프레시웍스(Freshworks)**가 지난 **12월 20~21일** 공격자가 Freshdesk 환경의 **운영 데이터베이스**에 무단 접근해 고객 정보를 조회하는 쿼리를 실행한 사실을 확인했다고 고객 FAQ(12월 23일 갱신)를 통해 밝혔다. 12월 27일 들어 이 사고를 다루는 보도가 이어졌다.\n\n**확인된 내용** — 프레시웍스는 발견 즉시 취약점을 조치하고 조사에 착수했다. 접근·복사됐을 수 있는 정보는 ① **자격증명·비밀 정보**(고객 데이터 및 인증 관련 정보 — API 키·상담원 비밀번호) ② **고객 콘텐츠**(주로 지원 티켓 제목·본문, 일부는 연결된 대화) 두 가지다. 회사는 \"로그가 쿼리가 반환한 데이터의 전체 내용을 담지 않아 정확한 레코드·규모를 독립적으로 판단할 수 없다\"며 \"접근된 정보는 유출됐을 수 있다고 간주하라\"고 권고했다. 데이터가 공개 유출됐다는 증거는 아직 없다.\n\n**권고 조치** — Freshdesk 관리자·상담원은 로그인 비밀번호를 새롭고 고유한 값으로 바꾸고, 연동된 제3자 앱·웹훅·자동화 규칙이 쓰는 **API 키를 재발급**하며, 모든 상담원 계정에 **2단계 인증(2FA)**을 강제하고, 역할·권한 변경·대량 티켓 내보내기·비정상 API 사용 같은 이상 활동을 점검해야 한다. 피해 기업 수, 침입 경로, 공격 주체, 접근 기간은 공개되지 않았다.",
        "pocDetail": "확인된 것: Freshworks 12-23 FAQ(12-20~21 운영 DB 무단 접근 인지, 취약점 조치, 두 범주 — 자격증명·비밀 정보/티켓 제목·본문·일부 대화, 로그 한계로 규모 특정 불가, 공개 유출 증거 없음, API 키·비밀번호 재설정·2FA 권고), BreachHistory·French Breaches 12-27 보도, Pigment(프랑스)는 자사 계정 비대상 통보 받아 종결.\n확인되지 않은 것: 영향 고객사·개인 수, 침입 경로·취약점 상세, 접근 기간, 실제 반출 여부, 결제 카드·첨부파일 접근 여부, 공격 주체.",
        "action": "① Freshdesk를 쓰는 기업은 상담원 비밀번호·API 키를 교체하고 연동 자동화를 재확인하며 2FA를 강제한다. ② 고객은 기존 상담 내용을 정확히 인용하는 메시지도 진위를 공식 채널로 확인한다(실제 티켓 내용을 악용한 표적 피싱 가능). ③ 상담 티켓에 비밀번호·주민번호·카드번호 같은 민감정보를 남기지 않도록 마스킹·보관 정책을 점검한다.",
        "links": [
            {"label": "Freshdesk Support — Freshdesk Security Notification - FAQ (2026-12-23 갱신)", "url": "https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq"},
            {"label": "BreachHistory — Freshdesk Data Breach: Support Tickets and Credentials at Risk (2026-12-27 12:32 UTC)", "url": "https://breachhistory.com/blog/freshdesk-data-breach-december-2026"},
            {"label": "French Breaches — Freshdesk hacked: exchanges with customers at risk (2026-12-27 17:57 UTC)", "url": "https://frenchbreaches.com/en/blog/freshworks-freshdesk-cyberattack-customer-data-leak-france"},
        ],
    },
    # 19. Kraków update
    {
        "id": "2026-12-28-krakow-city-hall-cyberattack-dec27-internet-disconnected-mkrakow-day4",
        "category": "global",
        "severity": "medium",
        "severityLabel": "[후속·해외] 폴란드 크라쿠프 시청, 12-23~24 공격 후 CSIRT NASK 협의로 인터넷망 분리 · 암호화·대량 파괴 미확인·데이터 통제 유지 · 대부분 시스템은 기술적으로 정상, 예방 조치로 서비스 중단 · mKraków 기간권·주차·시간표 지속 장애, 12-28 월요일부터 승차권 검증 시 구매 확인서 허용 · 개인정보 포함 여부 미확정",
        "pocStatus": "na",
        "pocLabel": "크라쿠프시 공식 공지 12-27(351190·351193), TVP World 12-27 12:49 CET, Portal Samorządowy 12-27 · CSIRT NASK·경찰 중앙사이버범죄수사국 협력 · 피해 범위·복구 시점 미정",
        "title": "[후속·해외] 크라쿠프 시청, CSIRT NASK 협의로 인터넷망 분리…28일 월요일에도 대부분 시민 서비스 중단",
        "summary": "폴란드 **크라쿠프 시청(Urząd Miasta Krakowa)**이 12월 23~24일 정보통신 인프라 사이버공격으로 대부분의 전자 서비스가 중단된 가운데, **12월 27일(일)** 공식 공지를 내고 **CSIRT NASK와 협의해 데이터 보호를 위해 시청 인프라를 인터넷에서 분리**했다고 밝혔다. 장애는 12월 28일 월요일과 다음 주까지 이어질 전망이다.\n\n**현재 상황** — 시청은 \"지금까지 시스템에 저장된 데이터의 암호화나 대량 파괴는 확인되지 않았고, 격리된 인프라에 대한 운영 통제와 데이터 접근권을 유지하고 있다\"며 \"대부분의 정보시스템은 기술적으로 정상이며, 일시적 사용 불가는 주로 예방 조치 때문\"이라고 설명했다. 위기대응팀이 CSIRT NASK와 경찰(중앙사이버범죄수사국)과 협력 중이다. 문서·증명서·결정 발급, 현금창구 결제, 이메일·전화 응대가 제한되며 시민에게 방문을 긴급한 일로 제한해 달라고 요청했다.\n\n**mKraków·교통** — mKraków 앱에서는 **Karta Krakowska·KKR3+·기간권 구매 및 검증·실시간 운행정보**가 동작하지 않는다. 시는 **12월 28일 월요일부터** 검표 시 기간권 구매 확인 이메일이나 은행 거래 내역 확인서를 보여주면 된다고 안내했고, 새 기간권은 전자 승객 계좌(EKP)나 정류장 발매기에서 살 수 있다. **개인정보가 포함됐는지는 아직 확정되지 않아** 개인정보보호책임자(iod)와 함께 분석 중이다.",
        "pocDetail": "확인된 것: 크라쿠프시 공지 12-27, TVP World·Portal Samorządowy 보도, 12-23~24 공격, CSIRT NASK 협의 후 인터넷 분리, 암호화·대량 파괴 미확인·운영 통제·데이터 접근 유지, 대부분 시스템 기술적 정상·예방 조치로 중단, mKraków 기간권·주차·시간표 등 장애, 12-28부터 구매 확인서로 검표 대체, EKP·발매기 판매, 개인정보 포함 여부 미확정.\n확인되지 않은 것: 공격 주체·침입 경로, 개인정보 유출 여부·범위, 전체 복구 시점, 피해 시민 수.",
        "action": "① 크라쿠프 거주·방문자는 급한 용무 아니면 시청 방문을 미루고 krakow.pl 공지를 확인한다. ② mKraków 기간권 이용자는 구매 확인 이메일·계좌 거래 내역을 준비한다. ③ 시청 등 지방정부는 사고 시 인터넷 분리·오프라인 업무 연속성 계획과 시민 소통 채널을 점검한다.",
        "links": [
            {"label": "크라쿠프시 — Cyberatak na Urząd Miasta Krakowa – informacje o funkcjonowaniu urzędu od 28 grudnia (2026-12-27)", "url": "https://krakow.pl/aktualnosci/351190%2C29%2Ckomunikat%2Ccyberatak_na_urzad_miasta_krakowa___informacje_o_funkcjonowaniu_urzedu_od_28_grudnia_i_dostepnosci_uslug_miejskich.html"},
            {"label": "크라쿠프시 — Ograniczenia w funkcjonowaniu aplikacji mKraków – jak okazać bilet okresowy? (2026-12-27)", "url": "https://krakow.pl/aktualnosci/351193,1912,komunikat,ograniczenia_w_funkcjonowaniu_aplikacji_mkrakow___jak_okazac_bilet_okresowy_.html"},
            {"label": "TVP World — Krakow City Hall services still offline following cyberattack (2026-12-27 12:49 CET)", "url": "https://tvpworld.com/97246078/krakow-city-hall-services-offline-following-christmas-cyberattack"},
            {"label": "Portal Samorządowy — Po cyberataku na Urząd Miejski, mieszkańców Krakowa czekają utrudnienia (2026-12-27 19:01)", "url": "https://www.portalsamorzadowy.pl/smart-city/po-cyberataku-na-urzad-miejski-mieszkancow-krakowa-czekaja-utrudnienia,689877.html"},
        ],
    },
]


def main():
    for item in NEW_ITEMS:
        item["date"] = DATE

    path = os.path.join(DATA, f"{DATE}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(NEW_ITEMS, f, ensure_ascii=False, indent=1)
        f.write("\n")

    index_path = os.path.join(DATA, "index.json")
    with open(index_path, encoding="utf-8") as f:
        idx = json.load(f)
    if DATE in idx:
        idx.remove(DATE)
    idx.insert(0, DATE)
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"wrote {path}: {len(NEW_ITEMS)} items; index dates: {len(idx)}")


if __name__ == "__main__":
    main()
