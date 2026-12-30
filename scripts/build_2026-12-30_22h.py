# -*- coding: utf-8 -*-
import json, os

BASE = os.path.join(os.path.dirname(__file__), "..", "data", "2026-12-30.json")
D = "2026-12-30"

new_items = []

# 1. NVD 크리티컬 28건 (12-30 01:18~12:19 UTC, 12개 배치 280건 중 9.0+)
new_items.append({
    "id": "2026-12-30-nvd-critical-28-unifi-os-shortpixel-copa-data-zenon-mercury-suchai-vantiva-redis-resource-agents-nesie-pangolin-wordpress",
    "category": "vuln",
    "severity": "critical",
    "pocStatus": "poc",
    "severityLabel": "[NVD·긴급] 낮부터 밤까지 크리티컬 28건(12-30 01:18~12:19 UTC, 12개 배치 280건 중 9.0+) · UniFi OS 3건(9.6·9.6·9.0, 6.1.12 이하→6.1.13) · ShortPixel Image Optimizer 9.9 RCE · COPA-DATA zenon 9.8 2건(경로 순회·기본 자격증명) · Mercury MAC1200R 10.0·Vantiva SBG10 10.0·SUCHAI 10.0 2건(모두 공개 PoC) · resource-agents Redis 9.8 · Cinc Server 9.8 · WordPress 플러그인·테마 14건(개체 주입·SQLi) · Nessie 9.1·Pangolin 9.2 인증 우회 · ZKTeco 카메라 9.2 · CISA KEV 미등재",
    "pocLabel": "NVD 2026-12-30 01:18·02:20·03:23·04:18·05:19·06:18·07:18·08:19·09:18·10:18·11:18·12:19 UTC 12개 배치 280건 중 CVSS 9.0+ 28건(배치별 0·0·0·0·0·0·1·6·3·11·2·5건) · Mercury MAC1200R CVE-2026-162121·SUCHAI CVE-2026-162122·162124·Vantiva SBG10 CVE-2026-162129는 NVD 설명에 '익스플로잇 공개' 명시(VulDB 467222·467223·467225·467230, GitHub gist·Axelioc/CVE 문서) · 나머지는 제조사·CNA 권고와 수정판 공개(공개 익스플로잇 코드 미확인) · 28건 모두 CISA KEV(2026.12.29판 1,874건) 미등재",
    "title": "[NVD·긴급] 크리티컬 28건…UniFi OS 3건·ShortPixel RCE 9.9·COPA-DATA zenon 2건·Mercury/Vantiva/SUCHAI 10.0 공개 PoC·WordPress 14건",
    "summary": (
        "NVD가 12월 30일 01시 18분~12시 19분 UTC(30일 10시 18분~21시 19분 KST) 12개 배치로 **280건**의 CVE를 공개했고, 이 중 CVSS 9.0 이상 크리티컬은 **28건**이다. 오전 배치(01:18~06:18 UTC)에는 9.0+가 없었고 **07:18 UTC 배치부터 쏟아졌다**. 오늘 10시·16시·19시 회차가 다루지 못한 구간이라 이번 회차에서 보완한다.\n\n"
        "**가장 눈여겨볼 것 — UniFi OS 3건 (CVSS 9.6·9.6·9.0)** — Ubiquiti 보안 공지 075(12월 30일). **CVE-2026-162355**(9.6, 파일명·경로 외부 제어)와 **CVE-2026-162356**(9.6, 권한 검증 누락)은 네트워크 접근과 낮은 권한만 있으면 외부 디렉터리 사용자 계정의 민감 정보를 얻어 계정을 무단 변경할 수 있고, **CVE-2026-162357**(9.0, 세션 격리)은 특정 조건에서 인증을 우회해 호스트 장비에 접근할 수 있다. **Cloud Key·NVR·Dream Machine·Dream Router·Dream Wall·Cloud Gateway·Enterprise Firewall·NAS는 6.1.12 이하, Express 7은 5.2.17 이하, UniFi OS Server는 6.0.24 이하**가 영향받는다. 해결: **6.1.13 이상 / Express 7 5.2.18 이상 / UniFi OS Server 6.0.27 이상**.\n\n"
        "**CVSS 9.9 — ShortPixel Image Optimizer 6.6.3 이하 (CVE-2026-159389)** — 코드 생성 제어 오류로 원격 코드 실행·포함이 가능하다(Patchstack). 사이트에 설치된 워드프레스 플러그인이면 우선 업데이트한다.\n\n"
        "**CVSS 9.8 — COPA-DATA zenon 2건 (16 build 714421 미만)** — **CVE-2026-162484**는 TCP 1200 포트에서 듣는 STRATONRT.EXE가 파일 작업 요청의 파일명을 검증하지 않아, 무인증 원격 공격자가 경로 순회로 해당 드라이브의 파일을 읽고·지우고·실행 파일까지 덮어쓸 수 있다(Tenable TRA-2026-80). **CVE-2026-162487**은 ZENON_2022 SQL Server 인스턴스의 내장 **zenOnSrv 계정 기본 자격증명**을 쓰는 문제다. 산업제어(OT) 망에서 zenon을 쓰면 16 build 714421 이상으로 올리고 1200 포트 접근을 제한한다.\n\n"
        "**CVSS 10.0 — 공개 익스플로잇 명시 4건** — **Mercury MAC1200R 2.0_150228/2.0_161124**(CVE-2026-162121, /bin/ated OS 명령 주입), **Universidad de Chile SUCHAI Flight Software 3.0.0.rc-2 이하**(CVE-2026-162122 obc_system·CVE-2026-162124 tm_merge_file OS 명령 주입), **Vantiva SBG10 9.1.103AA72**(CVE-2026-162129, cmWEB_ValidCredential 스택 버퍼 오버플로)는 모두 NVD 설명에 익스플로잇 공개를 명시했고 제조사는 Mercury·SUCHAI 문의에 응답하지 않았다. Vantiva는 해당 SURFboard 장치가 단종돼 패치하지 않는다며 교체를 권고했다.\n\n"
        "**CVSS 9.8 — 인프라·서버 2건** — **resource-agents redis 자원 에이전트**(CVE-2026-162399, Red Hat)는 Pacemaker 클러스터에서 관리 서버의 INFO 응답을 안전하지 않게 처리해, 관리 서버에 DB 명령 권한이 있는 클라이언트가 클러스터 노드에서 **root 권한으로 임의 명령을 실행**한다(인증 없는 서버면 포트에 닿는 누구나 가능). **Cinc Server 14.14.1~15.x 15.10.136 미만**(CVE-2026-160458)은 oc-id 비밀번호 재설정 링크를 공개 소스에 박힌 고정 기본 키로 서명해, 사용자명·이메일만 알면 재설정 링크를 위조해 비밀번호를 바꿀 수 있다(내장 슈퍼유저 계정도 노출 가능).\n\n"
        "**CVSS 9.1~9.2 — 인증 우회 2건** — **Nessie 0.110.2 미만**(CVE-2026-162432, 9.1)은 익명 경로 검사가 정규화 전 경로를 비교해 `/nessie-openapi` 뒤에 점 세그먼트를 붙이면 보호된 REST API에 무인증 접근할 수 있고, **Pangolin 1.29.0 미만**(CVE-2026-162435, CVSS 4.0 9.2·3.1 8.6)은 `..;` 경로 세그먼트로 Bypass Auth 규칙을 통과해 Tomcat 등 뒤 백엔드에 무인증 접근한다. 둘 다 수정판이 나왔다.\n\n"
        "**CVSS 9.2 — ZKTeco DL-852Q28B-LP 번호판 카메라 (CVE-2026-156502)** — 인증 없이 경로 순회로 서버의 임의 파일을 읽는다(CERT.PL). 5.0.2.1 20261216에서 수정됐다.\n\n"
        "**워드프레스 플러그인·테마 14건 (Patchstack, 9.3~9.8)** — 08:19 배치 6건: Gutenverse 4.2.6 이하 블라인드 SQL 인젝션(9.3), Tempera 1.8.4 이하·Responsive 6.5.5 이하·DirectoryPress 3.7.1 이하·Parabola 2.4.3 이하 블라인드 SQL 인젝션(각 9.3), WooCommerce 헝가리 픽업포인트 플러그인 4.3.5 이하 PHP 개체 주입(9.8). 10:18 배치 8건: Update URLs 1.5.6 미만 개체 주입(9.8), PeproDev Ultimate Invoice 3.2.56 이하 개체 주입(9.8), WordLift 3.54.20 이하 권한 상승(9.8), JobBoardWP 1.3.7 이하 블라인드 SQL 인젝션(9.3), Podlove Podcast Publisher 4.5.10 이하·Groundhogg 4.14.3 이하·Locatoraid Store Locator 3.9.77 이하 SQL 인젝션(각 9.3).\n\n"
        "**확인 한계** — 28건 모두 CISA KEV(2026.12.29판, 1,874건)에는 없다. Mercury·SUCHAI·Vantiva 외 나머지는 공개 익스플로잇 코드가 확인되지 않았고, 실제 악용 사례 보도도 없다."
    ),
    "pocDetail": (
        "확인된 것: NVD 2026-12-30 01:18·02:20·03:23·04:18·05:19·06:18·07:18·08:19·09:18·10:18·11:18·12:19 UTC 12개 배치 280건 중 CVSS 9.0+(3.1 또는 4.0) 28건 · 배치별 0·0·0·0·0·0·1·6·3·11·2·5건 · Ubiquiti Security Advisory Bulletin 075(12-30) — UniFi OS 3건, 영향 6.1.12 이하(Express 7 5.2.17 이하, UniFi OS Server 6.0.24 이하), 해결 6.1.13·5.2.18·6.0.27 이상 · CVE-2026-159389 ShortPixel Image Optimizer 6.6.3 이하 코드 인젝션 9.9(Patchstack) · CVE-2026-162484·162487 COPA-DATA zenon 16 build 714421 미만 9.8(Tenable TRA-2026-80) · CVE-2026-162121 Mercury MAC1200R 10.0·CVE-2026-162122·162124 SUCHAI 10.0·CVE-2026-162129 Vantiva SBG10 10.0 — NVD 설명에 익스플로잇 공개 명시(VulDB 467222·467223·467225·467230, gist.github.com/aaaakkun/0b757621a24fb677d9b4652e213dad89, github.com/Axelioc/CVE SUCHAI 문서, gist.github.com/yerodin/ce99cc7a235ff86a94b0c57bbaf475ea) · Vantiva '단종·지원 종료, 교체 권고' · CVE-2026-162399 resource-agents redis 9.8(Red Hat) · CVE-2026-160458 Cinc Server 15.10.136 미만 9.8 · CVE-2026-162432 Nessie 0.110.2 미만 9.1 · CVE-2026-162435 Pangolin 1.29.0 미만 9.2(CVSS 4.0)·8.6(3.1) · CVE-2026-156502 ZKTeco DL-852Q28B-LP 9.2, 5.0.2.1 20261216 수정 · 워드프레스 플러그인·테마 14건 Patchstack 9.3~9.8 · CISA KEV 2026.12.29판 1,874건에 28건 모두 없음.\n"
        "확인되지 않은 것: 공개 PoC 4건 외 익스플로잇 코드·실제 악용 사례, UniFi OS 각 모델별 출시 일정, ShortPixel 등 일부 워드프레스 플러그인의 수정판 번호(권고 페이지 확인 필요), COPA-DATA zenon 실제 운용 시스템 노출 규모."
    ),
    "action": (
        "① UniFi OS(Cloud Key·Dream Machine·NVR·게이트웨이 등)를 6.1.13 이상(Express 7은 5.2.18, UniFi OS Server는 6.0.27)으로 즉시 올리고, 원격 관리 포트 노출을 점검한다. "
        "② 워드프레스 운영 사이트는 ShortPixel Image Optimizer·Update URLs·PeproDev Ultimate Invoice·WordLift·Gutenverse·Tempera 등 이번 14개 플러그인·테마를 최신판으로 업데이트하고, 불필요한 것은 비활성화한다. "
        "③ COPA-DATA zenon은 16 build 714421 이상으로 올리고 STRATONRT.EXE TCP 1200 포트와 ZENON_2022 SQL Server 접근을 신뢰 구간으로 제한하며 zenOnSrv 기본 비밀번호를 바꾼다. "
        "④ Pacemaker 클러스터의 Redis/Valkey는 resource-agents 패치를 적용하고 Redis 인증 설정과 클라이언트 명령 권한을 최소화한다. "
        "⑤ Nessie·Pangolin·Cinc Server를 쓰면 0.110.2·1.29.0·15.10.136 이상으로 올린다."
    ),
    "links": [
        {"label": "Ubiquiti — Security Advisory Bulletin 075 (UniFi OS, 12-30)", "url": "https://community.ui.com/releases/Security-Advisory-Bulletin-075/b532d872-07a2-4281-aa7a-c276010e5ee6"},
        {"label": "NVD — CVE-2026-162357 UniFi OS 세션 격리 인증 우회 (9.0)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-162357"},
        {"label": "NVD — CVE-2026-159389 ShortPixel Image Optimizer 코드 인젝션 (9.9)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-159389"},
        {"label": "Tenable — COPA-DATA zenon Research Advisory TRA-2026-80 (CVE-2026-162484·162487)", "url": "https://www.tenable.com/security/research/tra-2026-80"},
        {"label": "NVD — CVE-2026-162121 Mercury MAC1200R OS 명령 주입 (10.0, 공개 PoC)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-162121"},
        {"label": "NVD — CVE-2026-162129 Vantiva SBG10 스택 버퍼 오버플로 (10.0, 공개 PoC)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-162129"},
        {"label": "NVD — CVE-2026-162399 resource-agents redis 자원 에이전트 (9.8)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-162399"},
        {"label": "NVD — CVE-2026-160458 Cinc Server oc-id 비밀번호 재설정 링크 위조 (9.8)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-160458"}
    ],
    "date": D
})

# 2. 하나은행 인도네시아 법인 14억원 비정상 이체
new_items.append({
    "id": "2026-12-30-hana-bank-indonesia-unit-1-4-billion-won-irregular-transfer-hacking-probe",
    "category": "incident",
    "severity": "medium",
    "pocStatus": "na",
    "severityLabel": "[국내·금융] 하나은행 인도네시아 현지법인 내 비대면 뱅킹 시스템에 외부 비정상 접근 추정 14억원 비정상 자금이체 — 12-13 발생 확인·즉시 거래정지·접근차단, 현재까지 금전 피해 없음 · 해킹 가능성 염두에 원인 조사 · 해외 접속 차단·이체 인증 강화·운영서버 점검",
    "pocLabel": "연합뉴스 12-30 18:08 · 하나은행 12-30 공시 · 현지법인 비대면 뱅킹 시스템 외부 비정상 접근 추정 자금이체 12-13 확인 · 즉시 거래정지·접근차단 등 긴급 보안조치, 금전적 피해 없음 · 해외 지역 접속 차단·이체 거래 인증 검증 강화·전체 운영서버 보안 점검",
    "title": "[국내·금융] 하나은행 인도네시아 법인에서 14억원 비정상 이체…'외부 비정상 접근' 추정, 해킹 가능성 조사",
    "summary": (
        "하나은행이 인도네시아 현지법인에서 **뱅킹시스템 관련 14억원 규모의 비정상 자금이체**가 발생했다고 12월 30일 공시했다(연합뉴스 18:08).\n\n"
        "하나은행에 따르면 현지법인은 지난 **12월 13일** 비대면 뱅킹 시스템에서 **외부의 비정상적인 접근으로 추정되는 자금이체**를 확인했다. 이후 즉시 거래 정지와 접근 차단 등 긴급 보안조치를 시행했고, **현재까지 확인된 금전적 피해는 없다**고 은행 측은 설명했다.\n\n"
        "하나은행은 **해킹 사고로 인한 외부의 비정상적인 접근을 염두에 두고 정확한 원인을 조사 중**이다. 은행 관계자는 “이번 사고 발생 후 해외 지역 접속 차단, 이체 거래 인증 검증 강화, 전체 운영서버 보안 점검 등 시스템 보안을 강화했다”고 말했다.\n\n"
        "**확인 한계** — 침입 경로, 실제 해킹 여부, 내부 통제 실패인지 외부 공격인지, 유출된 계좌·개인정보가 있는지는 공개되지 않았다."
    ),
    "pocDetail": (
        "확인된 것: 연합뉴스 12-30 18:08 — 하나은행 인도네시아 현지법인 뱅킹시스템 관련 14억원 비정상 자금이체, 12-13 비대면 뱅킹 시스템 외부 비정상 접근 추정, 즉시 거래정지·접근차단 긴급조치, 현재까지 금전적 피해 없음, 해킹 가능성 염두에 원인 조사, 해외 지역 접속 차단·이체 거래 인증 검증 강화·전체 운영서버 보안 점검.\n"
        "확인되지 않은 것: 침입 경로·공격 주체, 실제 해킹 여부, 고객 정보 유출 여부, 현지 당국 신고·조사 내용, 하나은행 본사 시스템과의 연결 여부."
    ),
    "action": (
        "① 인도네시아 등 해외 법인·지점의 비대면 뱅킹 채널은 해외 접속 차단, 이체 한도·인증 강화, 관리자 계정 2단계 인증을 점검한다. "
        "② 해외 송금·현지 계좌를 쓰는 법인 고객은 거래 내역을 대조하고, 출금·이체 알림을 켠다. "
        "③ 은행 직원·법인 고객을 사칭한 이체 변경 요청 전화·메일(비즈니스 이메일 침해)에 주의한다."
    ),
    "links": [
        {"label": "연합뉴스 — 하나은행 인니지점서 14억 비정상이체…해킹 가능성 (12-30 18:08)", "url": "https://www.yna.co.kr/view/AKR20261230166300002"}
    ],
    "date": D
})

# 3. 연세대·OBSOFT 후속 — 유출 사이트 'Data Leaked' 표시
new_items.append({
    "id": "2026-12-30-followup-yonsei-obsoft-leak-site-data-leaked-status-after-deadline",
    "category": "incident",
    "severity": "medium",
    "pocStatus": "na",
    "severityLabel": "[후속·국내·미확인 주장] 연세대 OBSOFT 18:00 KST 시한 경과 후 추적 서비스에 유출 사이트 상태 'Leak'·'Data Leaked' 표시 — ransomware.live·Breach House '30일 전체 또는 일부 공개' 관측 · 연세대·국내 언론의 공개 확인 보도는 아직 없음 · 협상 연장 여부 미확인 · 앞서 420.86GB·360만9,505건 주장, 교수 4명·학생 60명분 표본",
    "pocLabel": "ransomware.live 피해 페이지(Status: Leak, Data Leaked, Deadline 2026-12-30T09:00Z passed) · Breach House 피해 페이지 '30 Dec 2026 Data Leaked·data had been published, in full or in part' · OBSOFT 유출 사이트 12-30 11:20 UTC 접속 확인(ransomware.live) · 12-28 보안뉴스 표본(교수 4명·학생 60명분)·420.86GB·360만9,505건 주장",
    "title": "[후속·국내·미확인 주장] 연세대 OBSOFT 시한 지나 유출 사이트 'Data Leaked' 표시…국내 언론·학교 확인은 아직",
    "summary": (
        "랜섬웨어 그룹 **OBSOFT(옵소프트)** 가 연세대 자료 전체 공개를 예고한 **12월 30일 18시(KST, 09:00 UTC)** 시한이 지난 뒤, 랜섬웨어 추적 서비스에서 연세대 유출 게시물이 **'Data Leaked'(자료 유출)** 상태로 바뀐 것이 확인됐다.\n\n"
        "**추적 서비스 관측** — ransomware.live의 연세대 피해 페이지는 상태를 **'Leak'**, 본문에 **'Data Leaked'**, 시한은 `2026-12-30T09:00:00Z (passed)`로 표시하고 있다. Breach House도 12월 30일 확인 기준으로 “자료가 전체 또는 일부 공개됐다(published, in full or in part)”고 적고, 이 게시물의 캡처 화면에 **'Data Leaked'** 문구가 나타난다고 전했다. ransomware.live의 OBSOFT 유출 사이트 가용성 화면은 12-30 11시 20분 UTC에 해당 사이트가 온라인인 것을 확인했다.\n\n"
        "**앞선 주장** — OBSOFT는 12월 24일 연세대를 익명('Company #10')으로 올린 뒤 26일 이름을 밝혔고, **420.86GB·360만9,505건 이상**을 탈취했다고 주장하며 교수 4명·학생 60명분 표본을 공개했다(보안뉴스 12-28). 연세대는 12월 24일 대표 홈페이지·연세포털 침입으로 **주민등록번호·교직원 계좌번호·병역정보 등 11개 항목**이 유출됐다고 확인했으나, 공격 주체와 OBSOFT 주장과의 관련성은 밝히지 않았다.\n\n"
        "**확인 한계** — 22시 기준으로 **연세대의 공식 입장, 국내 언론의 전체 자료 공개 확인 보도, 협상 연장 여부, 실제 공개된 자료의 규모·내용·진위**는 확인되지 않았다. 추적 서비스는 게시글 표시에 근거한 관측이며, 공개 게시물을 직접 열람해 검증한 것은 아니다."
    ),
    "pocDetail": (
        "확인된 것: ransomware.live 연세대 피해 페이지 — Status 'Leak', 'Data Leaked', Deadline 2026-12-30T09:00Z (passed) · Breach House 연세대 페이지(30 Dec 2026 확인) — 'Data Leaked', 'published, in full or in part', 24 Dec Listed, 420.86GB · ransomware.live OBSOFT 그룹 페이지 2026-12-30 11:20 UTC 유출 사이트 온라인 확인 · 12-28 보안뉴스 — 420.86GB·360만9,505건 주장, 교수 4명·학생 60명분 표본 · 12-27 연세대 공지 — 11개 항목 유출 확인, 공격 주체 미확인.\n"
        "확인되지 않은 것: 실제 전체 자료 공개 여부와 공개 시각(추적 서비스 표시만 확인), 연세대·국내 언론의 확인, 협상 연장·거래 여부, 공개 자료의 실제 규모·내용·진위."
    ),
    "action": (
        "① 연세대 구성원·졸업생·연세의료원 재직자는 주민등록번호·계좌번호 등 유출 항목을 전제로 명의도용 모니터링, 금융 계좌·비밀번호 점검, 학교·은행·수사기관 사칭 전화·문자 주의를 이어간다. "
        "② 연세대를 사칭한 '유출 확인' 링크·앱 설치 요구는 피싱일 수 있으니 공식 공지 경로만 이용한다. "
        "③ 보안 담당자는 유출 데이터가 다크웹에 유통될 경우를 대비해 구성원 대상 크리덴셜 스터핑·피싱 캠페인 모니터링을 강화한다."
    ),
    "links": [
        {"label": "ransomware.live — Yonsei University (OBSOFT, Status Leak·Data Leaked·Deadline passed)", "url": "https://www.ransomware.live/id/WW9uc2VpIFVuaXZlcnNpdHlAT0JTT0ZU"},
        {"label": "Breach House — Yonsei University / OBSOFT (30 Dec 2026: Data Leaked)", "url": "https://breach.house/ransomware-victim/obsoft-yonsei-university-uCZk2L2FbYJP"},
        {"label": "보안뉴스 — 랜섬웨어 옵소프트 \"연세대 구성원 361만건 기록 탈취했다\" 주장 (12-28, 배경)", "url": "https://www.boannews.com/news/articleView.html?idxno=148267"}
    ],
    "date": D
})

# 4. Oscar Health 8.1M (보완·해외)
new_items.append({
    "id": "2026-12-30-oscar-health-three-incidents-8-103-237-members-ssn-clinical-data",
    "category": "global",
    "severity": "high",
    "pocStatus": "na",
    "severityLabel": "[보완·해외·보건] 美 건강보험 Oscar Health, 11~12월 3건 침해로 810만3,237명 정보 노출 — 텍사스 검찰 12-28 보고서(텍사스만 158만4,789명) · 임직원 계정 무단 접근·위조 의료인 계정으로 보험금 청구·외부 유출 자격증명 로그인 · 성명·SSN·진단 등 임상정보·청구내역 · 12-23부터 통지",
    "pocLabel": "SecurityWeek 12-30 09:06 UTC(18:06 KST) · 텍사스주 검찰 데이터 유출 보고서 BR-0005676(12-28): 8,103,237명(텍사스 1,584,789명) · Oscar Management Corporation 데이터 보안 공지(12-23 개정, 통지 시작) · 3건: 11-22~23 임직원 계정 무단 접근 복사, 11-24 위조 의료인 계정으로 자격·허위 청구, 12월 초~12일 외부 유출 자격증명 로그인",
    "title": "[보완·해외·보건] 美 Oscar Health 3건 침해로 810만명 정보 노출…SSN·진단·청구내역, 허위 보험금 청구까지",
    "summary": (
        "미국 건강보험사 **Oscar Health** 가 11~12월 사이 별개의 **3건 침해**로 회원 **810만3,237명**의 개인·건강보험 정보가 노출됐다고 공지했다. SecurityWeek가 12월 30일 4시 6분(미 동부시간) 보도했고, 총 규모는 12월 28일 텍사스주 검찰에 제출된 유출 보고서(텍사스 158만4,789명)에서 확인됐다.\n\n"
        "**3건의 침해** — ▲**11월 23일** 직원 계정이 무단 접근된 것을 확인해 11월 22~23일 회원 정보가 복사됐다 ▲**11월 24일** 의료인 계정이 제공자 포털에 **위조 등록**돼 회원 자격 정보를 조회하고 일부는 **허위 보험금 청구서를 제출**했다(청구는 취소·환수 조치) ▲**12월 12일 전후** 의료인·브로커·회원의 로그인 자격증명이 Oscar 밖(가입자 기기 등)에서 유출돼 포털 로그인과 회원 정보 다운로드에 쓰였다. Oscar는 대부분 회원은 세 사고 중 한 건에만 해당한다고 밝혔다.\n\n"
        "**노출 항목** — 사고·회원에 따라 성명, 주소·연락처, 생년월일, **사회보장번호(SSN)**, **진단·치료·검사결과·복약 등 임상정보**, 가입 정보(회원 ID), 보험 청구 내역. Oscar는 12월 23일부터 해당 회원에게 개별 통지와 무료 신원 모니터링을 제공하고 있으며 연방 수사기관과 보건복지부(HHS)·규제기관에 신고했다고 밝혔다. 회사는 운영·재무에 중대한 영향은 없다고 주장했다.\n\n"
        "**확인 한계** — 사고별 피해 인원 배분, 실제 허위 청구 금액·건수, 침입자 신원은 공개되지 않았다."
    ),
    "pocDetail": (
        "확인된 것: SecurityWeek 12-30 04:06 ET — Oscar Health 3건 유출, 8,103,237명(텍사스 1,584,789명, 텍사스 AG 보고서 12-28) · Oscar Management Corporation 공지(12-23 개정) — 11-23 직원 계정 무단 접근(11-22~23 복사), 11-24 위조 의료인 계정으로 자격조회·허위 청구(취소·환수), 12-12 전후 외부 유출 자격증명으로 포털 로그인·다운로드 · 노출 항목 성명·주소·연락처·생년월일·SSN·임상정보·가입정보·청구내역 · 12-23부터 통지·무료 신원 모니터링 · HHS·연방 수사기관 신고.\n"
        "확인되지 않은 것: 사고별 영향 인원, 허위 청구 건수·금액, 공격자 신원, 자격증명 유출 경로의 상세."
    ),
    "action": (
        "① Oscar Health 가입자·의료인·브로커는 Oscar 공지에 따라 계정 비밀번호를 바꾸고 2단계 인증을 켜며, 설명서(EOB)에 보지 못한 청구가 있는지 확인한다. "
        "② SSN·임상정보가 노출됐을 수 있으므로 신용 모니터링·동결을 검토하고, 보험사·병원 사칭 전화·문자에 주의한다. "
        "③ 의료·보험기관은 제공자 포털의 의료인 등록 검증 절차와 외부 유출 자격증명 차단(유출 비밀번호 검사)을 점검한다."
    ),
    "links": [
        {"label": "SecurityWeek — Oscar Health Data Breach Impacts 8.1 Million People (12-30)", "url": "https://www.securityweek.com/oscar-health-data-breach-impacts-8-1-million-people/"}
    ],
    "date": D
})

# 5. Singapore Pools 494,000 (보완·해외)
new_items.append({
    "id": "2026-12-30-singapore-pools-customer-onboarding-module-494000-identity-data-breach",
    "category": "global",
    "severity": "high",
    "pocStatus": "na",
    "severityLabel": "[보완·해외·금융] 싱가포르 풀스(Singapore Pools) 고객 신원확인 모듈 침해 — 약 49만4,000명 이름·신분증번호·주소·생년월일·국적, 확인서류 약 500건 접근 · 12-26 23:45 통제, Singpass 인증 이용자는 미영향 · 베팅 계정·비밀번호·잔액 영향 없음 · 12-30 이메일 통지, 제3자 벤더 개발 시스템",
    "pocLabel": "Singapore Pools 성명(12-29) · Straits Times·CNA 12-29 · 12-26 침해 식별·23:45 통제 · Customer Onboarding Module(지점·영상통화 신원확인) · 약 494,000명 이름·신분증번호·주소·생년월일·국적, 서류 약 500건 · Singpass 이용자 미영향 · 베팅 계정·비밀번호·잔액 영향 없음 · 12-30 이메일 통지 · 몸값 요구 없음, 경찰 신고",
    "title": "[보완·해외·금융] 싱가포르 풀스(Pools) 49만4,000명 신분증번호 등 유출…신원확인 모듈 침해, 12-26 통제",
    "summary": (
        "싱가포르 유일의 합법 복권·스포츠베팅 사업자 **Singapore Pools(풀스)** 가 고객 신원확인(KYC) 모듈이 침해돼 **약 49만4,000명**의 개인정보가 무단 접근됐다고 12월 29일 밝혔다. 12월 26일 침해를 탐지해 같은 날 오후 11시 45분 통제했고, 별도 조사 중이다.\n\n"
        "**노출 정보** — 지점 또는 온라인 영상통화로 신분을 확인한 고객의 **이름, 신분증번호, 거주지 주소, 생년월일, 국적**과 신청 당시 제출한 **확인서류 약 500건**. Singapore Pools는 베팅 계정·비밀번호·잔액이 침해됐거나 무단 베팅·금융거래가 있었다는 증거는 없다고 밝혔다. **Singpass(국가 디지털 신원)로 인증한 이용자는 영향받지 않았고**, Singpass 가입과 베팅 영업은 정상이다.\n\n"
        "**대응** — 해당 모듈을 중단하고 접근 통제 강화·이상 활동 모니터링을 시행한다. 영향을 받은 고객에게는 **12월 30일 이메일로만** 안내하며 전화·문자로 연락하거나 개인정보를 요구하지 않는다고 강조했다. 관계 당국에 신고하고 경찰에 신고서를 냈으며, **몸값 요구는 받지 않았다**고 밝혔다. 대변인은 침해된 시스템이 **제3자 벤더가 개발**했다고 확인했으나 벤더명은 비공개다.\n\n"
        "**확인 한계** — 공격자 신원, 침해 경로, 제3자 벤더 이름은 공개되지 않았다."
    ),
    "pocDetail": (
        "확인된 것: Singapore Pools 성명(2026-12-29) · 12-26 침해 탐지·23:45 통제 · Customer Onboarding Module(지점·영상통화 신원확인) · 약 494,000명 이름·신분증번호·주소·생년월일·국적 및 확인서류 약 500건 · Singpass 이용자 미영향 · 베팅 계정·비밀번호·잔액·무단거래 없음 · 모듈 일시 중단·접근통제 강화 · 12-30 이메일 통지(전화·문자 안 함) · 제3자 벤더 개발 시스템(벤더명 비공개) · 몸값 요구 없음 · 경찰 신고 · Straits Times·CNA 12-29 보도.\n"
        "확인되지 않은 것: 공격자 정체·침입 경로, 제3자 벤더명, 추가 유출 범위."
    ),
    "action": (
        "① Singapore Pools 이용자는 12월 30일 이메일 안내를 확인하고, 전화·문자로 개인정보를 요구하는 연락은 사칭으로 간주한다. "
        "② 신분증번호가 노출됐을 수 있으므로 Singpass·은행 계정의 2단계 인증과 거래 알림을 점검하고 피싱 링크를 열지 않는다. "
        "③ KYC·신원확인 모듈을 외주 개발한 기관은 해당 모듈의 접근 통제와 계정 관리 현황을 점검한다."
    ),
    "links": [
        {"label": "Singapore Pools — Statement Regarding Cybersecurity Incident Involving Customer Onboarding Module (12-29)", "url": "https://www.singaporepools.com.sg/en/pr/Pages/Cybersecurity2026.aspx"},
        {"label": "The Straits Times — Singapore Pools hit by data breach affecting nearly 500,000 customers (12-29)", "url": "https://www.straitstimes.com/singapore/singapore-pools-becomes-latest-victim-of-data-breach-almost-500k-customers-data-compromised"}
    ],
    "date": D
})

# 6. 세계 금융권 AI 해킹 대비 온라인 서비스 중단
new_items.append({
    "id": "2026-12-30-global-banks-ai-hacking-prevention-online-services-suspended-belgium-netherlands-pakistan",
    "category": "global",
    "severity": "medium",
    "pocStatus": "na",
    "severityLabel": "[해외·금융] AI 활용 사이버 위협 대비 세계 금융권 온라인 서비스 제한·중단 — 벨기에 데그루프 피터컴·네덜란드 NIBC·아이벤스·BNG 이틀째 접속 중단, 파키스탄 중앙은행 모바일 결제 플랫폼 접속 장애 · 각 기관 '예방 차원 보안 점검·패치'이라 설명 · 실제 공격 피해 여부 미확인",
    "pocLabel": "머니투데이(로이터 인용) 12-30 20:03 · 벨기에 데그루프 피터컴 온라인 서비스 이틀째 중단(예방 차원 보안 점검) · 네덜란드 NIBC·아이벤스·BNG 온라인 플랫폼 접속 중단, NIBC 일부 재개 후 재중단 · 파키스탄 중앙은행 일부 모바일 결제 플랫폼 접속 장애, 이지파이사·재즈캐시 장애 신고 · 공격 피해 여부·복구 시점 미공개",
    "title": "[해외·금융] AI 해킹 경계에 세계 금융권 온라인 서비스 잇단 중단…벨기에·네덜란드 은행, 파키스탄 중앙은행",
    "summary": (
        "**AI(인공지능)를 활용한 사이버 위협**에 대한 경계로 세계 주요 금융기관의 온라인 서비스가 제한되거나 중단되고 있다고 로이터통신이 12월 30일(현지시간) 전했다(머니투데이 20시 3분 보도).\n\n"
        "**유럽** — 벨기에 금융기관 **데그루프 피터컴(Degroof Petercam)** 과 네덜란드 은행 **NIBC·아이벤스·BNG 3곳**이 **이틀 연속** 온라인 서비스 접속을 중단했다. 데그루프 피터컴은 “전 세계적으로 사이버 위협이 증가하는 가운데 IT팀이 철저한 보안 점검을 수행할 시간을 확보하려는 것”이라며 예방 차원이라고 강조했다. NIBC는 전날 한때 재개했다가 다시 중단했고, 아이벤스는 홈페이지 접속은 재개했으나 모바일 앱 복구 작업이 진행 중이며, BNG는 서비스 장애가 이날까지 이어질 것으로 예상했다.\n\n"
        "**파키스탄** — 파키스탄 중앙은행의 일부 모바일 결제 플랫폼에 접속 장애가 발생했고, 은행과 결제 사업자들이 시스템 업그레이드·보안 패치를 하면서 디지털 뱅킹과 온라인 결제에 차질이 생겼다. 최대 모바일 전자지갑 **이지파이사·재즈캐시** 이용자들이 접속 불가를 신고했으나 양사는 사이버 공격 피해를 부인하며 예방 차원의 유지보수라고 설명했다.\n\n"
        "**확인 한계** — 각 기관은 실제 침해·공격 피해 여부와 서비스 완전 복구 시점을 밝히지 않았다."
    ),
    "pocDetail": (
        "확인된 것: 머니투데이 12-30 20:03(로이터 인용) — 벨기에 데그루프 피터컴·네덜란드 NIBC·아이벤스·BNG 온라인 서비스 이틀째 중단, 예방 차원 보안 점검, NIBC 재중단, 아이벤스 앱 복구 중, BNG 장애 지속 예상 · 파키스탄 중앙은행 모바일 결제 플랫폼 접속 장애, 이지파이사·재즈캐시 이용자 장애 신고, 양사 공격 피해 부인·예방 차원 유지보수 설명.\n"
        "확인되지 않은 것: 실제 AI 해킹·침해 발생 여부, 공격 주체, 서비스 복구 시점, 피해 금융기관 범위."
    ),
    "action": (
        "① 해외 은행·결제 서비스 이용자는 서비스 점검 안내를 확인하고, 이 기간을 노린 은행 사칭 문자·앱 설치 요구에 주의한다. "
        "② 금융기관 보안 담당자는 AI 자동화 공격 대비 이상거래 탐지·다중 인증·API 이상 호출 차단을 점검하고, 비상시 온라인 서비스 차단 절차를 정비한다."
    ),
    "links": [
        {"label": "머니투데이 — AI 해킹당하기 전에 접속부터 막았다…세계 금융권 비상 (12-30 20:03, 로이터 인용)", "url": "https://www.mt.co.kr/world/2026/12/30/2026123019505867821"}
    ],
    "date": D
})

# 7. Lara Translate 침해 확인
new_items.append({
    "id": "2026-12-30-lara-translate-breach-api-credentials-email-password-hashes-extortion",
    "category": "global",
    "severity": "low",
    "pocStatus": "na",
    "severityLabel": "[해외·AI번역] 번역 API 기업 Lara Translate, 12월 말 시스템 무단 접근 확인 — 등록 이메일·API 자격증명·프로필명·비밀번호 해시 노출 · 번역 데이터·번역 메모리·용어집·결제정보는 미영향 · API 키 교체·비밀번호 변경(12-30 18:00 CET) 권고 · 협박(익스토션) 그룹이 자료 유출",
    "pocLabel": "Lara Translate 공지(12-30) · BleepingComputer 12-30 10:12 UTC(19:12 KST) · 12월 말 일부 시스템 무단 접근 · 노출: 등록 이메일, API 자격증명, 프로필명, 비밀번호 해시(이메일·비밀번호 로그인 계정) · 미노출: 번역 데이터(인코그니토·러닝 모드), 내 번역, 번역 메모리·용어집, 결제수단·청구정보 · 12-30 18:00 CET 비밀번호 변경 기한, 미변경 시 자동 초기화",
    "title": "[해외·AI번역] Lara Translate 침해 확인…API 자격증명·비밀번호 해시 노출, 익스토션 그룹 유출 후 API 키 교체 권고",
    "summary": (
        "번역 API·서비스 기업 **Lara Translate(Translated)** 가 12월 말 일부 시스템에 **무단 접근**이 있었고 계정 정보와 **API 자격증명**이 노출됐다고 12월 30일 공지했다. 익스토션(협박 유출) 그룹이 자료를 공개한 뒤 확인된 사고로, BleepingComputer가 19시 12분(10:12 UTC) 보도했다.\n\n"
        "**노출 항목** — 등록 이메일 주소, **API 자격증명**, 이메일·비밀번호 인증 계정의 프로필 이름과 **비밀번호 해시**(복원 불가 형태). **번역 데이터(인코그니토·러닝 모드), 내 번역, 번역 메모리·용어집, 결제수단·청구 정보는 영향받지 않았다**고 밝혔다.\n\n"
        "**조치 권고** — ▲API 자격증명을 새로 만들어 기존 키를 비활성화하고 앱·CAT 도구·연동 설정에 모두 교체 ▲이메일·비밀번호 로그인 계정은 **12월 30일 18시 CET**까지 비밀번호를 변경(미변경 시 자동 초기화). Google·Apple·SSO 로그인 계정은 비밀번호 조치가 필요 없다. Lara는 영향 시스템을 보호 조치했고 조사를 이어가고 있다."
    ),
    "pocDetail": (
        "확인된 것: Lara Translate 보안 공지(2026-12-30) — 2026년 12월 말 일부 시스템 무단 접근, 등록 이메일 주소·API 자격증명·프로필명·비밀번호 해시 노출, 번역 데이터·내 번역·번역 메모리·용어집·결제수단·청구정보 미영향, API 자격증명 교체·비활성화 절차, 12-30 18:00 CET 비밀번호 변경 기한 및 자동 초기화 · BleepingComputer 보도(12-30 10:12 UTC 집계) — 익스토션 그룹이 자료 유출 후 회사가 확인.\n"
        "확인되지 않은 것: 침해 일시·경로, 공격자·그룹명, 영향 계정 수, 익스토션 금액."
    ),
    "action": (
        "① Lara Translate API를 쓰는 기업·개발자는 기존 API 키를 비활성화하고 새 키로 교체하며, 코드·CI·번역 연동 도구 전체에 반영한다. "
        "② 이메일·비밀번호 로그인 계정은 비밀번호를 변경하고, 다른 서비스와 같은 비밀번호를 썼다면 그곳도 바꾼다. "
        "③ 노출된 이메일을 겨냥한 피싱·자격증명 재사용 시도를 주의하고 계정 로그인 기록을 확인한다."
    ),
    "links": [
        {"label": "Lara Translate — Security incident: what happened and what you need to do (12-30)", "url": "https://support.laratranslate.com/en/security-incident-what-happened-and-what-you-need-to-do"},
        {"label": "Threat Intel (BleepingComputer 인용) — Lara Translate confirms data breach after extortion group leaks data (12-30)", "url": "https://threatintel.cc/2026/12/30/lara-translate-confirms-data-breach.html"}
    ],
    "date": D
})

with open(BASE, "r", encoding="utf-8") as f:
    data = json.load(f)

existing_ids = {x["id"] for x in data}
for it in new_items:
    assert it["id"] not in existing_ids, it["id"]
    assert it["category"] in ("incident", "vuln", "global"), it["id"]
    assert it["date"] == D, it["id"]
    assert it["links"] and all(l.get("url", "").startswith("http") for l in it["links"]), it["id"]
    for k in ("summary", "pocDetail", "action", "severityLabel", "pocLabel", "title"):
        assert "\\n" not in it[k], (it["id"], k)
    data.append(it)

with open(BASE, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("total", len(data))
