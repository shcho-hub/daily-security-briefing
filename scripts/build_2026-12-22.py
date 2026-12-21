# -*- coding: utf-8 -*-
import json, os, re

D = "2026-12-22"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
items = []

def add(**kw):
    kw.setdefault("date", D)
    items.append(kw)

# 1 Linksys Velop
add(
 id="2026-12-22-linksys-velop-ln1100-cve-2026-156256-ble-btsetup-cmd-injection-10-0",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 00:38 KST 등재 · Linksys Velop LN1100 3개 펌웨어(1.0.9.216616·1.0.1.213146·1.0.8.216033) · BLE btsetup 프로비저닝 GATT 서비스 /usr/bin/btsetup sub_13778의 X-JNAP-Authorization 인자 OS 명령 주입(CWE-77/78) · CVSS 3.1 10.0(CVSS4 9.3) AV:N/AC:L/PR:N/UI:N/S:C · 공개 PoC 존재 · 제조사 무응답, 수정 펌웨어 미공개",
 pocStatus="poc",
 pocLabel="NVD 2026-12-21 15:38 UTC(12/22 00:38 KST) 등재 · CVSS 3.1 10.0(AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H), CVSS4 9.3 · GitHub jackkkk0112/vuls report-8.md 공개 PoC · VulDB vuln/462022 · 제조사 조기 연락에 무응답",
 title="[NVD] Linksys Velop LN1100 BLE 프로비저닝 명령 주입(CVE-2026-156256, CVSS 10.0)…공개 PoC, 수정 펌웨어 없음",
 summary=(
  "**Linksys Velop LN1100** 공유기·메시 노드의 펌웨어 **1.0.9.216616·1.0.1.213146·1.0.8.216033**에서 **BLE btsetup 프로비저닝 GATT 서비스**가 **X-JNAP-Authorization** 인자를 처리할 때 OS 명령 주입이 가능한 **CVE-2026-156256**(CVSS 3.1 **10.0**, CVSS4 9.3)이 12월 22일 00:38(한국시간) NVD에 등재됐다.\n\n"
  "**영향** — 취약점은 `/usr/bin/btsetup`의 `sub_13778`에 있다(CWE-77·CWE-78). 공격 벡터는 AV:N/AC:L/PR:N/UI:N/S:C로, 인증 없이 네트워크에서 원격으로 명령을 실행할 수 있다고 평가됐다. NVD 설명은 저전력(BLE) 프로비저닝 경로를 통해 원격에서 시작될 수 있다고 적고 있다.\n\n"
  "**악용·패치** — 공개 익스플로잇(PoC)이 GitHub에 게시돼 있고 NVD는 '공개돼 사용될 수 있다'고 표기했다. 연구자는 제조사에 조기 연락했지만 응답이 없었다고 전했으며, 등재 시점까지 **수정 펌웨어는 공개되지 않았다**.\n\n"
  "**실무 판단** — Velop LN1100은 가정·소규모 사무실 메시 와이파이에 널리 쓰인다. 패치가 나오기 전까지는 별도 경계(게스트 네트워크 분리·관리 인터페이스 접근 차단)로 노출을 줄이고, 제조사 공지를 주기적으로 확인해야 한다."),
 pocDetail=(
  "확인된 것: NVD 등재(2026-12-21 15:38 UTC/12-22 00:38 KST), CVE-2026-156256, CVSS 3.1 10.0(AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H)·CVSS4 9.3, 영향 'Linksys Velop LN1100 1.0.9.216616/1.0.1.213146/1.0.8.216033', 구성요소 'BLE btsetup Provisioning GATT Service' `/usr/bin/btsetup` `sub_13778`, 인자 'X-JNAP-Authorization' OS 명령 주입(CWE-77/CWE-78), GitHub PoC(jackkkk0112/vuls report-8.md), VulDB 462022, 제조사 무응답.\n"
  "확인되지 않은 것: 수정 펌웨어 버전·일정, 실제 악용 사례, CISA KEV 등재, 국내 이용자 피해."),
 action=(
  "① Linksys Velop LN1100을 쓰고 있다면 현재 펌웨어 버전(1.0.9.216616·1.0.1.213146·1.0.8.216033)을 확인하고 Linksys 보안 공지에서 수정 펌웨어를 확인한다. "
  "② 패치 전까지 BLE 프로비저닝 기능을 닫거나, 물리적으로 가까운 공격에 대비해 가정·사무실 내 신뢰할 수 없는 기기 배치를 줄이고 관리자 비밀번호를 바꾼다. "
  "③ 외부에 노출된 관리 페이지·포트포워딩을 점검하고, 비정상 설정 변경·재부팅·신규 계정 생성을 모니터링한다."),
 links=[
  {"label":"NVD — CVE-2026-156256 (Linksys Velop LN1100, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156256"},
  {"label":"GitHub — jackkkk0112/vuls Linksys Velop LN11 1.0.9.216616 BLE btsetup pre-auth injection (report-8)","url":"https://github.com/jackkkk0112/vuls/blob/main/Linksys/Velop_LN11_1.0.9.216616/8_ble_btsetup_preauth_injection/report-8.md"},
  {"label":"VulDB — CVE-2026-156256 (462022)","url":"https://vuldb.com/vuln/462022"},
 ],
)

# 2 TOTOLINK
add(
 id="2026-12-22-totolink-ca3000x-poe-a950rg-cve-2026-156281-156338-156347-public-poc",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 00:38 KST 등재 · TOTOLINK CA3000X-PoE 9.4.0cu.905 shttpd 인증 우회(CVE-2026-156281, 10.0) · A950RG 4.1.2cu.5268_B20221104 cloudupdate_check OS 명령 주입(CVE-2026-156347, 9.6) · firewall.so 스택 버퍼 오버플로(CVE-2026-156338, 9.1) · 3건 모두 공개 PoC",
 pocStatus="poc",
 pocLabel="NVD 2026-12-21 15:38 UTC(12/22 00:38 KST) 등재 · CVSS 3.1 10.0/9.6/9.1 · GitHub doanmanhducz/TOTOLINK PoC 2건, VulDB 462119·462141·462150, Appattic AA-2026-007 · 제조사 무응답",
 title="[NVD] TOTOLINK 공유기 3건(CVSS 10.0·9.6·9.1)…CA3000X-PoE 인증 우회·A950RG 명령 주입, 공개 PoC",
 summary=(
  "12월 22일 00:38(한국시간) NVD에 **TOTOLINK** 장비 3건의 크리티컬 취약점이 공개 PoC와 함께 등재됐다.\n\n"
  "**① CA3000X-PoE 9.4.0cu.905 — CVE-2026-156281 (CVSS 10.0, CVSS4 9.3)** — `/usr/sbin/shttpd` 요청 디스패처에서 인자 `t/p`를 조작해 부적절 인증(CWE-287)을 유발한다. 원격에서 시작할 수 있으며, 공개 익스플로잇이 있다(VulDB 462119, Appattic AA-2026-007).\n\n"
  "**② A950RG 4.1.2cu.5268_B20221104 — CVE-2026-156347 (CVSS 9.6, CVSS4 8.6)** — `/bin/cloudupdate_check`의 `parse_upgserver_info`가 `magicid/url` 인자를 처리할 때 OS 명령 주입(CWE-77/78)이 발생한다. PR:N·UI:R로, 공개 PoC(GitHub doanmanhducz/TOTOLINK)가 있다.\n\n"
  "**③ A950RG 같은 펌웨어 — CVE-2026-156338 (CVSS 9.1, CVSS4 8.5)** — `/lib/cste_modules/firewall.so`의 `setPortForwardRules`가 `Comment` 인자를 처리할 때 스택 기반 버퍼 오버플로(CWE-119/121)가 발생한다. PR:H(인증된 공격자) 조건이며 공개 PoC가 있다.\n\n"
  "NVD는 세 건 모두 '익스플로잇이 공개돼 사용될 수 있다'고 적고 있고, 제조사에 조기 연락했으나 응답하지 않았다고 전했다. 수정 펌웨어는 등재 시점까지 공개되지 않았다."),
 pocDetail=(
  "확인된 것: NVD 등재(CVE-2026-156281 CVSS 3.1 10.0·CVE-2026-156347 9.6·CVE-2026-156338 9.1, 2026-12-21 15:38 UTC), 영향 버전 CA3000X-PoE 9.4.0cu.905·A950RG 4.1.2cu.5268_B20221104, 공개 PoC(VulDB 462119/462141/462150, GitHub doanmanhducz/TOTOLINK), Appattic AA-2026-007.\n"
  "확인되지 않은 것: 제조사 수정 펌웨어·권고, 실제 악용 사례, KEV 등재 여부, 국내 유통 모델의 펌웨어 버전."),
 action=(
  "① TOTOLINK CA3000X-PoE·A950RG 등 해당 모델을 자산 목록에서 찾아 인터넷 직접 노출(원격 관리·UPnP·포트포워딩)을 차단한다. "
  "② 제조사 수정 펌웨어가 나오면 즉시 적용하고, 패치 전까지 관리 인터페이스를 신뢰된 망·VPN 뒤로 제한한다. "
  "③ 공유기 설정 변경·클라우드 업데이트 설정·방화벽 규칙 변화와 비정상 아웃바운드 통신을 모니터링한다."),
 links=[
  {"label":"NVD — CVE-2026-156281 (TOTOLINK CA3000X-PoE, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156281"},
  {"label":"NVD — CVE-2026-156347 (TOTOLINK A950RG cloudupdate_check, CVSS 9.6)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156347"},
  {"label":"NVD — CVE-2026-156338 (TOTOLINK A950RG setPortForwardRules, CVSS 9.1)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156338"},
  {"label":"Appattic — AA-2026-007","url":"https://www.appattic.com/cyber/advisories/aa-2026-007"},
 ],
)

# 3 OpenPanel
add(
 id="2026-12-22-openpanel-cve-2026-156530-webhook-template-sandbox-escape-9-9",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 00:38 KST 등재 · OpenPanel 3.38.0 미만 웹훅 JavaScript 템플릿 검증기 샌드박스 탈출(CWE-94) → 쓰기 권한 프로젝트 멤버가 호스트 코드 실행(CVSS 3.1 9.9, CVSS4 9.4) · 워커 DB·ClickHouse·Redis 자격증명 탈취 가능 · 3.38.0에서 수정",
 pocStatus="none",
 pocLabel="NVD 2026-12-21 15:38 UTC(12/22 00:38 KST) 등재 · CVSS 3.1 9.9(AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H) · GitHub Security Advisory GHSA-8vg5-8rxw-wx38 · VulnCheck 권고 · 공개 PoC·실제 악용 확인 없음",
 title="[NVD] OpenPanel 웹훅 샌드박스 탈출(CVE-2026-156530, CVSS 9.9)…프로젝트 멤버가 호스트 코드 실행",
 summary=(
  "오픈소스 웹 분석 플랫폼 **OpenPanel 3.38.0 미만**에서 **웹훅 JavaScript 템플릿 검증기**의 샌드박스를 탈출해 **쓰기 권한이 있는 프로젝트 멤버**가 호스트 영역 코드를 실행할 수 있는 **CVE-2026-156530**(CVSS 3.1 **9.9**, CVSS4 9.4)이 12월 22일 00:38(한국시간) NVD에 등재됐다.\n\n"
  "**원리** — 공격자는 콜백 매개변수를 통해 `globalThis`와 `Reflect`를 가리고(shadow), 허용 목록에 있는 메서드 이름에 빌트인을 다시 바인딩해 호스트 `Function`에 도달한다. 이후 명령을 실행하고 워커의 데이터베이스, **ClickHouse**, **Redis** 자격증명을 읽을 수 있다(CWE-94).\n\n"
  "**조건·수정** — 공격 벡터는 AV:N·AC:L·PR:L·UI:N·S:C다. 인증 자체는 필요 없지만 프로젝트 쓰기 권한은 있어야 한다. 수정 버전은 **3.38.0**이며 GitHub Security Advisory(GHSA-8vg5-8rxw-wx38)와 VulnCheck 권고가 공개됐다. 등재 시점까지 공개 PoC나 실제 악용 정황은 확인되지 않았다."),
 pocDetail=(
  "확인된 것: NVD 등재(2026-12-21 15:38 UTC), CVE-2026-156530, CVSS 3.1 9.9(AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H)·CVSS4 9.4, 영향 'OpenPanel before 3.38.0', 내용 '웹훅 JS 템플릿 검증 샌드박스 탈출 → 호스트 코드 실행·ClickHouse/Redis 자격증명 노출', GHSA-8vg5-8rxw-wx38, 수정 3.38.0.\n"
  "확인되지 않은 것: 공개 PoC·익스플로잇 코드, 실제 악용 사례, 국내 도입 기관."),
 action=(
  "① OpenPanel을 3.38.0 이상으로 즉시 업그레이드한다. "
  "② 업그레이드 전까지 외부 사용자에게 프로젝트 쓰기 권한 부여를 제한하고, 웹훅 템플릿을 편집할 수 있는 계정을 최소화한다. "
  "③ 워커·ClickHouse·Redis 자격증명을 교체하고, 비정상 웹훅 요청·아웃바운드 연결을 점검한다."),
 links=[
  {"label":"NVD — CVE-2026-156530 (OpenPanel, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156530"},
  {"label":"GitHub Advisory — GHSA-8vg5-8rxw-wx38 (OpenPanel webhook template sandbox escape)","url":"https://github.com/Openpanel-dev/openpanel/security/advisories/GHSA-8vg5-8rxw-wx38"},
  {"label":"VulnCheck — OpenPanel before 3.38.0 Webhook Template Sandbox Escape RCE","url":"https://www.vulncheck.com/advisories/openpanel-before-3.38.0-webhook-template-sandbox-escape-rce-via-validate-ts"},
 ],
)

# 4 mcp-python-interpreter
add(
 id="2026-12-22-mcp-python-interpreter-cve-2026-155815-unauthenticated-rce-9-8",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 04:18 KST 등재 · mcp-python-interpreter 1.2.4~1.2.5 streamable-http·sse 전송에 인증 누락(CWE-306) · 기본 0.0.0.0:8000 바인딩, Dockerfile 기본 HTTP 전송·DNS 리바인딩 보호 비활성 · run_python_code가 eval/exec로 임의 코드 실행(CVSS 3.1 9.8, CVSS4 9.3)",
 pocStatus="none",
 pocLabel="NVD 2026-12-21 19:18 UTC(12/22 04:18 KST) 등재 · CVSS 3.1 9.8(AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H) · VulnCheck 권고 · GitHub Teycir/mcp-python-interpreter-cve·이슈 #17 · 공개 PoC·실제 악용은 미확인",
 title="[NVD] mcp-python-interpreter 무인증 RCE(CVE-2026-155815, CVSS 9.8)…HTTP 전송 기본 노출",
 summary=(
  "MCP(Model Context Protocol) 서버 **mcp-python-interpreter 1.2.4~1.2.5**에서 **streamable-http·sse 전송 계층에 인증이 빠져** 있는 **CVE-2026-155815**(CVSS 3.1 **9.8**, CVSS4 9.3)가 12월 22일 04:18(한국시간) NVD에 등재됐다.\n\n"
  "**원리** — 서버는 기본적으로 `0.0.0.0:8000`에 바인딩되며, `run_python_code` 도구가 호출자가 보낸 파이썬 코드를 서버 프로세스의 `eval()`·`exec()`로 전체 빌트인과 함께 실행한다(CWE-306). 프로젝트 Dockerfile은 HTTP 전송을 기본으로 켜 두고 DNS 리바인딩 보호도 꺼 둔다. 따라서 **네트워크에서 접근 가능한 무인증 클라이언트**가 MCP 핸드셰이크를 마치고 `run_python_code`를 호출해 서버 권한으로 임의 코드를 실행할 수 있다.\n\n"
  "**판단** — AI 에이전트·개발 워크플로에서 MCP 서버를 Docker로 띄워 쓰는 환경이 노출되기 쉽다. 등재 시점까지 공개 PoC나 실제 악용 정황은 확인되지 않았고, 수정 버전은 NVD 설명에 적혀 있지 않아 저장소·권고 확인이 필요하다."),
 pocDetail=(
  "확인된 것: NVD 등재(2026-12-21 19:18 UTC/12-22 04:18 KST), CVE-2026-155815, CVSS 3.1 9.8·CVSS4 9.3, 영향 1.2.4~1.2.5, 인증 누락(streamable-http·sse, 기본 0.0.0.0:8000), run_python_code eval/exec, Dockerfile 기본 HTTP·DNS 리바인딩 보호 비활성, 참조 VulnCheck·GitHub Teycir/mcp-python-interpreter-cve·이슈 #17.\n"
  "확인되지 않은 것: 수정 버전, 공개 익스플로잇, 실제 악용 사례, KEV 등재 여부."),
 action=(
  "① mcp-python-interpreter 1.2.4~1.2.5를 쓰는 개발·CI 환경을 확인하고, 업스트림 권고의 수정 버전으로 올리거나 HTTP·SSE 전송을 비활성화한다. "
  "② 불가피하면 0.0.0.0 노출을 막고 localhost·사설망·인증 프록시 뒤로 제한하며 컨테이너 권한을 최소화한다. "
  "③ 외부에 열린 MCP 포트(8000)를 스캔·차단하고, 비정상 프로세스·아웃바운드 통신 흔적을 점검한다."),
 links=[
  {"label":"NVD — CVE-2026-155815 (mcp-python-interpreter, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-155815"},
  {"label":"VulnCheck — mcp-python-interpreter through 1.2.5 unauthenticated RCE via HTTP transport","url":"https://www.vulncheck.com/advisories/mcp-python-interpreter-through-1.2.5-unauthenticated-remote-code-execution-via-http-transport"},
  {"label":"GitHub — yzfly/mcp-python-interpreter issue #17","url":"https://github.com/yzfly/mcp-python-interpreter/issues/17"},
 ],
)

# 5 Ivanti
add(
 id="2026-12-22-ivanti-cloud-itsm-suspended-credential-database-ms365-artex",
 category="global", severity="high",
 severityLabel="Ivanti 12/21 03:22 UTC(12:22 KST) ITSM 클라우드 전 환경 서비스 중단 · 고객 공유 자격증명 DB 접근 확인, 탈취 자격증명이 소수 고객 Microsoft 365·Entra 앱 로그인에 악용(Nomios 12/20 01:38 UTC 탐지) · 첫 활동 12/17 WAZ, 12/20 추가 환경 · Ivanti 'ARTEX 등 AI 도구의 자동 공격, 제로데이 아님' · 복구 일정 미정, 30종 자격증명 교체 권고",
 pocStatus="exploited",
 pocLabel="Ivanti 고객 권고(12/21 21:36 갱신)·상태페이지(03:22 UTC 중단) · Nomios UK SOC 2026-12-20 01:38 UTC부터 Entra 앱 자격증명 로그인 시도·Graph 조회 관측 · ITHN 12/21 18:53 UTC 보도 · Ivanti '자격증명 DB 접근 확인, 소수 고객 환경에 악용' · 실제 악용 진행 중",
 title="Ivanti, 클라우드 ITSM 전면 중단…고객 자격증명 DB 접근, 탈취 자격증명이 Microsoft 365 로그인에 악용",
 summary=(
  "**Ivanti**가 자체 클라우드 **ITSM(IT 서비스 관리)** 서비스를 전 세계적으로 **중단**했다. 고객이 Ivanti ITSM과 공유한 **자격증명 데이터베이스가 접근당했고**, 그 자격증명이 **소수 고객 환경**에 실제로 악용된 정황이 확인돼서다. 12월 21일 03:22 UTC(한국시간 **12:22**) 상태 페이지 공지로 시작해 같은 날 18:05 UTC까지 거의 매시간 업데이트가 이어졌고, 복구 시점은 공지되지 않았다(회사는 \"지킬 수 없는 날짜는 말하지 않겠다\"고 했다).\n\n"
  "**무슨 일이 있었나** — Ivanti 권고에 따르면 첫 의심 활동은 **12월 17일(목) WAZ 환경**에서 기록됐고, 12월 20일부터 **다른 환경에서도 활동**이 관측됐다. 의심 로그인은 처음 **홍콩·중국·싱가포르**에서 시작했으며 다른 지역으로 옮겨갈 수 있다고 했다. Ivanti는 12월 19일 WAZ에 한정된 것으로 파악했으나, 접근 기록을 다시 보니 17일부터였고 20일에는 다른 환경으로 번졌다고 정정했다. 전체 13개 ITSM·ITAM 클라우드 환경이 목록에 올라 있다(C1·FFZ·IAZ·IRW·LDZ·NSZ·NVZ·NVW·TTZ·WAZ·Ch-NVZ·IRW TRY·NVW TRY).\n\n"
  "**자격증명이 어떻게 쓰였나** — Ivanti 파트너 **Nomios UK**의 SOC는 **12월 20일 01:38 UTC**부터 Ivanti ITSM 통합과 연결된 **Microsoft Entra 애플리케이션**에 대해 애플리케이션 자격증명으로 로그인을 시도한 것을 탐지했다. 일부는 성공했고 뒤이어 **Microsoft Graph** 요청으로 디렉터리 정보 등 통합이 가진 권한 범위 안의 자원을 조회했다. 통합은 사용자 비밀번호·MFA 없이 자체 시크릿으로 애플리케이션으로 로그인하기 때문에, 자격증명을 가진 쪽은 **MFA 챌린지 없이** 인증할 수 있다.\n\n"
  "**Ivanti 판단** — Ivanti는 \"**ARTEX를 포함한 AI 도구에서 비롯된 자동화 공격**이 정식 기능을 악용한 것\"이라며 \"현재로서는 **제로데이 취약점이 사용됐다고 보지 않는다**\"고 밝혔다(근거는 공개하지 않음). 테스트 통합 자격증명 DB에 접근한 것으로 보이며, **소수 고객**의 데이터만 영향을 받았을 수 있다고 보고 해당 고객에게 연락했다. 데이터가 실제 유출됐는지는 아직 확인되지 않았다.\n\n"
  "**지금 해야 할 일** — Ivanti는 **30종의 자격증명·시크릿 교체**를 권고하며, 이메일·협업(Exchange/EWS, Gmail, Graph, Teams, SMTP)과 ID·접근관리(ADFS/SAML, LDAP, Entra ID, OIDC)부터 우선 교체하라고 했다. **12월 17일 이후** 의심스러운 애플리케이션 로그인과 Graph 활동(Mail.ReadWrite·Mail.Send·User.Read.All·Directory.Read.All 권한 앱)을 확인하고, 의심 IP 23개·홍콩·중국·싱가포르·텐센트 IP 차단·지오펜싱을 권고했다. 재해복구(DR) 인프라로 전환하지 않은 이유는 \"ARTEX 공격의 성격 때문\"이라고 했다."),
 pocDetail=(
  "확인된 것: Ivanti 고객 권고(hub.ivanti.com 'Ivanti IT Service Management Security Incident', 12/21 03:23 생성·21:36 갱신) — ITSM 클라우드 전 환경 중단(03:22 UTC), 13개 환경 목록, 첫 활동 12/17 WAZ·12/20 추가 환경, 의심 로그인 홍콩·중국·싱가포르, 고객 공유 자격증명 DB 접근, 소수 고객 환경에 자격증명 악용, 'ARTEX 등 AI 도구 자동 공격·제로데이 아님', 30종 자격증명 교체 권고·의심 IP 23개, 복구 일정 없음. Nomios UK SOC — 12/20 01:38 UTC부터 Entra 앱 자격증명 로그인 시도, 일부 성공 후 Graph 조회. ITHN 12/21 18:53 UTC 보도.\n"
  "확인되지 않은 것: 침입 경로(자격증명 DB에 어떻게 접근했는지), 영향 고객 수, 실제 데이터 유출 여부, 복구 시점, ARTEX 연관성에 대한 독립 검증."),
 action=(
  "① Ivanti 클라우드 ITSM 통합을 쓰는 조직은 이메일·ID 통합부터 시크릿·API 키·서비스 계정 자격증명을 즉시 교체하고 기존 값이 더 이상 동작하지 않는지 확인한다. "
  "② Entra ID에서 12월 17일 이후 서비스 주체(애플리케이션) 로그인·Microsoft Graph 활동과 Mail.ReadWrite·Mail.Send·User.Read.All·Directory.Read.All 권한 앱을 점검하고, 불필요 권한을 축소한다. "
  "③ 의심 IP(홍콩·중국·싱가포르·텐센트 대역) 차단·지오펜싱을 적용하고 로그인·감사 로그를 보존한다."),
 links=[
  {"label":"The Hacker News — Ivanti Takes Cloud ITSM Offline After Attackers Use Stolen Credentials to Access Microsoft 365 (2026-12-21)","url":"https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html"},
  {"label":"Ivanti — Ivanti IT Service Management Security Incident (고객 권고, 수시 갱신)","url":"https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US"},
  {"label":"Nomios UK — Ivanti ITSM incident: Nomios SOC findings & guidance","url":"https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/"},
  {"label":"Ivanti Cloud Status — Incident","url":"https://status.ivanticloud.com/incidents/25bwc1m88sl6"},
 ],
)

# 6 Google Messages RCS
add(
 id="2026-12-22-google-messages-rcs-attachment-chain-zero-click-tinyscheme-fixed",
 category="vuln", severity="medium",
 severityLabel="연구자 Gabriele Digregorio 공개(ITHN 12/22 03:09 KST) · Google Messages RCS 첨부 파일명 경로 순회 → 앱 내부 설정 파일 위조 → 스팸 분류기 컴포넌트 로드 → TinyScheme 인터프리터·힙 손상으로 제로클릭 네이티브 코드 실행 · Google 9/2 신고·9/23 접수·11/19 5,000달러 보상 · 빌드 328483063·329290063에서 차단, 실제 공격 미확인",
 pocStatus="poc",
 pocLabel="ITHN 2026-12-21 18:09 UTC(12/22 03:09 KST) 보도 · 연구자 기술 분석(towerofhanoi.it) 공개 · Google VRP 2026-09-02 신고·09-23 접수·11-19 novelty bonus $5,000 · Pixel 9 Pro XL에서 시연, 신뢰도 제한 · 실제 악용 사례 없음(연구 데모)",
 title="연구진, Google Messages RCS 첨부 취약점으로 제로클릭 코드 실행 시연…최신 빌드에서 차단",
 summary=(
  "보안 연구자 **가브리엘레 디그레고리오(Gabriele Digregorio)**가 **Google Messages**의 RCS 첨부 파일 처리 취약점을 연쇄해, 사용자가 아무것도 누르지 않아도 **안드로이드 폰의 Google Messages 프로세스 안에서 네이티브 코드를 실행**하는 체인을 공개했다(The Hacker News 12월 22일 03:09 KST 보도).\n\n"
  "**체인 구조** — ① 앱이 수신 RCS 첨부를 백그라운드에서 자동 내려받을 때 **파일명 경로 순회**(`../`로 시작하는 이름)로 첨부 폴더 밖에 파일을 쓴다. ② 앱 내부 저장소에 **스팸 필터 컴포넌트 설정 파일(MDD)을 위조해** 심는다. ③ 앱 재시작 후 위조 설정이 로드돼 스팸 검사가 공격자가 심은 파일을 가리킨다. ④ 저장되지 않은 번호가 보낸 일반 문자 한 통이 검사를 촉발해 내장 **TinyScheme 인터프리터**와 **힙 메모리 손상** 버그를 거쳐 공격자의 네이티브 프로그램을 실행한다.\n\n"
  "**조건·한계** — 연구자는 **Pixel 9 Pro XL**에서 시연했지만 힙 상태·빌드별 주소에 의존해 **완전히 안정적이지는 않다**고 밝혔다. 실패하면 문자를 한 번 더 보내 재시도할 수 있고, 심긴 파일은 앱 데이터를 지우기 전까지 백도어처럼 남는다. 작업 중인 RCS 계정이 필요하고, 앱의 자체 전송 기능은 파일명을 잘라내므로 RCS 서비스로 직접 보내야 한다. **실제 악용 사례는 보고되지 않았다.**\n\n"
  "**구글 조치** — 9월 2일 신고, 9월 23일 접수, 11월 19일 독창성 보너스 5,000달러를 지급했다. 수신 파일명을 마지막 구성요소로 자르는 수정이 빌드 **328483063**에서 전체 적용됐고, 악용된 두 컴포넌트 형식(TinyScheme·구형 TFLite) 거부가 **329290063**에서 들어갔다. 다만 `.bak` 복구·위조 MDD 설정·두 번째 경로 순회·스팸 분류기 촉발 경로·힙 손상 등 나머지 단계 일부는 기사 기준으로 수정 표에 '아니오'로 남아 있다."),
 pocDetail=(
  "확인된 것: ITHN 2026-12-21 18:09 UTC 보도, 연구자 기술 분석(towerofhanoi.it/writeups/google-messages-rcs-rce/), Pixel 9 Pro XL 시연, Google VRP 신고 2026-09-02·접수 09-23·보너스 11-19, 수정 빌드 328483063(파일명)·329290063(TinyScheme·구형 TFLite 거부), 실제 공격 없음.\n"
  "확인되지 않은 것: CVE 번호, 영향받은 구체적 버전 범위, 나머지 체인 단계의 패치 여부(연구자 재구성에 한정), 다른 기기에서의 재현성."),
 action=(
  "① Google Play에서 Google Messages를 최신 빌드로 업데이트한다(328483063 이상, 가능하면 329290063 이상). "
  "② 고위험 사용자는 설정에서 RCS 기능을 검토하고, 의심스러운 번호의 RCS 첨부·문자를 열지 않는다. "
  "③ 알 수 없는 문자가 반복 수신되거나 앱이 비정상 종료·동작하면 앱 데이터를 초기화하고 최신 빌드·보안 패치를 확인한다."),
 links=[
  {"label":"The Hacker News — Researcher Chains RCS Attachment Flaw to Zero-Click Code Execution in Google Messages (2026-12-22)","url":"https://thehackernews.com/2026/12/researcher-chains-rcs-attachment-flaw.html"},
  {"label":"Gabriele Digregorio — Google Messages RCS RCE writeup","url":"https://towerofhanoi.it/writeups/google-messages-rcs-rce/"},
 ],
)

# 7 Silver Fox ValleyRAT
add(
 id="2026-12-22-silver-fox-valleyrat-belarus-telegram-phishing-kaspersky",
 category="global", severity="medium",
 severityLabel="Kaspersky 2026-12 관측(2026-10 활동)·ITHN 12/22 02:56 KST 보도 · 중국 Silver Fox(중간 신뢰도)가 벨라루스 표적으로 확장 · 텔레그램 피싱 ZIP 내 악성 LNK → PowerShell → 측면 로딩(chgport.exe→LoggerCollector.dll→BBC.bin)으로 ValleyRAT(myABC.dll) 설치 · vmtoolsd.exe로 레지스트리 자동 실행 지속성",
 pocStatus="exploited",
 pocLabel="Kaspersky Securelist 2026-12 보고서(2026-10 활동 관측)·ITHN 2026-12-21 17:56 UTC 보도 · Silver Fox 귀속 중간 신뢰도 · 실제 악용 캠페인 관측 · IOC: 82.23.246[.]75, 137.220.155[.]23, Yonhu-55.zip, myABC.dll",
 title="중국 연계 Silver Fox, 텔레그램 피싱으로 벨라루스에 ValleyRAT 유포…표적 지역 확장",
 summary=(
  "주로 아시아와 러시아를 노려 온 중국 해킹 조직 **Silver Fox**(Kaspersky 귀속 **중간 신뢰도**)가 **벨라루스**를 겨냥한 캠페인을 벌인 것이 2026년 10월 관측됐다고 Kaspersky가 공개했다(The Hacker News 12월 22일 02:56 KST 보도).\n\n"
  "**수법 변화** — 그동안 세금 테마 피싱 메일과 인기 소프트웨어 악성 설치파일을 썼던 이 조직은 이번에 **텔레그램 피싱 메시지**로 방식을 바꿨다. 발주서(purchase order) 미끼 ZIP 안의 **악성 Windows 바로가기(LNK)**를 실행하면 난독화된 PowerShell이 다단계로 동작한다. 외부 서버 `82.23.246[.]75`에서 `Yonhu-55.zip`을 받아 압축을 풀고, 정상 프로그램 `chgport.exe`(퉁화순 소프트웨어 구성요소)로 `LoggerCollector.dll`을 측면 로딩해 `BBC.bin`(또는 `PW.bin`)의 암호화된 셸코드를 실행, `137.220.155[.]23`에서 **ValleyRAT**(`myABC.dll`)을 내려받는다.\n\n"
  "**지속성·기능** — VMware Tools 정상 바이너리 `vmtoolsd.exe`로 `gmodule-2.0.dll`을 측면 로딩해 레지스트리 자동 실행 키에 `chgport.exe`를 등록한다. ValleyRAT(Winos 4.0)은 정보 수집·명령 실행·원격 제어 기능을 갖춘 RAT이다.\n\n"
  "**판단** — Silver Fox는 이전에도 텔레그램·위챗·QQ·왓츠앱으로 접근했고, 이번 표적은 기존 아시아·러시아 중심에서 벨라루스로 확장된 정황을 보여준다."),
 pocDetail=(
  "확인된 것: Kaspersky Securelist 보고(2026-10 관측), ITHN 2026-12-21 17:56 UTC 보도, Silver Fox 중간 신뢰도 귀속, 텔레그램 피싱→ZIP 내 LNK→난독화 PowerShell→Yonhu-55.zip(82.23.246[.]75)→chgport.exe/LoggerCollector.dll/BBC.bin→ValleyRAT myABC.dll(137.220.155[.]23), vmtoolsd.exe/gmodule-2.0.dll 레지스트리 지속성.\n"
  "확인되지 않은 것: 영향 피해자 수·명칭, 벨라루스 외 추가 표적국, 캠페인의 평가 단계."),
 action=(
  "① 텔레그램·메신저로 받은 발주서·계약서 ZIP·LNK 첨부는 열지 말고, 발신자를 아는 경우에도 별도 경로로 확인한다. "
  "② EDR·백신에서 chgport.exe·vmtoolsd.exe의 비정상 DLL 로딩과 BBC.bin/PW.bin·myABC.dll·LoggerCollector.dll 파일·레지스트리 Run 키를 점검한다. "
  "③ 의심 IOC(82.23.246[.]75, 137.220.155[.]23) 차단과 함께 PowerShell 스크립트 실행 로그를 확인한다."),
 links=[
  {"label":"The Hacker News — Suspected Silver Fox Hackers Target Belarus With ValleyRAT in Telegram Phishing Attacks (2026-12-22)","url":"https://thehackernews.com/2026/12/suspected-silver-fox-hackers-target.html"},
  {"label":"Kaspersky Securelist — ValleyRAT targets Belarus","url":"https://securelist.com/tr/valleyrat-targets-belarus/122281/"},
 ],
)

# 8 ShinyHunters suspect
add(
 id="2026-12-22-shinyhunters-suspect-murder-plot-google-researcher-court",
 category="global", severity="low",
 severityLabel="네덜란드 로테르담 법원 12/21 첫 공개 심리 · ShinyHunters 혐의 24세 페핀 판 데어 스탑, 구글 연구자 오스틴 라슨과 전 조직원 암살 교사 혐의 부인 · '진심 아니었다' 주장 · 9/15 체포, 오디도·포른허브·티켓마스터 침해 연관",
 pocStatus="na",
 pocLabel="ITHN 12/22 03:33 KST 보도 · WIRED·RTL Nieuws·NOS 보도 · 네덜란드 검찰 공소 사실 · 피고 부인, 9월 15일 체포 후 구금 중",
 title="ShinyHunters 피의자, 구글 연구자·전 동료 암살 교사 혐의…로테르담 법원 첫 공개 심리",
 summary=(
  "데이터 갈취 그룹 **ShinyHunters** 연루 혐의로 구속된 **24세 페핀 판 데어 스탑(Pepijn van der Stap)**이 12월 21일(현지시간) 네덜란드 로테르담 법원의 첫 공개 심리에서 **두 사람을 살해하려 했다**는 혐의를 부인했다.\n\n"
  "**검찰 주장** — 표적은 구글에서 이 그룹을 수사한 위협 인텔리전스 연구자 **오스틴 라슨(Austin Larsen)**과, 프랑스에서 구금 중인 전 ShinyHunters 구성원 **아델 E.(Adel E.)**다. 검찰은 판 데어 스탑이 살해 대가를 약속하고 표적 정보를 공유했다고 했다. 의뢰 상대는 '알렉스'라는 이름을 쓴 인물이라고 WIRED가 전했다.\n\n"
  "**피고 측 입장** — 판 데어 스탑은 이 지시를 \"진지한 의도가 아니었다\"고 말했고, 변호인은 상대를 붙잡아 두려는 무의미한 대화였다고 주장했다. 경찰은 9월 15일 체포한 뒤 9월 29일 공개했고, 노트북에서 해외에서 실행될 예정인 두 건의 살인 관련 정보를 찾았다고 밝혔다. 경찰은 ShinyHunters를 **오디도(600만 고객 이상)·포른허브·티켓마스터** 대형 유출과 연결한다. 라슨은 구글을 이번 달까지 다니다 모바일 보안업체 iVerify의 위협 인텔리전스 책임자로 옮겼다."),
 pocDetail=(
  "확인된 것: ITHN 2026-12-21 18:03 UTC 보도, 로테르담 법원 공개 심리(12/21), 검찰 공소 사실(구글 연구자 Austin Larsen·Adel E. 살해 교사), 피고 Pepijn van der Stap(24) 부인, 2026-09-15 체포·09-29 공개, 경찰의 오디도·포른허브·티켓마스터 연관 발표, WIRED·RTL·NOS 보도.\n"
  "확인되지 않은 것: 혐의의 사실 여부(재판 전), 살해 의뢰의 실제 실행 여부, ShinyHunters 내 역할에 대한 확정 판단."),
 action=(
  "① 보안·위협 인텔리전스 종사자는 온라인 신상 노출·SNS를 점검하고, 표적형 사칭·보이스피싱에 대비한다. "
  "② ShinyHunters 관련 서비스(오디도·티켓마스터 등) 이용자는 비밀번호·2단계 인증을 재점검한다. "
  "③ 이번 사건은 수사·재판 단계로, 그룹 연관 유출의 후속 정보는 공식 수사기관 발표로 확인한다."),
 links=[
  {"label":"The Hacker News — ShinyHunters Suspect Accused of Plotting to Kill Former Google Researcher and Ex-Group Member (2026-12-22)","url":"https://thehackernews.com/2026/12/shinyhunters-suspect-accused-of.html"},
  {"label":"WIRED — Accused ShinyHunters hacker allegedly tried to have a Google researcher killed","url":"https://www.wired.com/story/accused-shinyhunters-hacker-allegedly-tried-to-have-a-google-researcher-killed/"},
  {"label":"NOS — Moordopdracht van Nederlandse hacker (24) was gericht op Google-onderzoeker","url":"https://nos.nl/artikel/2644903-moordopdracht-van-nederlandse-hacker-24-was-gericht-op-google-onderzoeker"},
 ],
)

# 9 Nestle
add(
 id="2026-12-22-nestle-breach-1-million-accounts-hibp-cabal-emperador",
 category="global", severity="medium",
 severityLabel="BleepingComputer 12/21 07:56 ET(12/21 21:56 KST) 보도 · HIBP 'The Cabal' 공개 Entra ID 디렉터리에서 100만+ 고유 이메일 확인 · 이름·직책·전화번호·소속·지역 포함 · Emperador 51GB·3억6,000파일 주장, 8,000만 달러 요구 · Nestlé '직원·소비자·파트너 일부 데이터 무단 접근 확인'",
 pocStatus="exploited",
 pocLabel="BleepingComputer 2026-12-21 12:56 UTC 보도 · HIBP 2026-12-20(일) 확인 · The Cabal 62MB 압축본(약 987,400레코드), Emperador 218.4KB 공개·51GB/36만 파일 주장·8,000만 달러 요구 · BleepingComputer 샘플 대조로 동일 Entra ID 레코드 확인",
 title="네슬레 데이터 유출…HIBP \"100만 개 이상 계정 이메일 확인\", 엑스트라전션 그룹 2곳 주장",
 summary=(
  "유출 알림 서비스 **Have I Been Pwned(HIBP)**이 스위스 식품 대기업 **네슬레(Nestlé)** 시스템을 침해했다고 주장하는 공격자들이 **100만 개 이상 계정**의 이메일 주소와 개인정보를 탈취했다고 밝혔다(BleepingComputer 12월 21일 보도, 한국시간 21:56).\n\n"
  "**무슨 일** — 네슬레는 약 2주 전 \"사이버보안 사고를 조사 중\"이라고 밝혔고, 이후 \"직원과 일부 소비자·파트너 데이터를 포함한 회사 데이터에 제3자 무단 접근\"을 확인했다고 인정했다. 협박 그룹 **Emperador**는 218.4KB 분량을 공개하며 51GB(36만 파일, Entra ID 레코드·직원 사진·결제 로그·재무·고객 정보·SAP 직무 데이터 등)를 빼냈다고 주장하고 **8,000만 달러**를 요구했다. **The Cabal**도 약 987,400개 레코드를 담은 62MB 압축본을 공개했다.\n\n"
  "**확인 내용** — BleepingComputer가 양쪽 샘플을 대조해 동일한 Microsoft Entra ID 사용자 레코드(계정 식별자·이름·이메일·직책·부서)와 사내 직원 계정·외부 게스트 계정을 확인했다. HIBP는 The Cabal의 자료에서 **100만 개 이상의 고유 이메일 주소**와 이름·직책·전화번호·근무처·지역 정보를 확인했다고 밝혔다.\n\n"
  "**판단** — 영업 비밀보다는 직원·게스트 계정 디렉터리 성격이 강해 표적형 피싱·사칭에 악용될 수 있다. 네슬레는 당국과 영향 대상자에게 알렸고 외부 전문가와 조사 중이라고 했다."),
 pocDetail=(
  "확인된 것: BleepingComputer 2026-12-21 12:56 UTC 보도, HIBP 확인(100만+ 고유 이메일, 이름·직책·전화번호·근무처·지역), The Cabal 62MB/약 987,400 Entra ID 레코드, Emperador 218.4KB 공개·51GB/36만 파일 주장·8,000만 달러 요구, 네슬레 확인 성명, BleepingComputer 샘플 대조.\n"
  "확인되지 않은 것: 실제 유출 규모에 대한 네슬레의 공식 수치, 공격자들의 주장 전체의 진위, 해커의 정체·침입 경로."),
 action=(
  "① 네슬레 직원·협력사·게스트 계정 소유자는 네슬레 안내를 확인하고 비밀번호·2단계 인증을 재설정한다. "
  "② 네슬레를 사칭한 채용·결제·계정 확인 메일·문자는 공식 경로로 확인하고, 링크·첨부를 열지 않는다. "
  "③ 기업 보안팀은 협력사·게스트 계정 권한과 Entra ID 디렉터리 노출 범위를 점검한다."),
 links=[
  {"label":"BleepingComputer — Nestlé data breach exposed information of 1 million accounts (2026-12-21)","url":"https://www.bleepingcomputer.com/news/security/nestl-data-breach-exposed-information-of-1-million-accounts/"},
 ],
)

# 10 Coinbase AU10TIX
add(
 id="2026-12-22-coinbase-au10tix-kyc-breach-texas-17-382",
 category="global", severity="medium",
 severityLabel="BleepingComputer 12/22 00:26 KST 보도 · 신원확인 업체 AU10TIX 플랫폼 취약점 악용(11/25 발견, 12/5 공개) → Coinbase 고객 KYC 정보 접근 · 텍사스 AG 신고서 17,382명(텍사스 거주) · 이름·신분증 번호·생년월일·신분증 사진 링크 노출, SSN·카드·계좌·비밀번호는 미노출",
 pocStatus="exploited",
 pocLabel="BleepingComputer 2026-12-21 15:26 UTC 보도 · Coinbase 텍사스 법무장관 제출서(17,382명) · AU10TIX 12/5 성명(플랫폼 취약점 악용, 수시간 내 수정) · Coinbase 고객 통지서 12/18 발송 · 실제 악용 사례 확인",
 title="코인베이스, 신원확인 업체 AU10TIX 침해로 고객 KYC 정보 노출…텍사스만 1만7,382명",
 summary=(
  "암호화폐 거래소 **코인베이스(Coinbase)**가 신원확인(KYC) 위탁 업체 **AU10TIX**가 해킹당해 자사 고객의 **KYC 검증 정보**가 노출됐다고 밝혔다(BleepingComputer 12월 22일 00:26 KST 보도).\n\n"
  "**경위** — AU10TIX는 11월 25일 자사 시스템의 취약점을 악용한 무단 접근을 발견해 수시간 내 수정하고 12월 5일 공개했다. 코인베이스는 \"이번 사고는 AU10TIX가 소유·운영하는 시스템에서만 발생했으며 코인베이스 시스템과는 무관\"이라고 했다. 지난 금요일(12월 18일) 영향 대상자에게 통지서를 보냈다.\n\n"
  "**노출 정보** — 이름, 정부 발급 신분증의 번호·생년월일, 고객이 제출한 **신분증 이미지·사진 링크**. 코인베이스는 주민등록번호(SSN)·신용카드·계좌번호·사용자명·비밀번호 등 계정에 직접 접근할 수 있는 정보는 포함되지 않았다고 밝혔다. 영향 인원 전체는 공개하지 않았으나 텍사스주 법무장관 제출서에는 **텍사스 거주 17,382명**이 데이터에 접근당했다고 적혀 있다.\n\n"
  "**판단** — 신분증 사본은 본인 사칭·계정 개설·표적 피싱에 악용될 수 있다. AU10TIX는 여러 고객사를 둔 업체여서 다른 서비스 이용자도 영향 여부를 확인할 필요가 있다."),
 pocDetail=(
  "확인된 것: BleepingComputer 2026-12-21 15:26 UTC 보도, AU10TIX 11/25 발견·12/5 공개·수시간 내 수정, Coinbase 통지서 12/18, 텍사스 AG 신고 17,382명, 노출 항목(이름·신분증 번호·생년월일·신분증 사진 링크), 미노출 항목(SSN·카드·계좌·사용자명·비밀번호).\n"
  "확인되지 않은 것: 전 세계 영향 인원, 다른 AU10TIX 고객사 피해 범위, 실제 남용 사례."),
 action=(
  "① 코인베이스 통지를 받았거나 신분증을 제출한 적이 있으면 신분증 사본을 이용한 사칭·피싱에 주의한다. "
  "② 코인베이스 계정 비밀번호·2단계 인증·출금 허용 목록을 점검하고, 신분증 재제출·계정 확인을 요구하는 메일은 공식 앱에서 확인한다. "
  "③ 신분증 번호·사진이 노출된 경우 신용 조회·이상 거래 모니터링을 켜 둔다."),
 links=[
  {"label":"BleepingComputer — Coinbase discloses vendor data breach exposing KYC verification info (2026-12-21)","url":"https://www.bleepingcomputer.com/news/security/coinbase-discloses-vendor-data-breach-exposing-kyc-verification-info/"},
 ],
)

# 11 ARTEX Okta
add(
 id="2026-12-22-artex-okta-o-unc-103-us-chipmakers-federal-agencies",
 category="global", severity="high",
 severityLabel="Okta Threat Intelligence 보고·BleepingComputer 12/22 04:02 KST · ARTEX 프레임워크로 미국 반도체·연방기관·미디어 겨냥 클러스터 O-UNC-103 · Vapor Panda TTP 중첩(귀속 낮은 신뢰도) · 11월 초 시작, 12/11까지 · 고권한 계정 탈취 자격증명·MFA 미적용 정책이 침입 경로 · AI 에이전트가 계정 생성·MFA 재설정·OAuth 시크릿 수집",
 pocStatus="exploited",
 pocLabel="BleepingComputer 2026-12-21 19:02 UTC 보도 · Okta Threat Intelligence 분석(O-UNC-103) · 2026-11 초 시작~12/11 활동 · 실제 침해 관측(고권한 계정 자격증명·API/세션 토큰), 피해 기관명 비공개",
 title="Okta \"ARTEX 활용 공격, 美 반도체·연방기관·미디어 겨냥\"…AI 에이전트가 권한 재설정",
 summary=(
  "중국의 이익을 대변하는 것으로 추정되는 위협 클러스터 **O-UNC-103**이 **ARTEX** 공격 프레임워크를 사용해 **미국 반도체 제조사·연방기관·미디어** 등을 겨냥한 공격을 벌였다고 **Okta Threat Intelligence**가 공개했다(BleepingComputer 12월 22일 04:02 KST).\n\n"
  "**표적·기간** — Okta는 이 클러스터가 과거 중국 위협 그룹 **Vapor Panda**의 인프라·전술과 겹친다고 보지만 귀속 신뢰도는 높지 않다고 밝혔다. 표적 범위는 반도체 설계·파운드리·하드웨어 공급사, 데이터센터 소프트웨어, 희토류 공급사, AI·양자컴퓨팅 투자사, 미 연방 규제기관, 싱크탱크·정치단체, 통신사, 연구기관, 미·영 미디어 등이다. 공격은 **11월 초** 반도체 업계에서 시작해 미디어·출판으로 옮겨 갔고 마지막 활동은 **12월 11일**이다.\n\n"
  "**공격 수법** — 대부분 **유효한 계정 자격증명 또는 API·세션 토큰**으로 초기 접근에 성공했으며, 비밀번호가 주어진 모든 성공적 침입에서 **정책상 MFA가 요구되지 않았다**. 침입 후 **AI 에이전트가 신규 계정을 만들어 지속성을 확보**하고 고권한 계정의 비밀번호·MFA를 재설정해 정상 관리자를 밀어냈다. OAuth 클라이언트 시크릿 추가 수집과 OAuth 2.0 오설정(오픈 리다이렉트·안전하지 않은 그랜트·JWT 서명 검증 미흡) 탐색도 관측됐다. 피해자는 마이크로소프트 365, 클라우드 관리 콘솔, 개발 도구, CI/CD, 데이터베이스, VPN까지 접근당했다.\n\n"
  "**특징** — 한 OS에서 세션을 시작해 몇 초 만에 다른 OS에서 끝내는 등 AI 사용의 흔적이 뚜렷했다. Okta는 피해·표적 기관명과 데이터 유출 여부는 밝히지 않았다."),
 pocDetail=(
  "확인된 것: BleepingComputer 2026-12-21 19:02 UTC 보도, Okta Threat Intelligence 클러스터 O-UNC-103, ARTEX 사용, Vapor Panda TTP 중첩(낮은 신뢰도), 표적 산업 목록, 11월 초 시작~12월 11일 활동, 초기 접근(유효 자격증명·API/세션 토큰), MFA 정책 미적용, AI 에이전트의 계정 생성·MFA 재설정·OAuth 시크릿 수집, 접근 자원(M365·클라우드 콘솔·CI/CD·DB·VPN).\n"
  "확인되지 않은 것: 피해·표적 기관명, 유출 데이터 여부, 공식 귀속."),
 action=(
  "① 고권한 계정·서비스 계정에 대해 조건부 액세스로 MFA를 강제하고, 예외·취약 MFA 우회 조건을 점검한다. "
  "② OAuth 앱·서비스 주체의 권한과 클라이언트 시크릿을 감사하고 미사용·과도한 권한을 제거한다. "
  "③ 비정상적인 신규 계정 생성·MFA 재설정·관리자 비밀번호 변경·OAuth 오설정 탐색 로그를 모니터링하고, CI/CD·클라우드 콘솔의 세션 토큰 유출을 점검한다."),
 links=[
  {"label":"BleepingComputer — AI-powered ARTEX attacks target US chipmakers, federal agencies (2026-12-21)","url":"https://www.bleepingcomputer.com/news/security/ai-powered-artex-attacks-target-us-chipmakers-federal-agencies/"},
 ],
)

# 12 Vuread Makangs
add(
 id="2026-12-22-vuread-makangs-member-phone-email-leak",
 category="incident", severity="low",
 severityLabel="내외경제TV 12/22 보도(뷰리드 안내문 인용) · 11/26 03:40~12:43 마캉스 서버 로그 조회 기능 접근 제한 우회로 로그 파일 유출 · 회원 휴대전화번호·이메일 주소 · 아이디·비밀번호는 미유출 · 같은 날 차단·기능 제거, 12/4 공지 · 피해 인원 미공개",
 pocStatus="na",
 pocLabel="내외경제TV 2026-12-22 보도 · 뷰리드 안내문(12/4) · LeakDex·대한민국 해킹 트래커 기록 · 침해 인지 2026-11-26 16:18, 접근 차단 17:47",
 title="마캉스 운영사 뷰리드, 로그 조회 기능 우회로 회원 휴대전화번호·이메일 유출",
 summary=(
  "생활 서비스 **마캉스**를 운영하는 **뷰리드**가 서버 로그 조회 기능의 접근 제한을 우회한 외부 접근으로 일부 회원의 **휴대전화번호와 이메일 주소**가 유출됐다고 안내했다(내외경제TV 12월 22일 보도).\n\n"
  "**경위** — 11월 26일 오전 3시 40분부터 낮 12시 43분까지 로그 조회 기능 접근 제한을 우회한 불법 접근으로 로그 파일이 유출됐고, 회사는 같은 날 오후 4시 18분 유출 사실을 인지했다. 오후 5시 47분 우회 경로를 차단하고 해당 기능을 운영 서버에서 제거했다. 12월 4일 안내문을 올리며 안내가 늦어진 점을 사과했다.\n\n"
  "**범위** — 확인된 유출 항목은 휴대전화번호·이메일 주소 2종이다. 회사는 아이디·비밀번호 등 계정 정보는 유출되지 않아 계정에는 위험이 없다고 밝혔다. 피해 인원은 기사에 공개되지 않았다."),
 pocDetail=(
  "확인된 것: 내외경제TV 2026-12-22 보도·뷰리드 안내문, 발생·인지 2026-11-26, 로그 조회 기능 접근 제한 우회, 유출 항목 휴대전화번호·이메일 주소, 아이디·비밀번호 미유출, 차단·기능 제거.\n"
  "확인되지 않은 것: 피해 인원, 공격자·경로, 실제 2차 피해."),
 action=(
  "① 마캉스 회원은 휴대전화번호·이메일을 악용한 스미싱·피싱에 주의하고, 계정 비밀번호를 다른 곳과 다르게 둔다. "
  "② 마캉스를 사칭한 안내·프로모션 링크는 공식 앱·고객센터에서 확인한다."),
 links=[
  {"label":"대한민국 해킹 트래커 — 마캉스 일부 회원 휴대전화번호·이메일 주소 유출 (2026-12-22)","url":"https://hacking-tracker.live/cases/makangs-vuread-2026/"},
  {"label":"LeakDex — 마캉스(뷰리드) 로그 조회 우회로 회원정보 유출","url":"https://leakdex.co.kr/incident/b442b7a7-d12b-4203-b9fc-201ca3276197/"},
 ],
)

# 13 Matong backfill
add(
 id="2026-12-22-matong-lsinnovation-member-info-leak-suspected-backfill",
 category="incident", severity="low",
 severityLabel="[보완] 더퍼블릭 12/21 보도·내외경제TV 12/22 보도 · 마사지·에스테틱 예약 앱 마통(엘에스이노베이션) 12/6 23:30 외부 비인가 접근 인지 · 아이디·닉네임·휴대전화번호·암호화 비밀번호 유출 가능성, 실제 유출·범위 조사 중 · 앱 다운로드 100만+, KISA·개보위 신고",
 pocStatus="na",
 pocLabel="더퍼블릭 2026-12-21 보도·회사 사과문 · LeakDex·대한민국 해킹 트래커 기록 · 인지 2026-12-06 23:30 · 12/9 앱 보안 업데이트 · 피해 인원 미공개",
 title="[보완] 예약 앱 '마통' 해킹…회원 아이디·전화번호 등 유출 가능성, 범위 조사 중",
 summary=(
  "마사지·에스테틱·왁싱 업소 예약 앱 **마통**(운영사 ㈜엘에스이노베이션)이 **12월 6일 23시 30분경** 외부 비인가 접근에 따른 침해사고를 인지하고 조사 중이라고 밝혔다(더퍼블릭 12월 21일, 내외경제TV 12월 22일 보도).\n\n"
  "**가능 유출 항목** — 회원 아이디, 닉네임, 휴대전화번호, 암호화된 비밀번호. 실제 유출 여부와 정확한 피해 범위는 조사 중이며, 사과문에 전체 회원 수·대상자 수는 적히지 않았다. 앱 다운로드 수는 100만 회를 넘는다.\n\n"
  "**조치** — 회사는 KISA에 침해사고를, 개인정보보호위원회에 유출 사실을 신고하고 수사 의뢰도 했다. 12월 9일 앱 보안 업데이트를 배포했고, 유출이 확인됐거나 가능성이 있는 회원에게 개별 안내할 예정이라고 했다. 한 이용자는 12월 15일 구글 플레이 리뷰에 유출 이후 보이스피싱 전화를 받았다고 주장했고, 회사는 18일 사과 답글을 달았다."),
 pocDetail=(
  "확인된 것: 더퍼블릭 2026-12-21 보도·회사 사과문, 인지 2026-12-06 23:30, 가능 유출 항목(아이디·닉네임·휴대전화번호·암호화 비밀번호), KISA·개보위 신고·수사 의뢰, 12/9 앱 업데이트, 다운로드 100만+, 미확인 이용자 보이스피싱 주장.\n"
  "확인되지 않은 것: 실제 유출 여부·피해 인원, 침입 경로, 통지 적법성(인지 후 72시간 내 통지는 확인되지 않음)."),
 action=(
  "① 마통 회원은 앱을 최신 버전으로 업데이트하고, 앱 안내에 따라 휴대전화번호 인증 후 비밀번호를 바꾼다. "
  "② 같은 비밀번호를 쓰는 다른 서비스도 함께 변경하고, 회사·수사기관을 사칭하는 전화·문자에 주의한다."),
 links=[
  {"label":"LeakDex — 마통(㈜엘에스이노베이션) 외부 비인가 접근으로 회원정보 유출 우려","url":"https://leakdex.co.kr/incident/c2d8f251-2a8a-4c4a-af99-45e7833151c8/"},
  {"label":"대한민국 해킹 트래커 — 마통 회원 개인정보 유출 가능성 (2026-12-21)","url":"https://hacking-tracker.live/cases/matong-lsinnovation-2026/"},
 ],
)

# 14 Belgium/Portugal/ECB follow-up
add(
 id="2026-12-22-belgium-spf-finances-600k-portugal-cgd-ecb-cash-followup",
 category="global", severity="medium",
 severityLabel="[후속] SBS 12/22 06:23·YTN 05:25·SBS Biz 04:22 KST·RTP 12/21 · 벨기에 SPF Finances 납세자 약 60만 명(인구 5%) 유출, 2만7,000건은 주소·계좌번호 포함 · 포르투갈 국영 최대은행 CGD 웹·앱 접속 차단(계좌 침해 증거 없음) · ECB 감독위원 투오미넨 '비상 현금 확보', 올해 은행 사고 45→90건·40%는 제3자 제공업체",
 pocStatus="na",
 pocLabel="SBS·YTN·SBS Biz(2026-12-22), RTP(2026-12-21) · 벨기에 연방재무부 12/21 발표 · CGD 성명 12/21 · ECB 감독위원 Anneli Tuominen Handelsblatt 인터뷰 · 전날 보완 항목의 수치·확산 후속",
 title="[후속] 벨기에 세무당국 60만 명 유출·포르투갈 국영은행 접속 차단…ECB \"비상 현금 대비\"",
 summary=(
  "전날(12월 21일) 보완 항목으로 다룬 **벨기에 연쇄 사이버공격**의 구체 수치와 확산 정황이 12월 22일 새벽 국내 보도(SBS·YTN·SBS Biz)로 전해졌다.\n\n"
  "**벨기에 SPF Finances** — 연방 재무부는 12월 21일(현지시간) 최근 며칠 사이 사이버 공격으로 개인정보를 도난당했다고 밝혔다. 피해 납세자는 약 **60만 명**으로 벨기에 인구(약 1,180만 명)의 5%에 달한다. 이름·우편번호 등이 유출됐고, 이 가운데 약 **2만 7,000건**에는 주소와 은행계좌번호도 포함됐으나 유출 데이터만으로 계좌에 접근할 수는 없다고 당국은 전했다. 벨기에 재무부는 지난 10월에도 전산망 공격으로 세금 포털 접속을 차단한 바 있다.\n\n"
  "**포르투갈 CGD** — 포르투갈 국영이자 최대 은행인 **카이샤제랄드데포지투스(CGD)**도 같은 날 성명을 내고 사이버 공격으로 웹사이트와 앱 접근을 일시 차단했다고 밝혔다. 전날 발생한 해킹을 내부 보안 시스템으로 탐지했으며 고객·계좌 정보 침해 증거는 확인되지 않았다고 했다.\n\n"
  "**ECB 권고** — 유럽중앙은행(ECB) 감독위원 **아넬리 투오미넨**은 독일 경제지 한델스블라트 인터뷰에서 \"누구도 자기 돈이 사라질까 봐 겁낼 필요는 없다\"면서도 \"은행 고객들은 더 많은 지연과 장애에 대비해야 한다\"며 소액의 비상 현금을 준비하라고 권고했다. ECB에 보고된 은행 사이버 공격은 지난해 45건에서 올해 **90건**으로 늘었고 특히 하반기에 급증했으며, 사고의 **40%는 제3자 서비스 제공업체**에서 비롯됐다고 했다.\n\n"
  "**맥락** — 이달 들어 스페인 국영 철도, 벨기에 우편(bpost), 프랑스 경제재정부·보건부, 유로스타, 라이언에어 결제 대행업체(고객 50만 명) 등이 잇따라 해킹 피해를 입었고, 지난달에는 프랑스 지방은행 크레디뮈튀엘아르케아에서 은행 자금 약 1억 1,800만 유로(약 1,686억 원)가 빠져나갔다."),
 pocDetail=(
  "확인된 것: SBS·YTN·SBS Biz 2026-12-22 보도, RTP 2026-12-21 보도 — 벨기에 SPF Finances 약 60만 명(인구 5%), 2만 7,000건 주소·계좌번호 포함, CGD 웹·앱 차단·계좌 침해 증거 없음, ECB 투오미넨의 현금 준비 권고, 은행 사고 45→90건·하반기 급증·40% 제3자 제공업체, 프랑스 크레디뮈튀엘아르케아 1억 1,800만 유로.\n"
  "확인되지 않은 것: 벨기에 사고의 공격 주체·연관성, CGD 사고 원인·피해 여부, 향후 추가 확산."),
 action=(
  "① 유럽 은행·여행·결제 서비스를 이용 중이라면 공식 앱·웹 공지를 확인하고, 결제 지연·장애에 대비해 대체 결제 수단을 준비한다. "
  "② 벨기에 세무당국 사칭 환급·세금 안내 메일·문자는 공식 포털에서 확인하고 링크를 누르지 않는다. "
  "③ 기업은 제3자 결제·위탁 업체의 보안 사고 대비 절차(연락망·지급 대체 경로)를 점검한다."),
 links=[
  {"label":"SBS — 유럽 은행·세무당국 줄줄이 해킹…\"현금 챙겨라\" (2026-12-22 06:23)","url":"https://news.sbs.co.kr/news/endPage.do?news_id=N1008903683"},
  {"label":"YTN — 유럽 세무당국·은행 해킹 확산...\"하반기 공격 급증\" (2026-12-22 05:25)","url":"https://www.ytn.co.kr/_ln/0104_202612220525507957"},
  {"label":"SBS Biz — 줄줄이 해킹에 뚫리는 유럽…ECB \"현금 챙겨놔야\" (2026-12-22 04:22)","url":"https://biz.sbs.co.kr/article/20000354205"},
 ],
)

# 15 Jeonbuk follow-up
add(
 id="2026-12-22-jeonbuk-9-affiliated-agencies-kakao-cloud-messenger-server-followup",
 category="incident", severity="high",
 severityLabel="[후속] 세계일보 12/22 01:51 KST · 전북도 9개 출연기관 공동업무시스템은 카카오 클라우드 기반·서버 20개 · 외부 공격자가 메신저 서버 비인가 접근해 서버 메모리·DB 정보 조회 정황 · 이메일·전화번호·아이디 유출 가능성, 설정 파일 변경 정황 확인",
 pocStatus="na",
 pocLabel="세계일보 2026-12-22 01:51 KST 보도(전북도 설명) · 사고 인지 12/18 20:53 · KISA·행안부·개보위 신고, 네트워크 분리 조치 · 유출 인원·범위 확인 중",
 title="[후속] 전북도 9개 기관 공동업무시스템, 카카오 클라우드 기반…메신저 서버 접근해 DB 조회 정황",
 summary=(
  "전북특별자치도 산하 출연기관 9곳이 함께 쓰는 **공동업무시스템** 침해의 구체 정황이 12월 22일 01시 51분 세계일보 보도로 추가로 드러났다.\n\n"
  "**시스템 구조** — 이 시스템은 **카카오 클라우드** 기반으로 운영되며 서버 20개 규모다. 도는 12월 18일 오후 8시 53분쯤 침해를 인지했다.\n\n"
  "**확인된 접근 정황** — 외부 공격자가 **메신저 서버**에 비인가 접근해 **서버 메모리 정보와 데이터베이스(DB) 정보를 조회**한 정황이 확인됐다. 이 과정에서 **이메일 주소, 전화번호, 아이디 등 개인정보가 유출됐을 가능성**이 있으며, **시스템 설정 파일이 변경된 정황**도 파악됐다. 이용자는 500여 명이며 유출 인원·범위는 확인 중이다.\n\n"
  "**조치** — 도는 12월 19일 대응팀을 구성하고 KISA·행정안전부·개인정보보호위원회에 신고했으며, 당일 네트워크 분리·차단 조치를 했다."),
 pocDetail=(
  "확인된 것: 세계일보 2026-12-22 01:51 KST 보도, 카카오 클라우드 기반·서버 20개, 메신저 서버 비인가 접근, 서버 메모리·DB 정보 조회 정황, 이메일·전화번호·아이디 유출 가능성, 설정 파일 변경 정황, 인지 12/18 20:53, KISA·행안부·개보위 신고·네트워크 분리.\n"
  "확인되지 않은 것: 실제 유출 인원·항목 확정, 공격자·침입 경로, 피해 기관별 범위."),
 action=(
  "① 전북도 산하기관 이용자·직원은 이메일·전화번호를 악용한 피싱·스미싱에 주의하고, 같은 비밀번호를 쓰는 계정을 바꾼다. "
  "② 공공기관은 클라우드 내부 메신저·협업 서버의 외부 노출과 관리자 인증, 설정 파일 무결성 모니터링을 점검한다."),
 links=[
  {"label":"세계일보 — 전북도 산하 출연기관 9곳, 공동 업무 시스템 '해킹' 의심 (2026-12-22 01:51)","url":"https://m.segye.com/ampView/20261221514708"},
 ],
)

out = os.path.join(DATA, D + ".json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(items), "items")

idx_path = os.path.join(DATA, "index.json")
idx = json.load(open(idx_path, encoding="utf-8"))
if D not in idx:
    idx.insert(0, D)
with open(idx_path, "w", encoding="utf-8") as f:
    json.dump(idx, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("index head:", idx[:3])
