# -*- coding: utf-8 -*-
"""2026-12-21 10:00 KST 3시간 모니터링 회차: 신규 9건을 오늘 파일에 이어 붙인다."""
import json, os

D = "2026-12-21"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(DATA, f"{D}.json")

with open(OUT, encoding="utf-8") as f:
    items = json.load(f)

have = {x.get("id") for x in items}
new = []

def add(**kw):
    kw.setdefault("date", D)
    if kw["id"] in have:
        return
    new.append(kw)

# 7 FreshBooks 후속(해결)
add(
 id="2026-12-21-freshbooks-incident-resolved-mcp-outage-followup",
 category="global", severity="low",
 severityLabel="FreshBooks 상태페이지 12/20 17:53 EST(12/21 07:53 KST) 'FreshBooks Incident' Resolved · 핵심 서비스 전체 정상화, 지원 포함 10개 구성요소 중 9개 정상·FreshBooks MCP만 별도 장애(17:54 EST identified) · 계정 정보 영향 징후 없음, 외부 보안업체 조사 계속 · 상태페이지 18:20 EST(08:20 KST) 갱신",
 pocStatus="na",
 pocLabel="FreshBooks 상태페이지·상태 API 2026-12-20 17:53 EST(12/21 07:53 KST) resolved 업데이트 확인(12/21 09:50 KST 조회) · 12/17 보안 위협 탐지 후 시스템 격리, 사흘여 만에 정상화 · MCP는 17:54 EST 별도 신규 장애 'identified' · 전체 지표 Partial System Outage 표시 유지",
 title="[후속] FreshBooks 사고 '해결'…핵심 서비스 전면 정상화, MCP 연결만 별도 장애 지속",
 summary=(
  "**FreshBooks**가 12월 20일 오후 5시 53분(미 동부시간, 한국시간 **12월 21일 07:53**) 상태 페이지에서 12월 17일 보안 위협으로 격리했던 사고를 **해결(Resolved)**로 전환했다. \"FreshBooks가 다시 온라인에 올랐고 핵심 서비스가 모두 정상 작동한다. 로그인해 인보이스 발행·수금·업무 처리를 다시 시작할 수 있다\"고 밝혔다.\n\n"
  "**복구 상태** — 상태 API 기준 FreshBooks 본체, 자동 지출 가져오기, FreshBooks Payments, Android·iOS 앱, 무료 인보이스 생성기, 웹사이트, Payroll, Billing and Upgrade가 모두 **정상(operational)**으로 돌아왔고 지원(Support)도 정상이다. 다만 **FreshBooks MCP는 17시 54분(07:54 KST) 별도의 신규 장애(identified)**로 등록돼 \"현재 이용할 수 없다\"며 여전히 Major Outage 상태다. 상태 페이지 전체 지표는 페이지 갱신 시각(18:20 EST, 08:20 KST)까지 '부분 시스템 장애(Partial System Outage)'로 표시된다.\n\n"
  "**데이터·조사** — 회사는 모니터링 단계 업데이트에서 \"지금까지 확인된 바로는 **계정 정보가 영향을 받았다는 징후가 없다**. 조사는 계속 진행 중이며 변동이 있으면 알리겠다\"고 했다. 12월 17일 '보안 위협'의 구체적 성격과 침입 경로는 아직 공개되지 않았고 외부 사이버보안 전문가 조사도 진행 중이다.\n\n"
  "**참고** — 중단 기간 결제·지급은 결제 파트너가 정상 처리했고, 구독 청구·연체료 부과는 없었다(12/20 FAQ·상태 페이지). 일부 은행 연결은 재연결이 필요할 수 있다."),
 pocDetail=(
  "확인된 것: FreshBooks 상태페이지·상태 API — 12/20 17:53:05 EST(12/21 07:53 KST) 'FreshBooks Incident' resolved('FreshBooks is back online, and our core services are fully operational'), 구성요소 10개 중 9개 operational·Support operational·FreshBooks MCP major_outage, 17:54:45 EST 신규 인시던트 'FreshBooks - MCP' identified('FreshBooks MCP is currently unavailable'), 페이지 갱신 18:20:25 EST(08:20 KST), 모니터링 업데이트('계정 정보 영향 징후 없음, 조사 계속'), 12/17 보안 위협 탐지 후 시스템 격리.\n"
  "확인되지 않은 것: 12월 17일 '보안 위협'의 구체적 성격(침해·랜섬웨어 여부), 공격자·침입 경로, 데이터 접근 여부 최종 조사 결과, MCP 장애의 원인과 복구 시점."),
 action=(
  "① FreshBooks 사용자는 로그인 후 비밀번호를 바꾸고 2단계 인증을 켜며, 12월 17~21일 중단 기간에 처리하지 못한 인보이스·결제·급여 내역을 먼저 확인한다. "
  "② MCP 연결(ChatGPT·Claude)과 AI 인보이스 작성 등 일부 기능은 아직 복구되지 않았으니 상태 페이지를 확인하고, '계정 확인·환불'을 요구하는 사칭 메일·문자 링크는 공식 상태 페이지·FAQ에서 직접 확인한다. "
  "③ 재사용 비밀번호를 쓰던 다른 계정도 함께 교체한다."),
 links=[
  {"label":"FreshBooks Status — 'FreshBooks Incident' resolved 업데이트(2026-12-20 17:53 EST)","url":"https://status.freshbooks.com/incidents/dt5v35rvyq3f"},
  {"label":"FreshBooks Status — FreshBooks MCP 장애(2026-12-20 17:54 EST identified)","url":"https://stspg.io/blm3mjt2j0h0"},
  {"label":"FreshBooks — December 2026 Incident FAQ","url":"https://support.freshbooks.com/hc/en-us/articles/51288418846861-December-2026-Incident-Frequently-Asked-Questions-FAQ"},
 ],
)

# 8 WeeChat CVE-2026-86036
add(
 id="2026-12-21-weechat-relay-auth-bypass-cve-2026-86036-cvss-10-0",
 category="vuln", severity="critical",
 severityLabel="NVD 12/21 08:05 KST 등재 · WeeChat 4.3.0~4.9.3 relay_auth_password_hash()가 'plain' 해시 알고리즘 처리 누락 → 비밀번호 없이 인증 통과(CVSS 3.1 10.0) · AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H · 기본 설정(password_hash_algo='*')+비밀번호 걸린 relay 노출 시 원격 세션 장악 · 4.9.4 패치 · 실제 악용 확인 안 됨",
 pocStatus="poc",
 pocLabel="NVD 2026-12-20 23:05 UTC(12/21 08:05 KST) 등재 · CNA GitHub 12/18 · GHSA-68ff-gq39-pqjm 권고문에 재현 요청(Authorization: Basic aGFzaDpwbGFpbjo= = hash:plain:)과 수정 diff 수록 · 실제 악용·CISA KEV 등재 확인 없음 · EPSS 약 0.9%",
 title="[NVD] WeeChat 릴레이 인증 우회(CVE-2026-86036, CVSS 10.0)…4.3.0~4.9.3, 4.9.4로 패치",
 summary=(
  "오픈소스 터미널 채팅 클라이언트 **WeeChat**의 릴레이(relay) 서버에서 **비밀번호 없이 인증을 통과**할 수 있는 **CVE-2026-86036**(CVSS 3.1 **10.0**)이 NVD에 12월 21일 08:05(한국시간) 등재됐다. GitHub(12/18)가 CNA로 등록했고 영향 버전은 **4.3.0~4.9.3**, **4.9.4**에서 수정됐다.\n\n"
  "**원인** — `src/plugins/relay/relay-auth.c`의 `relay_auth_password_hash()`는 해시 알고리즘을 switch로 분기하는데 `plain`(`RELAY_AUTH_PASSWORD_HASH_PLAIN = 0`)에 대한 case와 default가 없다. 클라이언트가 `hash:plain:`을 보내면 어느 case도 실행되지 않고 초기값 `rc = 0`('인증 OK')이 그대로 반환돼 비밀번호를 비교하지 않는다.\n\n"
  "**공격 경로** — ① HTTP API 프로토콜: `Authorization: Basic <base64(hash:plain:)>` 헤더 또는 `sec-websocket-protocol` 베어러 값만으로 인증 단계를 통과한다. ② weechat 프로토콜: 핸드셰이크에서 `password_hash_algo=plain`을 협상한 뒤 `init password_hash=plain:`을 보내면 통과한다. 기본 설정 `relay.network.password_hash_algo = \"*\"`가 plain을 허용하므로, **비밀번호를 설정한 기본 설정의 relay 리스너**(api 또는 weechat)가 네트워크에서 접근 가능하면 누구나 인증된 세션을 얻어 모든 버퍼를 읽고 명령을 실행할 수 있다.\n\n"
  "**대응** — WeeChat을 **4.9.4 이상**으로 즉시 올린다. 업그레이드 전까지는 relay 포트의 외부 노출을 차단하고 `relay.network.password_hash_algo`에서 plain을 제외한다. 실제 악용·CISA KEV 등재는 확인되지 않았으나 공개 권고문에 재현 요청 한 줄이 포함돼 있고 공격 복잡도가 낮아 노출된 relay는 우선 점검이 필요하다."),
 pocDetail=(
  "확인된 것: NVD 2026-12-20 23:05:27 UTC(12/21 08:05 KST) 등재, CVSS 3.1 10.0(AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H), CWE-287·CWE-288, 영향 '>= 4.3.0 < 4.9.4', 수정 4.9.4(GHSA-68ff-gq39-pqjm, v4.9.4 릴리스), 공개 권고문에 재현 요청(`GET /api/version` + `Authorization: Basic aGFzaDpwbGFpbjo=`)과 수정 diff 수록, EPSS 약 0.9%.\n"
  "확인되지 않은 것: 실제 악용 사례, CISA KEV 등재 여부, 국내 노출 relay 인스턴스."),
 action=(
  "① WeeChat relay를 운영 중이면 4.9.4 이상으로 즉시 업그레이드한다. "
  "② 패치 전에는 relay 포트의 인터넷 노출을 막고 신뢰망으로 제한하며 `relay.network.password_hash_algo`에서 plain을 제거한다. "
  "③ relay 접속 로그에서 `hash:plain`·`password_hash_algo=plain` 협상이나 비정상 접속 흔적을 점검한다."),
 links=[
  {"label":"NVD — CVE-2026-86036 (WeeChat relay 인증 우회, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-86036"},
  {"label":"GitHub Advisory — GHSA-68ff-gq39-pqjm (WeeChat relay plain 해시 인증 우회)","url":"https://github.com/weechat/weechat/security/advisories/GHSA-68ff-gq39-pqjm"},
  {"label":"GitHub — WeeChat v4.9.4 릴리스","url":"https://github.com/weechat/weechat/releases/tag/v4.9.4"},
 ],
)

# 9 Xen Orchestra CVE-2026-91974 / 91976 / 91975
add(
 id="2026-12-21-xen-orchestra-xoa-updater-rce-ldap-bypass-cve-2026-91974-91976",
 category="vuln", severity="critical",
 severityLabel="NVD 12/21 08:16 KST·GitHub 전역 권고 09:30 KST · xoa-updater<0.53.0 /api/updater WebSocket 무인증 → root 코드 실행 CVE-2026-91974(CVSS 3.1 9.8·4.0 9.3) · xo-server-auth-ldap<0.10.14 null 비밀번호로 LDAP 인증 우회 CVE-2026-91976(CVSS 4.0 9.2·3.1 8.1) · XenStore SSH 비밀번호 평문 CVE-2026-91975(8.8) · 수정 XOA 6.11.0·xoa-updater 0.53.0 + xo-server-auth-ldap 0.10.14 별도 적용 · 실제 악용·KEV 확인 안 됨",
 pocStatus="none",
 pocLabel="NVD 2026-12-20 23:16 UTC(12/21 08:16 KST) · GitHub 전역 권고 2026-12-21 00:30 UTC(09:30 KST) · Vates VSA-2026-071(11/30)·GHSA 3건(11/30~12/1), CVE 레코드 12/19 · 실제 악용·KEV 등재 확인 없음",
 title="[NVD·GHSA] Xen Orchestra 어플라이언스 무인증 RCE(CVE-2026-91974, 9.8)·LDAP 인증 우회(CVE-2026-91976, CVSS4 9.2)",
 summary=(
  "가상화 관리 플랫폼 **Xen Orchestra(XO/XOA)** 취약점 3건(CVE-2026-91974·91975·91976)이 12월 21일 08:16(한국시간) NVD에 등재되고 09:30 GitHub 전역 권고에 올랐다. Vates가 11월 30일~12월 1일 공개한 권고로 수정 버전은 이미 나와 있다.\n\n"
  "**① CVE-2026-91974 (CVSS 3.1 9.8 / 4.0 9.3, Critical) — 무인증 root 코드 실행** — xoa-updater 0.53.0 미만의 업데이트 서비스가 **/api/updater WebSocket 엔드포인트 인증을 하지 않는다**. xo-server의 `setUpProxies()`가 세션 확인 없이 WebSocket 업그레이드를 넘기기 때문이다. 공격자가 `update()`를 호출해 자신이 운영하는 URL의 악성 npm 패키지와 그 패키지의 SHA-1 해시를 함께 제공하면, 업데이터가 이를 검증 없이 `npm i -g --unsafe-perm`으로 전역 설치해 **root 권한으로 코드를 실행**한다(CWE-306, VSA-2026-071).\n\n"
  "**② CVE-2026-91976 (CVSS 4.0 9.2 Critical / 3.1 8.1 High) — LDAP 인증 우회** — xo-server-auth-ldap 0.10.14 미만에서 `session.signIn`에 **비밀번호 null**을 넘기면 빈 문자열 검사를 건너뛰어 LDAP **무인증 simple bind**(RFC 4513)로 이어진다. 디렉터리가 무인증 바인드를 허용하면(AD는 `DenyUnauthenticatedBind`를 켜지 않는 한 기본 허용, OpenLDAP은 `bind_anon_dn`) 로그인 이름만 알고도 **관리자 권한을 포함한 임의 LDAP 사용자로 로그인**할 수 있다(CWE-287).\n\n"
  "**③ CVE-2026-91975 (CVSS 3.1 8.8 / 4.0 8.7, High) — XOA SSH 비밀번호 평문 노출** — xoa-updater 0.53.0 미만이 XOA SSH 비밀번호를 XenStore `vm-data/system-account-xoa-password`에 평문으로 두고, 웹 인터페이스·`xo.getAllObjects`·`xenstored-access.log`에서 보인다. 낮은 권한 사용자가 SSH로 어플라이언스를 장악할 수 있어 **업그레이드 후 SSH 비밀번호 교체**가 필요하다.\n\n"
  "**대응** — XOA 6.11.0(또는 6.10.2) 이상에서 xoa-updater **0.53.0**이 적용된다(91974·91975 해결). **91976은 별도 패키지**라 xo-server-auth-ldap을 **0.10.14 이상**으로 올려야 하며, XOA만 올리면 LDAP 우회는 남는다. 같은 배치에서 ZeroClaw(CVE-2026-91977, 6.5)와 FreeRDP(CVE-2026-91978, 5.9)도 공개됐다. 실제 악용·KEV 등재는 확인되지 않았다."),
 pocDetail=(
  "확인된 것: NVD 등재 시각(12/20 23:16 UTC / 12/21 08:16 KST)과 CVSS·설명·참조 — CVE-2026-91974 xoa-updater <0.53.0 /api/updater WebSocket 무인증 → 악성 npm 패키지 root 설치(CVSS 3.1 9.8, 4.0 9.3, CWE-306, GHSA-49m6-wr7w-2vch, VSA-2026-071, 수정 XOA 6.11.0·6.10.2·xoa-updater 0.53.0), CVE-2026-91976 xo-server-auth-ldap <0.10.14 null 비밀번호 → LDAP 무인증 simple bind로 관리자 로그인(CVSS 4.0 9.2 Critical, 3.1 8.1 High, CWE-287, GHSA-639q-f4mp-w69f, 수정 0.10.14), CVE-2026-91975 XenStore SSH 비밀번호 평문(CVSS 3.1 8.8, 4.0 8.7, CWE-532, GHSA-2rm4-7pjj-q4gq, 수정 0.53.0·XOA 6.10.0). GitHub 전역 권고 12/21 00:30 UTC(09:30 KST).\n"
  "확인되지 않은 것: 실제 악용 사례, CISA KEV 등재 여부, 국내 XOA 사용 기관·노출 대수."),
 action=(
  "① Xen Orchestra Appliance를 XOA 6.11.0 이상(xoa-updater 0.53.0)으로 올리고, xo-server-auth-ldap을 별도로 0.10.14 이상으로 올린다. "
  "② 업그레이드 후 XOA SSH 비밀번호를 교체하고 `xenstored-access.log` 접근 권한을 점검한다. "
  "③ Active Directory는 `DenyUnauthenticatedBind`를 켜고, OpenLDAP은 `olcAllows`의 `bind_anon_dn`을 제거한다. "
  "④ XOA 관리 콘솔(/api/updater 포함)을 인터넷에 노출하지 말고, 업데이터·인증 관련 비정상 연결·신규 관리자 계정·패키지 설치 흔적을 점검한다."),
 links=[
  {"label":"NVD — CVE-2026-91974 (Xen Orchestra xoa-updater 무인증 RCE, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-91974"},
  {"label":"NVD — CVE-2026-91976 (xo-server-auth-ldap LDAP 인증 우회, CVSS 4.0 9.2)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-91976"},
  {"label":"Vates — VSA-2026-071 Unauthenticated Updater Package Installation as Root","url":"https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-071/"},
  {"label":"GitHub Advisory — GHSA-49m6-wr7w-2vch (xoa-updater 무인증 RCE)","url":"https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-49m6-wr7w-2vch"},
  {"label":"GitHub Advisory — GHSA-639q-f4mp-w69f (LDAP 인증 우회)","url":"https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-639q-f4mp-w69f"},
 ],
)

# 10 KISA ONLYOFFICE Workspace 12.9.0
add(
 id="2026-12-21-kisa-onlyoffice-workspace-12-9-0-update-advisory",
 category="vuln", severity="critical",
 severityLabel="KISA 보호나라 보안공지 12/21 게시(#2700) · ONLYOFFICE Workspace 1.0~12.9.0 미만 → 12.9.0 이상 · CVE-2026-142118(9.8, 공용 기본 키로 인증 토큰 위조→관리자 장악)·CVE-2026-142119(9.8, Mono ViewState 무인증 RCE·CISA KEV 12/15 등재·기한 12/18 경과·악용 확인)·CVE-2026-142121(8.8, Docker sudo→root) · 공개 관리자 세션 위조 도구 유포 보도",
 pocStatus="exploited",
 pocLabel="KISA 보호나라 보안공지 2026-12-21(nttId 73339) 확인 · NVD CVSS 3.1 9.8/9.8/8.8 · CVE-2026-142119 CISA KEV 12/15 등재(due 12/18, BOD 26-04 포렌식 트리아지 의무) · GitHub 공개 관리자 세션 위조 도구(12.8.0 Docker 대상) 보도 · KISA·제조사 IoC 미공개",
 title="[KISA] ONLYOFFICE Workspace 12.9.0 업데이트 권고…CVE-2026-142119(KEV·악용 확인)·142118 모두 9.8",
 summary=(
  "KISA 보호나라가 **12월 21일** 보안공지(#2700)로 **Ascensio System ONLYOFFICE Workspace**의 보안 업데이트를 권고했다. 영향 버전은 **1.0 이상 12.9.0 미만**, 해결 버전은 **12.9.0 이상**이다.\n\n"
  "**취약점 3건** — ① **CVE-2026-142118 (CVSS 3.1 9.8, CWE-321)** 공용 기본 키로 인증 토큰을 서명 → 무인증 원격 공격자가 토큰을 위조해 Workspace 포털 **관리자 권한** 획득. ② **CVE-2026-142119 (CVSS 3.1 9.8, CWE-345·CWE-502)** Mono(Linux)에서 실행되는 인증 페이지의 ViewState 무결성 미검증 → 무인증 원격 코드 실행(서비스 계정 권한). **CISA KEV에 12월 15일 등재(조치 기한 12월 18일, 포렌식 트리아지 의무)**돼 실제 악용이 확인됐다. ③ **CVE-2026-142121 (CVSS 3.1 8.8)** Docker 배포에서 onlyoffice 계정이 비밀번호 없는 sudo로 서비스 관리 명령을 실행할 수 있어 root 권한 상승.\n\n"
  "**참고** — ONLYOFFICE는 11월 18일 배포한 12.9.0에서 수정했고(설치별 비밀키·Mono ViewState MAC 검증), 보안업체 Tuskira는 공식 12.8.0 Docker 이미지에서 관리자 세션을 위조하는 공개 도구가 GitHub에 있다고 전했다. KISA 공지에는 별도 완화책·IoC가 없다. 12월 16~17일 대시보드에 수록된 KEV 항목의 KISA 정식 권고로, 아직 12.9.0으로 올리지 않은 자체 설치 포털은 즉시 업데이트와 침해 흔적 점검이 필요하다."),
 pocDetail=(
  "확인된 것: KISA 보호나라 보안공지 12/21(#2700, nttId 73339) — ONLYOFFICE Workspace 1.0 이상 12.9.0 미만 영향, 12.9.0 이상 해결, CVE-2026-142118(Use of Hard-coded Cryptographic Key), CVE-2026-142119(Insufficient Verification of Data Authenticity), CVE-2026-142121(Execution with Unnecessary Privileges), 참조 onlyoffice.com/blog/2026/11/onlyoffice-workspace-12-9·NVD 3건. NVD: 142118 9.8(AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H, 12/7 등재), 142119 9.8(12/7 등재, Mono ViewState RCE, CISA KEV 12/15 등재·기한 12/18·악용 확인), 142121 8.8(Docker sudo root 상승). 공개 관리자 세션 위조 도구 보도(Tuskira).\n"
  "확인되지 않은 것: 국내 피해 기관·침해 규모, KISA·제조사 IoC, 실제 악용의 국내 발생 여부, CVE-2026-142118의 악용 여부(KEV 미등재)."),
 action=(
  "① ONLYOFFICE Workspace(구 Community Server) 자체 설치·Docker 운영자는 12.9.0 이상으로 즉시 업그레이드한다(업데이트 후 전 사용자 재로그인 필요). "
  "② 12.9.0 미만인데 패치가 어렵다면 포털 로그인 페이지를 인터넷·신뢰망 밖으로 차단하고, 관리자 계정·인증 토큰·세션과 `monoserve`·ViewState 관련 비정상 요청, 신규 관리자 계정, 웹쉘을 점검한다. "
  "③ 침해가 의심되면 서비스 계정 권한과 저장 자격증명, 연결된 파일 저장소를 함께 교체·조사한다."),
 links=[
  {"label":"KISA 보호나라 — Ascensio System 제품 보안 업데이트 권고(2026-12-21)","url":"https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=73339"},
  {"label":"CISA KEV — Known Exploited Vulnerabilities Catalog(CVE-2026-142119 등재)","url":"https://www.cisa.gov/known-exploited-vulnerabilities-catalog"},
  {"label":"NVD — CVE-2026-142119 (ONLYOFFICE Workspace ViewState RCE, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-142119"},
  {"label":"NVD — CVE-2026-142118 (ONLYOFFICE Workspace 인증 토큰 위조, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-142118"},
  {"label":"ONLYOFFICE — Workspace 12.9 릴리스 노트","url":"https://www.onlyoffice.com/blog/2026/11/onlyoffice-workspace-12-9"},
 ],
)

# 11 KISA Obsoft 랜섬웨어 분석 보고서
add(
 id="2026-12-21-kisa-obsoft-ransomware-analysis-report",
 category="incident", severity="low",
 severityLabel="KISA·KrCERT 12/21 TLP:CLEAR 분석 보고서 게시(#1566) · 실행 과정·암호 기능·대응 방안·IoC 수록 · 2026년 11월 관찰된 신종 이중 갈취 랜섬웨어, 국내 의료·기업 표적 주장(공격자 주장 미검증) · .obsoft 확장자·READ_ME.txt·Telegram @obsoft2048 · 보고서 본문 PDF 미수집",
 pocStatus="na",
 pocLabel="KISA KrCERT 2026-12-21 보고서(#1566, TLP:CLEAR, 첨부 'Obsoft Ransomware_상세 분석 보고서.pdf') 게시 확인 · 첨부 PDF는 이번 조회에서 내려받지 못해 목차(I. 개요, II. 랜섬웨어 분석, III. 대응 방안, IV. IoC)만 확인 · 세부 TTP는 공개 추적 자료 기준",
 title="[KISA] 'Obsoft' 랜섬웨어 분석 보고서 공개…국내 의료·기업 겨냥 신종 이중 갈취 그룹",
 summary=(
  "KISA 보호나라·KrCERT/CC가 **12월 21일** **'Obsoft 랜섬웨어 분석 보고서'(#1566, TLP:CLEAR)**를 공개했다. 보고서는 ① 개요 ② 랜섬웨어 분석(실행 과정·암호 기능 상세 분석·실행 결과) ③ 대응 방안 ④ 침해 지표(IoC)로 구성돼 있다(첨부 `Obsoft Ransomware_상세 분석 보고서.pdf`).\n\n"
  "**공개 추적 정보** — Obsoft는 2026년 11월 처음 관찰된 **이중 갈취** 랜섬웨어 그룹으로 파일에 **`.obsoft`** 확장자를 붙이고 **`READ_ME.txt`** 협박문을 남긴다. 협박문은 Telegram **@obsoft2048** 연락과 24시간 내 연락(48시간 후 데이터 공개)을 요구하며 의료·환자 정보를 언급한다. 유출 사이트 집계에서는 8~13건의 피해 주장 가운데 **국내 의료·기업이 다수**를 차지했다(11월 12일 Orbitaley 보도: 첫 6건 중 5건이 국내 의료 관련 의심, 122.65TB 탈취 주장 — 모두 공격자 주장으로 미검증). 12월 10일 아랍에미리트(Emaar) 관련 게시를 마지막으로 최근 게시는 관찰되지 않는다.\n\n"
  "**대응** — KISA 보고서의 IoC를 SIEM·EDR에 반영해 `.obsoft` 확장자·`READ_ME.txt` 생성, 대용량 외부 전송, 볼륨 섀도 복사본 삭제 등을 탐지한다. 오프라인 백업·복원 테스트, VPN·원격접속·관리자 계정 다중 인증, 인터넷 노출 자산 패치, 의료·업무망 분리를 점검한다. 알려진 복호화 도구는 없다."),
 pocDetail=(
  "확인된 것: KISA KrCERT 보고서 상세(2026-12-21 게시, #1566, TLP:CLEAR, 첨부 'Obsoft Ransomware_상세 분석 보고서.pdf', 목차 I. 개요 / II. 랜섬웨어 분석(2.1 실행 과정, 2.2 암호기능 상세 분석, 2.3 실행 결과) / III. 대응 방안 / IV. 침해 지표(IoC)). 공개 추적: ransomware.live·RansomLook(2026-11-03 첫 관찰, 11건 게시, 국내 5곳 포함), Orbitaley(2026-11-12, 신종 그룹·국내 의료 5곳 의심 주장), pcrisk(2026-11-03, .obsoft 확장자·READ_ME.txt·Telegram @obsoft2048·이중 갈취).\n"
  "확인되지 않은 것: KISA 보고서 본문의 세부 암호 기법·IoC 값(PDF 내려받기 실패), 국내 실제 피해 기관·규모, 그룹 배후·초기 침투 경로."),
 action=(
  "① 보안 담당자는 KISA 보고서(#1566)의 IoC와 `.obsoft` 확장자·`READ_ME.txt` 생성·섀도 복사본 삭제 흔적을 탐지 규칙에 넣는다. "
  "② 의료·의료기기 연계 기관과 국내 기업은 오프라인 백업·복원 테스트, VPN·원격 접속·관리자 계정 MFA, 인터넷 노출 서버 패치, 대용량 아웃바운드 감시를 점검한다. "
  "③ 랜섬웨어 감염 시 암호화 파일을 임의로 수정하지 말고 격리 후 KISA(118)·경찰에 신고하며, 복호화 도구를 사칭한 2차 사기에 주의한다."),
 links=[
  {"label":"KISA KrCERT — Obsoft 랜섬웨어 분석 보고서(2026-12-21, TLP:CLEAR)","url":"https://www.krcert.or.kr/kr/bbs/view.do?bbsId=B0000127&menuNo=205021&nttId=73338"},
  {"label":"ransomware.live — Obsoft","url":"https://www.ransomware.live/group/OBSOFT"},
  {"label":"pcrisk — OBSOFT Ransomware(.obsoft, READ_ME.txt, @obsoft2048)","url":"https://www.pcrisk.com/removal-guides/36090-obsoft-ransomware"},
 ],
)

# 12 Gitea 28.5.0 CVE-2026-72504 / 78035
add(
 id="2026-12-21-gitea-28-5-0-security-fixes-cve-2026-72504-78035",
 category="vuln", severity="high",
 severityLabel="NVD 12/21 07:44·07:51 KST 등재(유지관리자 CVSS 3.1 7.5) · Gitea 28.5.0(12/17) 보안 수정 22건 · CVE-2026-72504 push mirror LFS가 심볼릭 링크를 따라 pre-receive 훅 덮어쓰기→Gitea 사용자 권한 RCE · CVE-2026-78035 Terraform state 무인증 다운로드(공개 조직 기본) · 공개 악용 확인 안 됨",
 pocStatus="none",
 pocLabel="NVD 2026-12-20 22:44·22:51 UTC(12/21 07:44·07:51 KST) 등재(Deferred, NVD 점수 미기재) · Gitea 28.5.0 릴리스 노트(2026-12-17, 보안 수정 22건)·GHSA-8g5w-8wjf-8gmg·GHSA-3cvh-6hw9-9g7w · 유지관리자 CVSS 3.1 7.5(High) · 공개 익스플로잇·실제 악용 확인 안 됨 · EPSS 0.3%",
 title="[NVD] Gitea 28.5.0 보안 수정 22건…push mirror 훅 덮어쓰기 RCE(CVE-2026-72504)·Terraform state 무인증 조회(CVE-2026-78035)",
 summary=(
  "자체 호스팅 Git 서비스 **Gitea**가 12월 17일 배포한 **28.5.0**에 **보안 수정 22건**이 포함됐고, 이 가운데 **CVE-2026-72504·CVE-2026-78035**가 12월 21일 07시 44~51분(한국시간) NVD에 등재됐다. 유지관리자 평가는 둘 다 CVSS 3.1 **7.5**(High)다.\n\n"
  "**CVE-2026-72504 — push mirror LFS 경로 처리로 서버 명령 실행** — Gitea가 호스트 이름이 없는 `http:` 스킴 주소(예: `http:/path`)를 원격 URL로 허용했고, 미러 동기화의 LFS 단계가 이를 로컬 파일 시스템 경로로 취급했다. LFS 서버와 push mirror가 켜진 인스턴스에서 저장소 소유자가 자기 템플릿으로 저장소를 생성할 때 생기는 임시 체크아웃을 push mirror 대상으로 지정하면, LFS 쓰기가 템플릿 안의 심볼릭 링크를 따라가 **서버 측 `pre-receive` 훅을 덮어쓴다**. 다음 push에서 교체된 훅이 **Gitea 시스템 사용자 권한으로 실행**돼 서버 명령 실행으로 이어진다(타이밍 의존). 28.5.0에서 미러·마이그레이션 주소에 호스트 이름을 요구하도록 수정(#40812·#40935).\n\n"
  "**CVE-2026-78035 — Terraform state 무인증 조회** — Terraform state 레지스트리가 state 소유자의 가시성을 가진 누구에게나 읽기를 허용해, 새 조직의 기본값인 공개 사용자·조직의 **Terraform state(클라우드 액세스 키·DB 비밀번호 등 자격증명 포함)**를 **로그인 없이** 내려받을 수 있었다. 이번 수정으로 소유자에 대한 실제 패키지 접근 권한이 있어야 읽을 수 있다(#40810·#40926).\n\n"
  "**그 외** — 같은 릴리스에 호스트 없는 주소로 다른 사용자의 비공개 저장소를 마이그레이션으로 복사할 수 있던 **CVE-2026-21390**(Anthropic 신고), 차단 사용자 권한 회수 누락 **CVE-2026-154985** 등이 포함됐다. 공개 익스플로잇·실제 악용은 확인되지 않았다."),
 pocDetail=(
  "확인된 것: NVD 등재 시각(2026-12-20 22:44:22 UTC CVE-2026-72504 / 22:51:39 UTC CVE-2026-78035 = 12/21 07:44·07:51 KST), 영향 'Gitea < 28.5.0'(78035는 1.26.0 이상), CWE-22·CWE-436(72504), CWE-200·CWE-276(78035), 참조 Gitea 28.5.0 릴리스·PR #40812·#40935·#40810·#40926·GHSA-8g5w-8wjf-8gmg·GHSA-3cvh-6hw9-9g7w, 유지관리자 CVSS 3.1 7.5(72504 AV:N/AC:H/PR:L/UI:N/S:U/C:H/I:H/A:H, 78035 AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N), Gitea 28.5.0(2026-12-17) 보안 수정 22건.\n"
  "확인되지 않은 것: 공개 PoC·익스플로잇 코드, 실제 악용 사례, NVD 자체 CVSS 점수(Deferred), 국내 Gitea 노출 인스턴스."),
 action=(
  "① Gitea 자체 호스팅 운영자는 28.5.0 이상으로 즉시 업그레이드한다. "
  "② 업그레이드 전에는 push mirror·저장소 마이그레이션 권한을 신뢰하는 사용자로 제한하고, Terraform state 패키지가 공개 조직에 노출돼 있는지 확인해 노출된 state에 저장된 클라우드 키·DB 비밀번호를 교체한다. "
  "③ 서버 훅(`pre-receive` 등)·신규 관리자 계정·비정상 프로세스 실행 흔적을 점검한다."),
 links=[
  {"label":"Gitea Blog — Gitea 28.5.0 is released(2026-12-17)","url":"https://blog.gitea.com/release-of-28.5.0/"},
  {"label":"NVD — CVE-2026-72504 (Gitea push-mirror LFS hook overwrite, CVSS 7.5)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-72504"},
  {"label":"NVD — CVE-2026-78035 (Gitea Terraform state disclosure, CVSS 7.5)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-78035"},
  {"label":"GitHub — Gitea v28.5.0 릴리스","url":"https://github.com/go-gitea/gitea/releases/tag/v28.5.0"},
 ],
)

# 13 Eurostar
add(
 id="2026-12-21-eurostar-supplier-app-breach-passenger-data",
 category="global", severity="medium",
 severityLabel="Eurostar 12/20(현지) 발표 · 12/17 외부 공급업체 IT 앱에서 데이터 보안 사고 · 이름·이메일·전화·생년월일·탑승일·노선·예약번호·좌석번호·지원 요청 노출 가능 · 결제·여권·비밀번호 제외 · 피해 규모 비공개, 실제 예약정보 악용 표적 피싱 경고 · 로이터/CNA 12/21 04:40·ZDNet 09:05 KST",
 pocStatus="na",
 pocLabel="Eurostar 12/20 발표(로이터·CNA 12/21 04:40 SGT, Telegraph 12/20 19:46 GMT, Brussels Times·VRT, ZDNet 12/21 09:05 KST) · 사고 12/17 · 공급업체·앱 이름 미공개 · 피해 규모 미공개",
 title="유로스타 공급업체 앱 해킹…승객 이름·예약번호·좌석 등 정보 유출 가능성",
 summary=(
  "유럽 고속철도 운영사 **유로스타(Eurostar)**가 12월 20일(현지시간) **외부 공급업체가 제공한 IT 애플리케이션**에서 12월 17일 데이터 보안 사고가 발생했다고 밝혔다. 로이터(CNA, 12월 21일 04:40 SGT)·텔레그래프·브뤼셀타임스 등이 전했고 ZDNet 코리아가 21일 09:05(한국시간) 보도했다.\n\n"
  "**노출 가능 정보** — 승객 이름, 이메일 주소, 전화번호, 생년월일, 탑승일·노선 등 여행 정보, 예약 번호, 좌석 번호, 지원 요청 내역(구체적 건강정보는 없음). 유로스타는 **결제 정보·여권 정보·비밀번호는 유출되지 않았다**고 밝혔으며 영향을 받은 고객 전원에게 통지했다. 피해 승객 수와 공급업체·앱 이름은 공개하지 않았다.\n\n"
  "**주의** — 실제 예약 번호와 일정이 유출된 만큼 사기범이 유로스타를 사칭해 '취소·변경·환불'을 이유로 연결하거나 결제·비밀번호를 요구하는 표적 피싱이 우려된다. 유로스타는 여행을 언급하는 예상치 못한 이메일·문자·전화의 링크·첨부를 열지 말고 공식 웹사이트·앱에서 예약을 확인하라고 당부했다. 열차 운행 중단은 보고되지 않았다. 같은 기간 라이언에어·Jet2·위즈에어 등 유럽 항공사들도 연이어 고객 정보 침해를 공지했다."),
 pocDetail=(
  "확인된 것: Eurostar 12/20 성명 — 12/17 외부 공급업체 IT 앱에서 데이터 보안 사고, 즉시 격리·사이버보안팀 조사, 영향 고객 전원 통지, 결제·여권·비밀번호 미유출, 노출 가능 항목(성명·이메일·전화번호·생년월일·탑승일·노선·예약번호·좌석번호·지원 요청), 프랑스 FrenchBreaches·AFP·Le Parisien 보도, 운행 중단 없음.\n"
  "확인되지 않은 것: 피해 승객 수, 공급업체·애플리케이션 이름, 침해 경로, 공격자·유출 데이터의 실제 유통 여부."),
 action=(
  "① 유로스타 예약자(특히 12월 탑승 예정자)는 '예약 취소·변경·환불' 또는 결제·비밀번호 확인을 요구하는 문자·메일·전화에 속지 말고 유로스타 공식 앱·웹사이트에서 직접 예약을 확인한다. "
  "② 유로스타를 사칭한 피싱 링크·첨부를 누르지 말고, 이미 응답했거나 송금했다면 은행과 유로스타에 즉시 알린다. "
  "③ 예약 번호·생년월일을 추가 인증으로 요구하는 다른 사이트(여행사·숙소 등)의 계정 비밀번호와 MFA를 점검한다."),
 links=[
  {"label":"CNA(로이터) — Eurostar reports data security incident involving supplier app(2026-12-21 04:40 SGT)","url":"https://www.channelnewsasia.com/business/eurostar-reports-data-security-incident-involving-supplier-app-6728351"},
  {"label":"ZDNet 코리아 — 공급업체 앱 뚫린 유로스타…피싱 가능성 '빨간불'(2026-12-21 09:05 KST)","url":"https://zdnet.co.kr/view/?no=20261221090401"},
  {"label":"The Brussels Times — Eurostar also falls victim of cyberattacks","url":"https://www.brusselstimes.com/world/2458965/eurostar-also-falls-victim-of-cyberattacks"},
 ],
)

# 14 뉴질랜드 교육부 ESL 중단
add(
 id="2026-12-21-new-zealand-education-logon-outage-cyber-security-risk",
 category="global", severity="low",
 severityLabel="뉴질랜드 교육부, 12/18 밤 '식별된 보안 위험' 예방 조치로 Education Sector Logon·교육망 임시 중단 · 정부 '사이버 공격 대응 아님, 정보 유출 없음' · NCEA 채점 교사 약 2,000명 등 영향, 사흘째 중단 · Newsroom 12/21 보도 · 이달 공공기관 침해 잇따라",
 pocStatus="na",
 pocLabel="Newsroom 2026-12-21 보도(교육부 서한·교육부 대변인 Rich Adams·NZQA 부총재 Prashant Bakshi 입장) · NZQA는 세부 질의 미응답 · 취약점·침해 주체 미공개",
 title="뉴질랜드 교육부, '보안 위험' 대비 Education Sector Logon·교육망 사흘째 중단…NCEA 채점 차질",
 summary=(
  "뉴질랜드 **교육부(Ministry of Education)**가 12월 18일(금) 밤 **'식별된 보안 위험(an identified security risk)'**에 대비해 **Education Sector Logon(ESL)**과 교육 관련 시스템을 임시 중단했고, 12월 21일 현재 사흘째 이어지고 있다고 Newsroom이 보도했다.\n\n"
  "**범위·영향** — 교육부 시스템뿐 아니라 ESL을 쓰는 모든 기관(교육자격청 NZQA 네트워크 포함)이 영향을 받아, **NCEA 시험 채점 교사 약 2,000명** 가운데 일부가 주말 내내 채점을 못 해 마감·성적 발표 지연과 내년 1월 급여 지급을 우려했다. NZQA 부총재는 21일 오후 성명에서 NCEA 결과 일정 유지를 위해 진행 상황을 모니터링 중이라고만 밝혔다.\n\n"
  "**정부 입장** — 교육부 대변인(Rich Adams)은 \"사이버 공격 대응이 아니라 교사·학생 정보를 보호하기 위한 **예방 조치**이며 정보 유출은 없었다\"고 설명했다. 다만 시스템 중단의 구체적 원인이 된 취약점이나 위협 내용은 공개하지 않았다.\n\n"
  "**맥락** — Newsroom은 이달 뉴질랜드에서 중앙은행(웹사이트 임시 폐쇄), 옴부즈만 학습 플랫폼(832명 정보 접근), Crown Law 시스템 침해, Earth Sciences NZ의 랜섬웨어 유출 사이트 게재 등 공공·민간 침해가 잇따랐다고 전했다."),
 pocDetail=(
  "확인된 것: Newsroom 2026-12-21 보도(현지 21일 낮 갱신) — 교육부 12/18 금요일 밤 ESL 임시 중단, 교육부 서한(PPTA)·대변인 Rich Adams '식별된 보안 위험에 대한 예방 조치, 사이버 공격 대응 아님, 정보 유출 없음', NZQA 네트워크·약 2,000명 NCEA 채점자 영향, NZQA 부총재 Prashant Bakshi 21일 13:25 성명, PPTA 회장 Chris Abercrombie 발언.\n"
  "확인되지 않은 것: 구체적 취약점·위협 내용, 침해 시도 주체, 시스템 복구 시점, 뉴질랜드 중앙은행·옴부즈만·Crown Law 사건과의 연관성."),
 action=(
  "① 뉴질랜드 교육·시험 기관과 연계된 시스템을 쓰는 곳은 '예방 중단'이라도 관련 계정·인증 경로의 비밀번호와 세션을 교체하고, 외부에서 오는 'ESL·NCEA 성적' 관련 피싱에 주의한다. "
  "② 공공기관은 시스템 임시 중단 시 대체 업무 절차와 사용자 소통을 미리 마련해 둔다. "
  "③ 예방적 중단을 했다면 중단 사유가 된 취약점을 패치하고 재발 방지 내용을 기록한다."),
 links=[
  {"label":"Newsroom — School exams and education networks taken down to combat cyber security risk(2026-12-21)","url":"https://newsroom.co.nz/2026/12/21/school-exams-and-education-networks-taken-down-to-combat-cyber-security-risk/"},
 ],
)

# 15 싱가포르 Aspial Lifestyle
add(
 id="2026-12-21-singapore-aspial-lifestyle-app-user-data-extracted",
 category="global", severity="low",
 severityLabel="싱가포르 Aspial Lifestyle 12/21 공시 · 12/12 무렵 IT 시스템 무단 접근 의심 · 앱 관련·앱 이용자 정보 추출 확인 · 고객 개인정보 포함 여부 조사 중 · 외부 보안업체 투입, 피해 규모·공격자 미공개 · Straits Times 12/21 08:20",
 pocStatus="na",
 pocLabel="Aspial Lifestyle 2026-12-21 발표(Straits Times 12/21 08:20 SGT 보도) · 사고 시점 12/12 무렵 · 피해 규모·유출 항목 미공개",
 title="싱가포르 아스피알 라이프스타일, 사이버 침해…앱 이용자 정보 추출 확인",
 summary=(
  "싱가포르 소비·라이프스타일 기업 **아스피알 라이프스타일(Aspial Lifestyle)**이 12월 21일 일부 IT 시스템에 **무단 접근 징후**가 탐지돼 **앱 관련 정보와 앱 이용자 정보를 포함한 일부 데이터가 추출된 것으로 확인**됐다고 밝혔다. 사고는 **12월 12일 무렵** 발생한 것으로 추정된다.\n\n"
  "**현황** — 회사는 외부 사이버보안 전문업체를 투입해 격리·조사·복구를 진행 중이며, 유출 데이터의 성격과 범위, **고객 개인정보 포함 여부**를 확인하고 있다고 했다. 피해 규모와 공격자, 유출 경로는 공개되지 않았다(Straits Times, 12월 21일 08:20 SGT 보도).\n\n"
  "**참고** — 최근 아시아·태평양 지역에서 기업과 정부 웹사이트를 겨냥한 사이버 공격이 이어지고 있다."),
 pocDetail=(
  "확인된 것: Aspial Lifestyle 12/21 발표(Straits Times 보도) — IT 시스템 무단 접근 의심 정황 탐지, 12/12 무렵 사고 추정, 외부 보안업체 투입, 앱 관련·앱 이용자 정보 포함 일부 데이터 추출 확인, 고객 개인정보 포함 여부 조사 중, 개인정보 영향 범위·규모 미공개.\n"
  "확인되지 않은 것: 피해자 수, 유출 항목, 공격자·수법, 국내 영향 여부."),
 action=(
  "① Aspial 관련 앱·서비스를 이용한 적이 있으면 비밀번호를 바꾸고 2단계 인증을 켜며, 회사를 사칭한 '계정 확인·보상' 문자·메일을 경계한다. "
  "② 아스피알의 추가 공지를 확인하고, 같은 비밀번호를 쓰는 다른 계정도 함께 교체한다."),
 links=[
  {"label":"The Straits Times — Singapore's Aspial Lifestyle says app user data exposed in cyber incident(2026-12-21 08:20 SGT)","url":"https://www.straitstimes.com/singapore/singapores-aspial-lifestyle-says-app-user-data-exposed-in-cyber-incident"},
 ],
)

items.extend(new)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=1)
    f.write("\n")

idx_path = os.path.join(DATA, "index.json")
with open(idx_path, encoding="utf-8") as f:
    idx = json.load(f)
if D not in idx:
    idx.insert(0, D)
with open(idx_path, "w", encoding="utf-8") as f:
    json.dump(idx, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("appended", len(new), "items; total", len(items), "; index head:", idx[:3])
