#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 (금) 07:00 모닝 브리핑용 보안 동향 데이터 생성.
조사 창: 2026-12-10 22:00 KST ~ 2026-12-11 07:00 KST (및 12/10 파일 미수록 보완 1건)
"""
import json, os

DATE = "2026-12-11"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")

items = [
    {
        "id": "2026-12-11-cisa-kev-four-panos-iis-teamcity-fortinet",
        "date": DATE,
        "category": "vuln",
        "severity": "critical",
        "severityLabel": "CISA KEV 4건 추가(12/10) — **Windows IIS CVE-2026-105519**(경로 동등성 오해석, ASP.NET Forms 인증 구성 시 무인증 RCE) · **JetBrains TeamCity CVE-2026-136858**(빌드 에이전트 탈취) · **Fortinet FortiAnalyzer/Manager CVE-2026-147577**(무인증 관리자 명령 실행) · Palo Alto PAN-OS CVE-2026-0342(SAML 서명 검증) · 3건은 **연방기관 12/13 시한**·포렌식 트리아지 의무",
        "pocStatus": "exploited",
        "pocLabel": "CISA가 '실제 악용 근거'를 들어 등재(12/10) · TeamCity는 12/2 공개 하루 만에 악용 관측 · NemesIIS(CVE-2026-142748)는 같은 날 '랜섬웨어 캠페인 사용' 플래그가 Unknown→Known으로 수정 · 공개 PoC는 TeamCity·Fortinet 모두 존재",
        "title": "CISA, 하루 만에 KEV 4건 추가…Windows IIS 무인증 RCE·TeamCity 빌드 에이전트 탈취·FortiAnalyzer 무인증 관리자 명령",
        "summary": "미국 CISA가 12월 10일(현지) 실제 악용이 확인된 취약점 4건을 KEV(Known Exploited Vulnerabilities) 카탈로그에 추가했다. 시각은 **12/10 15:13 UTC(한국 12/11 00:13) 3건**과 **12/10 21:13 UTC(한국 12/11 06:13) 1건**으로, 브리핑 시점 기준 6시간 안에 들어온 등재다. 하루 전(12/9) 6건 등재에 이어 이틀 연속 4건 이상이 올라온 셈이다.\n\n**① CVE-2026-105519 (Microsoft Windows IIS)** — 경로 동등성(path equivalence, CWE-41)을 잘못 해석하는 결함으로, 인증 없이 네트워크 너머에서 코드를 실행할 수 있다. 성공 조건은 '영향받는 애플리케이션이 ASP.NET Forms 인증과 구성 기반 접근 제한을 보호 엔드포인트에 함께 쓰는 경우'다. 즉 NemesIIS(CVE-2026-142748)와 같은 IIS·ASP.NET 계열에서 이틀 연속 실제 악용 결함이 나온 것이다. 연방기관 시한 12/13, **포렌식 트리아지 의무**가 붙었다.\n\n**② CVE-2026-136858 (JetBrains TeamCity On-Premises)** — 빌드 에이전트 등록 절차에서 사용자 제어 키를 통한 인가 우회(CWE-639). 인증되지 않은 원격 공격자가 정식 빌드 에이전트를 사칭·탈취할 수 있고, 그러면 빌드 가로채기, 빌드 시크릿 접근, 빌드 결과·아티팩트 변조까지 가능하다. CVSS 9.1로 평가됐고, 12월 2일 공개 하루 만에 악용이 관측됐다. 시한 12/13, 포렌식 트리아지 의무. CI/CD 파이프라인이 곧 배포 권한인 조직에 가장 위험한 유형이다.\n\n**③ CVE-2026-147577 (Fortinet FortiAnalyzer·FortiManager)** — 부적절한 인증 처리로, 인증 없이 조작된 HTTP/HTTPS 요청만으로 장비에서 **관리자급 명령**을 실행할 수 있다. 벤더 공지 FG-IR-26-290. 시한 12/13, 포렌식 트리아지 의무. 주의할 점은 **KISA 보호나라의 12/10 'Fortinet 제품 보안 업데이트 권고'가 이 건을 담고 있지 않다**는 것이다. 그 권고문은 CVE-2026-126260(SSRF, FortiAnalyzer·FortiManager 7.4→7.4.12 / 7.6→7.6.8 / 8.0.0→8.0.1)만 다룬다. 국내에서는 아직 CVE-2026-147577 공지가 확인되지 않는다.\n\n**④ CVE-2026-0342 (Palo Alto Networks PAN-OS)** — SAML 인증에서 암호 서명 검증을 잘못하는 결함(CWE-347). 인증 없이 서비스 거부를 일으키거나, 방화벽이 내부 서비스로 임의 요청을 보내게 만들 수 있다. 시한은 12/24로 다른 3건보다 여유가 있고, 포렌식 트리아지 의무는 없다.\n\n같은 날 CISA는 **NemesIIS(CVE-2026-142748)의 '랜섬웨어 캠페인 사용 여부'를 Unknown→Known으로 수정**했다(12/10 20:13 UTC). 대량 악용이 랜섬웨어 전 단계 정찰·영속화와 결합돼 있다는 신호다.",
        "pocDetail": "CISA KEV 등재 시각과 시한은 카탈로그 스냅샷과 변경 로그(0dayNews KEV change log)로 교차 확인했다. TeamCity 악용은 공개(12/2) 하루 만에 시작됐고, 취약점 자체는 인증 없이 빌드 에이전트 자격증명을 장악하는 구조라 '패치 전 침해 여부'가 핵심이다. CISA가 이 3건에 포렌식 트리아지를 붙인 이유도 같은 맥락이다 — 패치 여부만 확인하고 끝내면 이미 탈취된 빌드 시크릿·에이전트 키가 남는다.\n\nFortiAnalyzer·FortiManager는 관리 인터페이스가 인터넷에 노출된 사례가 적지 않고, 로그·정책 관리 서버라는 특성상 장악되면 조직 전체의 탐지·감사 기록을 조작할 수 있다. PAN-OS CVE-2026-0342는 SAML 인증 경로라 SSO를 붙인 방화벽·관리 콘솔이 대상이다.",
        "action": "① 자산 인벤토리에서 **IIS+ASP.NET Forms 인증 구성**(사내 그룹웨어·전자결재·RD Web 등)을 먼저 뽑아 12월 Windows 보안 업데이트를 적용하고, 패치 전 접근 로그에서 비정상 경로 요청을 확인한다. ② TeamCity On-Premises는 12/2 이후 빌드 에이전트 등록 로그를 검토하고, 의심 시 **빌드 시크릿·에이전트 자격증명·배포 토큰을 전면 교체**한다. 패치만으로는 탈취된 키가 되돌아오지 않는다. ③ FortiAnalyzer·FortiManager는 관리 포트를 외부에서 차단했는지 확인하고 FG-IR-26-290 수정 버전을 적용한다. KISA 권고(CVE-2026-126260)만 보고 '조치 완료'로 판단하지 말 것. ④ PAN-OS는 SAML 인증을 쓰는 관리 인터페이스부터 12/24 전 적용하고, 내부 서비스로 향하는 비정상 요청 흔적을 점검한다. ⑤ 네 건 모두 '탐지 → 패치 → 자격증명 교체' 순서로 처리하고, KEV 시한(12/13)을 내부 SLA에 맞춰 앞당긴다.",
        "links": [
            {"label": "CISA — CISA Adds Four Known Exploited Vulnerabilities to Catalog (12/10)", "url": "https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog"},
            {"label": "CISA — Known Exploited Vulnerabilities Catalog (CVE-2026-105519·136858·147577·0342 상세·시한)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"},
            {"label": "Fortinet PSIRT — FG-IR-26-290 (CVE-2026-147577)", "url": "https://fortiguard.com/psirt/FG-IR-26-290"},
            {"label": "Palo Alto Networks — CVE-2026-0342 보안 권고", "url": "https://security.paloaltonetworks.com/CVE-2026-0342"},
            {"label": "KISA 보호나라 — Fortinet 제품 보안 업데이트 권고 (12/10, CVE-2026-126260만 수록)", "url": "https://www.boho.or.kr/kr/bbs/view.do?searchCnd=&bbsId=B0000133&searchWrd=&menuNo=205020&pageIndex=1&categoryCode=&nttId=73310"},
            {"label": "KEV 변경 로그 — 12/10 등재 4건·NemesIIS 랜섬웨어 플래그 변경", "url": "https://0daynews.com/kev-changes/"},
            {"label": "NVD — CVE-2026-105519", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-105519"},
            {"label": "NVD — CVE-2026-136858", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-136858"}
        ]
    },
    {
        "id": "2026-12-11-nemesiis-3247-servers-persistence-webshell-followup",
        "date": DATE,
        "category": "vuln",
        "severity": "critical",
        "severityLabel": "[후속] NemesIIS(CVE-2026-142748) — Huntress 집계 **3,247대 서버·약 2,945개 조직**(12/10 21:16 UTC) · 10분에 100대씩 새로 침해 · **패치 후에도 남는 영속 웹셸**(`_vti_<6hex>.aspx`) · CISA '랜섬웨어 캠페인 사용' 플래그 · Check Point 30시간 62.5만 건 시도·전 세계 조직 11%",
        "pocStatus": "exploited",
        "pocLabel": "Huntress 12/10 21:16 UTC 3,247대·2,945개 조직·1,656개 파트너 · 12/10 15:40~15:50 UTC 10분 사이 약 100대 신규 침해 파동 · Field Effect 웹셸·certutil·PowerShell 페이로드 관측 · Check Point 첫 30시간 625,000건 이상 시도",
        "title": "[후속] NemesIIS, 3,247대까지 확산…패치해도 남는 '키 박은 웹셸'과 파일리스 로더",
        "summary": "12/10 22시 회차에서 2,261대(12/10 02:30 UTC)로 전했던 NemesIIS(CVE-2026-142748) 악용 규모가 **3,247대 서버·약 2,945개 조직(1,656개 파트너)**으로 늘었다(12/10 21:16 UTC, 한국 12/11 06:16). 증가 속도는 줄지 않아 12/10 15:40~15:50 UTC 10분 동안에만 약 100대가 새로 침해됐다. Check Point는 모니터링 첫 30시간에 62만5,000건 이상의 악용 시도를 관측했고 전 세계 조직의 약 11%가 영향권에 들었다고 밝혔다. 특히 **APAC 정부 웹사이트를 겨냥한 ASPX 웹셸 배포 시도**가 확인됐다.\n\n가장 중요한 변화는 **패치해도 사라지지 않는 침해**다. Huntress는 공격자들이 IIS 설정에서 쓰기 가능한 폴더를 찾아 `aspnet_client`, `system_web`, `Config`, `App_Start` 같은 하위 폴더에 **`_vti_<6자리 hex>.aspx` 형태의 키 박은 웹셸**을 떨어뜨리는 사례를 확인했다. 이 파일은 디스크에 남기 때문에 .NET Framework 패치를 적용하고 IIS를 재시작해도 그대로 살아 있고, 요청이 오면 다시 실행된다. Huntress는 단순 탐색(`whoami`)에서 **인메모리 웹셸·파일리스 로더**로 도구가 고도화됐다고 밝혔다.\n\nField Effect는 12/10 06:00 UTC 기준 페이로드 전달 수법 4가지를 추가로 공개했다. `certutil.exe`로 45.248.9[.]172에서 실행 파일을 받아 `C:\\Windows\\Temp`에서 실행, Base64 조각을 반복 명령으로 옮겨 외부 다운로드 없이 실행, 45.86.68[.]64에서 PowerShell 스크립트를 받아 메모리 실행, Filebin에 올린 스크립트를 `C:\\Windows\\Temp`에서 실행하는 방식이다. 한 서버에서는 저장된 Wi-Fi 프로필 열람과 C# 코드 컴파일이 관측됐다. IIS 설정 파일 수집과 도메인 계정·호스트 열거도 함께 나타나 측면 이동 준비 정황이 보인다.\n\n국내 관점: KISA는 12/9 Microsoft 정기 업데이트 권고에서 이 결함과 영향 버전을 안내했고, 12/10 19시 회차에서 전한 '국내 노출 최소 1만 2,000대' 추정은 그대로 유효하다. CISA는 12/10 NemesIIS를 **'랜섬웨어 캠페인에 사용됨'**으로 표시를 바꿨다.",
        "pocDetail": "탐지 지표를 정리하면 이렇다. ① 애플리케이션 웹 루트와 하위 폴더에 2026-12-08 이후 생성·수정된 .aspx 파일, 특히 `w` + 8자리 hex 또는 `_vti_` + 6자리 hex 이름. ② `C:\\Windows\\Temp`의 `svc.exe`, `p.ps1`, `s.b64`, 복사본 `svchost.exe`. ③ IIS 워커(`w3wp.exe`) 또는 그 자식 프로세스가 띄운 `certutil.exe -decode/-urlcache`, PowerShell, `cmd.exe /c` 체인. ④ IIS 설정의 physicalPath를 읽는 `findstr` 실행. ⑤ IIS 서버에서 filebin[.]net 등 파일 공유 서비스로 향하는 비정상 요청, 45.248.9[.]172·45.86.68[.]64로의 연결. ⑥ 컴파일러 도달 요청마다 `vbc.exe`가 두 번 뜨는 패턴(전 회차 Huntress 지표).\n\n웹셸은 '취약점'이 아니라 '이미 심어진 파일'이므로 제거·격리·재구축 판단이 별도로 필요하다. machineKey 등 ASP.NET 키를 탈취당했다면 패치 후에도 위조 요청이 통한다(12/10 22시 회차에서 다룬 IIS2Bleed·machineKey 이슈와 같은 결).",
        "action": "① 12월 .NET Framework 업데이트를 적용하고 **반드시 재시작**한다. ② 패치와 별개로 웹 루트·하위 폴더 전체에서 12/8 이후 생성된 .aspx를 수집·검사하고, 의심 파일이 있으면 서버 침해로 간주해 격리·포렌식·재구축 순서로 처리한다. ③ w3wp.exe 계열이 certutil·PowerShell을 실행하지 못하도록 차단 정책을 적용하고 위 IOC IP·도메인을 차단한다. ④ IIS 앱풀 계정 권한을 최소화하고, 웹 루트 쓰기 권한을 제거한다(웹셸은 '쓰기 가능한 폴더'를 찾아 떨어진다). ⑤ machineKey·앱풀 자격증명·DB 연결 문자열을 교체한다. ⑥ 인터넷 노출 IIS·ASP.NET 서버 목록을 만들어 노출 축소·WAF 룰(`/default.aspx` 스캔, .aspx POST 패턴)을 적용한다.",
        "links": [
            {"label": "Huntress — NemesIIS exploitation (12/10 21:16 UTC 3,247대·영속 웹셸)", "url": "https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet"},
            {"label": "Field Effect — Mass exploitation of NemesIIS: 웹셸·certutil·PowerShell 페이로드(12/10 06:00 UTC 갱신)", "url": "https://fieldeffect.com/blog/mass-exploitation-nemesiis-cve-2026-142748"},
            {"label": "Check Point Research — 30시간 62.5만 건 시도·전 세계 조직 11%, APAC 정부 표적", "url": "https://blog.checkpoint.com/security/check-point-research-observed-mass-exploitation-attempts-of-nemesiis-cve-2026-142748"},
            {"label": "SANS ISC — NemesIIS 허니팟 관측(Infocon yellow)", "url": "https://isc.sans.edu/diary/33600"},
            {"label": "KISA 보호나라 — Microsoft 제품 보안 업데이트 권고(12/9)", "url": "https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=73307"},
            {"label": "NVD — CVE-2026-142748", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-142748"}
        ]
    },
    {
        "id": "2026-12-11-us-cyber-command-two-networks-foreign-adversary",
        "date": DATE,
        "category": "global",
        "severity": "high",
        "severityLabel": "美 사이버사령부 내부 업무망 2곳, 외국 적대세력에 침입(NBC·로이터, 12/10) · 배후·피해 규모 미확인 · 공군 소프트웨어 배포 플랫폼 '플랫폼 원' 접근 제한 · 중국산 코드 신고가 계기인지 미확인",
        "pocStatus": "exploited",
        "pocLabel": "NBC가 사안에 정통한 소식통 2명 인용 보도 → 로이터가 확인 보도 · 미 사이버사령부는 논평 요청에 즉시 응답하지 않음 · 미 국방부는 '계획된 업그레이드'라고만 해명",
        "title": "美 사이버사령부 내부망 2곳 뚫려…'사이버전 심장부' 피격, 공군 플랫폼 원 접근도 제한",
        "summary": "미 NBC가 12월 10일(현지) 사안에 정통한 소식통 2명을 인용해 **미 사이버사령부(USCYBERCOM) 내부 업무용 네트워크 두 곳이 최근 외국 적대세력의 침입을 받았다**고 보도했고, 로이터가 이를 확인 보도했다. 공격 주체의 정체, 침입 시점, 피해 규모, 정보 유출 여부는 모두 확인되지 않았다. NBC는 미 국방부가 군의 소프트웨어 개발·배포 기반 시설을 겨냥한 별도 위협에도 대응 중이며, 일부 소프트웨어 개발 작업을 중단하고 시스템을 격리하도록 지시했다고 전했다.\n\n같은 날 로이터는 미 공군의 핵심 소프트웨어 배포 플랫폼인 **'플랫폼 원(Platform One)' 접근이 제한**됐다고 보도했다. 국가안보 특화 AI 기업 아메리칸 인텔리전스가 일부 프로그램에서 **중국 기업이 개발한 코드**를 발견해 지난달 군 당국에 신고한 뒤 제한 조치가 내려졌으며, 두 사건의 인과관계는 확인되지 않았다고 설명했다. 미 국방부는 \"비기밀 정보 네트워크의 현대화·보안 강화를 위한 사전 계획된 업그레이드\"라며 \"일부 시스템의 일시 중단은 핵심 임무 수행 능력과 주요 작전 플랫폼에 영향을 주지 않는다\"고 해명했다.\n\n배경이 무겁다. 지난달에는 공군의 대규모 클라우드 플랫폼 '클라우드 원(Cloud One)'이 해킹당해 접근이 제한된 바 있고, 플랫폼 원은 클라우드 원 위에서 운영된다. 최근 몇 달 새 미국 정부기관이 무차별 표적이 되면서, 중국 연계 해커들이 AI 기반 도구로 CIA·FBI 등 주요 기관 전산망 침투를 자동화한다는 추정도 나온다. 사이버 작전을 지휘하는 조직 자체가 뚫린 사안이라, 실제 유출이 없더라도 미군 내부의 신뢰·절차에 파장이 예상된다.",
        "pocDetail": "보도 경로를 구분해 두는 것이 중요하다. NBC 보도(소식통 2명) → 로이터 확인 보도 → 한국 언론 재전송 순으로 확산됐고, 미 사이버사령부는 논평 요청에 즉시 응답하지 않았다. 미 국방부가 내놓은 것은 사실 확인이 아니라 '계획된 업그레이드'라는 해명이다. '침입 사실'과 '시스템 격리 조치'가 같은 사건인지, 격리가 침입 대응인지 사전 계획인지도 아직 어느 출처도 확정하지 않았다.\n\n별개 축인 '플랫폼 원 접근 제한'은 아메리칸 인텔리전스가 중국 기업 코드를 발견해 지난달 신고한 것이 계기가 됐다는 설명이지만, 로이터도 인과관계는 불분명하다고 선을 그었다. 지난달 클라우드 원 침해(공군 인사·급여·군수 데이터)와 겹쳐 보이면서 '군 소프트웨어 공급망' 전반의 문제로 읽히는 국면이다. 배후·규모가 확인되기 전까지는 공급망 신뢰 경계 사례로만 참조하는 것이 맞다.",
        "action": "직접 대응할 사안은 아니지만 실무 참고점은 있다. ① 소프트웨어 공급망(빌드·배포 플랫폼)이 곧 군·기관의 신뢰 경계라는 점 — 사내 CI/CD·아티팩트 저장소와 제3자 코드 유입 경로를 별도 자산으로 관리한다. ② '계획된 작업'이라는 해명과 '침해' 보도가 공존할 때는 양쪽을 분리해 기록해 둔다(뒤에 정정될 수 있음). ③ 기관·국방·공공 협력사는 이번 주 미 측 권고·지침이 나오는지 추적한다.",
        "links": [
            {"label": "Reuters — Foreign adversary hacked two US Cyber Command networks, NBC reports (12/10)", "url": "https://www.investing.com/news/world-news/foreign-adversary-hacked-two-us-cyber-command-networks-nbc-reports-5080029"},
            {"label": "연합뉴스 — 美사이버사령부 네트워크에 외국 적대세력 침입(12/11 04:27)", "url": "https://www.yna.co.kr/view/AKR20261211005500071"},
            {"label": "이데일리 — 미 사이버사령부도 해킹 피해…2개 내부망 적대세력이 공격", "url": "https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=01374326645677536"},
            {"label": "아시아경제 — 美 사이버사령부 해킹당해…플랫폼 원 접근 제한", "url": "https://view.asiae.co.kr/article/world-general/2026121106062124653"}
        ]
    },
    {
        "id": "2026-12-11-supreme-court-unpublished-rulings-21-leak",
        "date": DATE,
        "category": "incident",
        "severity": "high",
        "severityLabel": "대법원 사법정보공개포털 판례검색, **정상적이지 않은 우회 경로**로 비공개 판례 21건 열람(12/7 15:57 확인) · 29명 성명·1명 형선고 내역 유출 · 법원행정처 12/10 공지 · 외부 해킹 여부는 단정하지 않음",
        "pocStatus": "unknown",
        "pocLabel": "법원행정처는 '비정상 우회 경로'라고만 밝히고 침입 경로·공격자·취약점은 공개하지 않음 · 열람한 것으로 확인된 이용자와 연락해 데이터 삭제 조치·확인 완료 · 추가 수사·조사 내용 미공개",
        "title": "대법원 판례검색 우회 접근…비공개 판례 21건·29명 개인정보 유출, 법원행정처 공지",
        "summary": "법원행정처가 12월 10일 '개인정보 유출에 대한 안내'를 게시했다. 2026년 12월 7일(월) 15시 57분경 **사법정보공개포털의 종합법률정보 판례 검색 서비스에서 정상적이지 않은 우회 경로를 통해 비공개 대상 판례 데이터가 열람**됐고, 그 과정에서 판례에 포함된 개인정보가 유출됐다는 내용이다.\n\n유출 범위는 **2025년 1월 9일~2026년 6월 25일 선고된 대법원 판례 21건에 기재된 29명의 성명과 1명의 형선고 내역**이다. 법원행정처는 해당 데이터가 유출되지 않도록 시스템 개선을 완료했고, 판례를 열람한 것으로 확인된 이용자와 연락해 데이터를 모두 삭제하도록 조치하고 이를 확인했다고 밝혔다. 문의는 법원행정처 사법정보화실(02-3480-1715, 02-3480-1100), privacy00@scourt.go.kr.\n\n주의할 점은 **'해킹'으로 단정되지 않았다**는 것이다. 법원행정처는 '정상적이지 않은 우회 경로'라는 표현만 썼고, 공격자·취약점·침입 경로는 공개하지 않았다. 올해 법원 전산망을 겨냥한 해킹 시도가 8월까지 약 24만 건(지난해 전체의 1.7배)으로 집계된 상황이라, 우회 경로가 외부 공격인지 내부 오설정·권한 문제인지는 추가 확인이 필요하다. 참고로 국내 주요 언론사 4곳 대상 DarkSword iOS 워터링홀(12/5 보도)의 피해 매체명은 이 시각까지 공개되지 않았다.",
        "pocDetail": "확인된 사실: ① 확인 시각 2026-12-07 15:57 ② 경로는 '정상적이지 않은 우회 경로' ③ 유출 대상은 2025-01-09~2026-06-25 선고 대법원 판례 21건의 성명 29명·형선고 내역 1명 ④ 법원행정처가 시스템 개선을 완료하고 열람 이용자와 연락해 삭제를 확인 ⑤ 12/10 공지·문의 창구 개설.\n\n확인되지 않은 것: 공격자·침입 경로·취약점 종류, 외부 공격 여부, 열람 이용자 수, 2차 피해 발생 여부. 법원행정처가 '해킹'이라는 단어를 쓰지 않았기 때문에, 이를 '외부 해킹'으로 단정해 전파하면 과장이 된다. 다만 판례검색은 비공개 판례를 공개 대상과 같은 인덱스에서 다루는 구조라, '권한 필터 우회'가 곧 비밀 유지 위반으로 이어질 수 있다는 점은 기술적으로 유의미하다.",
        "action": "① 판례·법령 서비스처럼 '비공개 대상'이 섞인 공개 포털은 검색 API·뷰어 권한을 비공개 플래그와 분리해 검증해야 한다(필터 우회가 곧 유출). ② 사내 유사 서비스(계약·인사·심사 문서 공개 포털)도 '우회 경로'류 결함(직접 URL·ID 치환·API 직접 호출)을 점검한다. ③ 개인정보 처리 시스템 접속기록 보관·이상 조회 탐지를 함께 본다.",
        "links": [
            {"label": "법원행정처 — 개인정보 유출에 대한 안내(2026-12-10)", "url": "https://scourt.go.kr/portal/news/NewsViewAction.work?gubun=3&pageIndex=1&searchOption=&searchWord=&seqnum=2921"},
            {"label": "지금 털린 곳 — 대법원 사법정보공개포털 비공개 판례 21건 유출(12/10 첫 보도)", "url": "https://now-hacked.com/incidents/64801"},
            {"label": "연합뉴스 — 법원 해킹 시도 올해만 24만건…개인정보 유출 14건으로 7배(10/4)", "url": "https://www.yna.co.kr/view/AKR20261004010151004"}
        ]
    },
    {
        "id": "2026-12-11-2027-dataleaks-australia-health-deadlines",
        "date": DATE,
        "category": "global",
        "severity": "high",
        "severityLabel": "2027 Dataleaks, 호주 의료·요양 10곳 **오늘 새벽(호주 12/11 05~08시 AEDT = 한국 03~06시) 시한 도달** · 모나시 IVF는 12/13 09:00 AEDT · 결제·공개 여부 미확인 · 사이트가 SRG와 인프라 공유(DomainTools) · 유포 주장은 전부 미검증",
        "pocStatus": "exploited",
        "pocLabel": "누출 사이트 추적(ransomware.live·RansomLook)이 12/10 15:00 UTC 전후 재게시 확인 · 각 기관은 침해 사실은 인정하되 규모·항목은 미확인 · 데이터 공개·다운로드 카운터는 그룹의 주장일 뿐 독립 검증 없음",
        "title": "호주 의료 겨냥 '2027 Dataleaks' 시한 도래…모나시 IVF 1만8,395명은 일요일, 나머지 10곳은 오늘 새벽",
        "summary": "호주 의료·요양기관 10여 곳을 겨냥한 신생 협박 그룹 '2027 Dataleaks'의 유출 시한이 **호주 동부시간 12월 11일 오전 5~8시(한국 12/11 03~06시)**에 몰려 있었다. 이 시각(한국 07시 전)까지 각 기관의 지급 여부나 실제 데이터 공개는 확인되지 않았다. ABC는 모나시 IVF가 **12/13(일) 09:00 AEDT**, Estia Health가 12/14(월) 04:00 AEDT 시한이라고 전했다.\n\n기관별 주장 규모(모두 그룹 주장, 기관 미확인): ForHealth Group 10개 센터 환자·센터 ID 쌍 111,664건(12/11 05:00 AEDT), Cabrini Health 과거 내원 기록 17만8,500여 건(12/11 06:00), 4Cyte 병리·검사 항목 4만6,700여 건+직원 357명(12/11 07:00), Albury Wodonga Health 병리 16만2,755행·환자 16,492명·출생 기록 4,473건(12/11 07:00), Regis Healthcare 직원 1만3,303명·성희롱 사건 기록 24건(12/11 07:00), Latrobe Community Health 급여 1,605명·일부 의료기록(12/11 08:00), Everlight Radiology 식별자 4,812건(12/11 08:00), Mind Australia 상담 9,522건(12/11 07:00), Estia Health 민감 파일 1만5,000여 건(12/14), 모나시 IVF 고객 1만8,395명·기부자 2,076명(12/13).\n\n그룹은 사이트에 총 21개 기관(호주 13곳 — 의료·요양 10곳, 로펌 2곳, 중개업체 1곳)을 올려두고, 이미 공개된 기관의 데이터 다운로드 횟수까지 표시하고 있다. DomainTools는 이 사이트가 **SRG로 알려진 그룹과 회전형 손상 IP 풀을 공유**한다고 분석했다. ABC는 이 그룹이 의료기관 시스템을 암호화하지 않고 '이미 빼낸 데이터 공개'만으로 협박하는 수법을 쓴다고 전했다.\n\n국내 시사점: 국내에서도 최근 두 달 새 금융·유통·알뜰폰·교육까지 유출 공지가 이어지고 있고, '유출 후 협박' 단계에서 규모·항목이 뒤늦게 커지는 패턴이 반복되고 있다. 병원·요양 등 진료·돌봄 데이터는 암호화 대상이 아니라 '공개되면 되돌릴 수 없는' 유형이라, 유출 자체를 막는 통제(최소 권한·접근기록·대량조회 탐지)가 유일한 방어선이다.",
        "pocDetail": "이 그룹은 시스템 암호화를 주장하지 않고 '이미 빼낸 데이터 공개'만으로 협박한다. 사이트에는 기관별 카운트다운, 이미 공개된 기관의 데이터 다운로드 횟수, 총 21개 기관 목록이 있다. RansomLook은 12/10 15:00 UTC 전후로 15개 안팎 기관 게시를 다시 기록했고, DomainTools는 이 사이트가 SRG와 회전형 손상 IP 풀을 공유한다고 분석했다. 각 기관은 침해 자체는 인정(Cabrini는 직원 계정 1개, Regis는 12/1 사고, Albury는 12/1 인지)하지만 그룹이 제시한 행 수·환자 수는 확인하지 않았다.\n\n따라서 '시한 도래 = 유출'이 아니다. 시한 경과 후 ① 사이트에 파일이 실제 게시됐는지 ② 기관이 지급·공개를 인정했는지 ③ 2차 피해(사칭·피싱) 신고가 나오는지를 분리해 추적해야 한다.",
        "action": "① 국내 병원·요양·검사기관 협력사는 '대량 조회·내려받기' 탐지 룰과 계정 권한 분리를 이번 주 안에 점검한다. ② 협박 그룹 주장은 시한이 지나도 '공개'와 '지급'을 구분해 기록한다(사이트 카운터는 신뢰 지표가 아님). ③ 의료 데이터 위탁(EMR·검사·상담) 구간의 접근기록 보존과 퇴직자 계정 회수를 확인한다.",
        "links": [
            {"label": "ABC News — Monash IVF hacker threatens to release patient details, amid Australian extortion spree (12/10)", "url": "https://www.abc.net.au/news/2026-12-10/monash-ivf-hacker-threatens-data-release/107484078"},
            {"label": "조직별 시한·주장 규모 정리(ForHealth 05:00~Latrobe 08:00 AEDT 등)", "url": "https://aroundprague.cz/en/news/world/monash-ivf-hack-group-threatens-to-leak-data-of-18-000-patients"},
            {"label": "BreachNews — 2027 Dataleaks 주장 정리와 각 기관 입장", "url": "https://breachnews.com/breaches/2027-dataleaks-australian-healthcare-leak-claims/"},
            {"label": "RansomLook — 2027 Dataleaks 최근 게시(12/10 15:00 UTC 재게시)", "url": "https://www.ransomlook.io/recent?window=1"},
            {"label": "ransomware.live — Albury Wodonga Health 피해 주장 페이지", "url": "https://www.ransomware.live/id/QWxidXJ5IFdvZG9uZ2EgSGVhbHRoQDIwMjcgRGF0YWxlYWtz"},
            {"label": "Albury Wodonga Health — 12/9 공식 업데이트", "url": "https://www.awh.org.au/news/cyber-security-incident-at-albury-wodonga-health-2/"}
        ]
    },
    {
        "id": "2026-12-11-lg-affiliates-joint-investigation-launch-vdi-followup",
        "date": DATE,
        "category": "incident",
        "severity": "high",
        "severityLabel": "[후속] LG 3사(LG CNS·LG엔솔·LG전자) **민관합동조사단 12/11 구성·조사 착수** · '중대한 사고' 심의위 의결(12/10) · LG CNS 유클라우드 VDI **정상화 시점 여전히 미정**(LG전자·이노텍 로컬PC 전환 유지) · 경찰 수사·국정원 기술유출 확인 병행",
        "pocStatus": "unknown",
        "pocLabel": "3사 침해사고의 '관련성'은 과기정통부가 파악했다고만 밝힘 · 공격 주체·침입 경로·피해 규모 미공개 · LG CNS는 '개인정보·고객정보 유출 미확인' 입장 유지, LG엔솔은 악성코드 활성화 전 차단으로 기술·정보 탈취는 없었다고 주장",
        "title": "[후속] LG 3사 민관합동조사단 오늘 출범…유클라우드 VDI는 나흘째 정상화 '안갯속'",
        "summary": "과학기술정보통신부가 12월 11일 LG CNS·LG에너지솔루션·LG전자 침해사고 조사를 위한 **민관합동조사단을 구성하고 본격 조사에 착수**했다. 단장은 과기정통부 정보보호네트워크정책관이고, 과기정통부·산업부·한국인터넷진흥원(KISA)에 디지털 포렌식, 악성코드, 클라우드 분야 민간 전문가가 참여한다. 과기정통부는 12/10 긴급 '침해사고 조사 심의위원회'에서 이번 사고를 **'중대한 사고'**로 판단했고, 3사 사고가 **서로 관련성이 있는 것으로 파악**했다고 밝혔다. 결과는 국민에게 투명하게 공개하겠다는 방침이다.\n\n사고 경과: LG CNS와 LG엔솔은 12/6, LG전자는 12/8 신고했다. LG엔솔은 12/6 04:30 랜섬웨어로 추정되는 공격을 인지하고 2시간 30분 뒤 전 시스템을 차단, 전 세계 15개 생산시설이 멈췄다가 **87시간 만인 12/9 22시 난징 2공장을 마지막으로 전부 재가동**했다. 회사는 악성코드가 활성화되기 전에 시스템을 끊어 기술·정보 탈취는 없었다고 보고 있다. 경찰청 국가수사본부가 정식 수사 중이고, 정부는 국정원과 함께 이차전지 기술의 해외 유출 여부도 확인하고 있다. 매출 기준 하루 약 1,048억 원, 사흘 정지 시 약 3,144억 원 수준의 추정 손실이 거론되지만 확정 피해액은 아니다.\n\n핵심 미해결 항목은 **LG CNS 유클라우드(VDI) 정상화**다. 12/10 기준 LG전자·LG이노텍은 클라우드PC 접속을 계속 차단하고 로컬PC로 업무를 보는 상태이며, 정상화 시점은 공개되지 않았다. LG디스플레이는 사고 당일 점검 후 복귀했고, 자체망 비중이 높은 LG유플러스는 영향이 없는 것으로 파악됐다. VDI 솔루션 공급사(Citrix·Omnissa·틸론·소만사)는 자사 제품 취약점 연루를 부인했고, 조사 결과에 따라 같은 VDI를 쓰는 LG 계열 밖 기업으로 파급될 수 있다는 관측이 나온다.",
        "pocDetail": "타임라인: 12/6 04:30 LG엔솔 공격 인지 → 07:00 전 시스템 차단(15개 생산시설 중단) → 12/6 LG CNS 클라우드PC(VDI) 관리서버 침해 의심 정황, 계열사 접속 중단·KISA 신고 → 12/7 LG엔솔 '생산중단' 공시 → 12/8 LG전자 별도 신고, 15개 공장 순차 재가동 → 12/9 22:00 난징 2공장 마지막으로 15/15 재가동, 경찰 정식 수사 전환 → 12/10 과기정통부 긴급 심의위 '중대한 사고' 의결, 민관합동조사단 구성 결정 → 12/11 조사단 구성·착수.\n\n쟁점: ① 3사 사고의 '관련성'은 정부가 파악했다는 수준이고 침입 경로는 미공개 ② VDI 관리서버 침해가 LG엔솔 랜섬웨어와 같은 공격인지 미확인 ③ VDI 솔루션(자체 vmCube·Citrix·Omnissa·틸론·소만사) 중 무엇이 원인인지 미확인 ④ 매출 기준 하루 약 1,048억 원·사흘 약 3,144억 원 손실 추정은 증권사 추정치로 확정 피해액이 아님 ⑤ '정보 유출 없음'은 '미확인'과 구분해야 함.",
        "action": "① VDI·가상데스크톱 관리 서버는 '관리 평면'이 곧 전체 임직원 단말의 신뢰 경계다 — 관리 콘솔 인터넷 노출, 관리자 계정 다중인증, 템플릿·골든이미지 무결성, 세션 기록 보존을 우선 점검한다. ② 클라우드PC 차단 시 업무 연속성(로컬 전환 시 자료 접근 제한)을 함께 준비한다. ③ LG 계열사 사고의 공식 조사 결과(원인·경로)가 나오면 VDI·가상화 자산 점검 항목에 반영한다.",
        "links": [
            {"label": "과학기술정보통신부 — 과기정통부, LG 계열사 대상 침해사고 조사 착수(12/10 보도자료)", "url": "https://www.msit.go.kr/bbs/view.do?bbsSeqNo=94&nttSeqNo=3188086&sCode=user"},
            {"label": "뉴시스 — 민관합동조사단 구성…포렌식·악성코드·클라우드 전문가 투입(12/10)", "url": "https://www.newsis.com/view/NISX20261210_0003904409"},
            {"label": "뉴스웍스 — 출근길 브리핑(12/11): LG엔솔 15개 공장 재가동·정부 조사", "url": "https://www.newsworks.co.kr/news/articleView.html?idxno=906323"},
            {"label": "한겨레 — LG 계열사가 쓰는 '유클라우드'…모인 만큼 커지는 해킹 위험(12/9, VDI 차질)", "url": "https://www.hani.co.kr/arti/economy/it/1291301.html"},
            {"label": "바이라인네트워크 — 3사 침해사고 '관련성' 파악, 조사단 구성(12/10)", "url": "https://byline.network/2026/12/11-731/"}
        ]
    }
]

path = os.path.join(DATA, f"{DATE}.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

# index.json 갱신 (맨 앞에 오늘 날짜)
idx_path = os.path.join(DATA, "index.json")
with open(idx_path, encoding="utf-8") as f:
    idx = json.load(f)
idx = [DATE] + [d for d in idx if d != DATE]
with open(idx_path, "w", encoding="utf-8") as f:
    json.dump(idx, f, ensure_ascii=False, indent=2)

# 검증
assert all(i["category"] in ("incident", "vuln", "global") for i in items)
assert all(i["severity"] in ("critical", "high", "medium", "low") for i in items)
assert all(i["links"] for i in items)
raw = open(path, encoding="utf-8").read()
assert "\\\\n" not in raw, "literal backslash-n found"
print(f"OK items={len(items)} idx_head={idx[:3]}")
