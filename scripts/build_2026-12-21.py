# -*- coding: utf-8 -*-
import json, os

D = "2026-12-21"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
items = []

def add(**kw):
    kw.setdefault("date", D)
    items.append(kw)

# 1 FreshBooks 후속
add(
 id="2026-12-21-freshbooks-login-restored-monitoring-followup",
 category="global", severity="medium",
 severityLabel="FreshBooks 상태페이지 12/20 09:32 EST(12/20 23:32 KST) 업데이트 · '계정 로그인 가능', 모니터링 전환 · 9개 구성요소 성능 저하, FreshBooks MCP만 Major Outage · 미제공 기능: MCP 연결(ChatGPT·Claude)·AI Invoice builder·자동 지출 분류 · 계정 정보 영향 징후 없음, 외부 보안업체 조사 중",
 pocStatus="na",
 pocLabel="FreshBooks 상태페이지·상태 API 2026-12-20 09:32 EST(12/20 23:32 KST) 확인(12/21 06:50 KST 조회) · 12/17 보안 위협 탐지 후 시스템 격리 · incident 상태 Monitoring, 전체 'Partial System Outage' · 결제·지급은 결제 파트너가 정상 처리, 중단 기간 연체료 미부과 · FAQ 공개",
 title="[후속] FreshBooks 로그인 재개·모니터링 전환…MCP 연결 등 일부 기능은 미복구",
 summary=(
  "**FreshBooks**가 12월 20일 오전 9시 32분(미 동부시간, 한국시간 **23:32**) 상태 페이지에서 \"이제 계정에 로그인할 수 있다\"며 사고 상태를 **모니터링(Monitoring)**으로 전환했다. 12월 17일 보안 위협을 탐지해 시스템을 격리한 뒤 사흘여 만이다.\n\n"
  "**현재 상태** — 상태 페이지 기준 전체 지표는 '부분 시스템 장애(Partial System Outage)'다. 10개 구성요소 가운데 9개(FreshBooks 본체, 자동 지출 가져오기, FreshBooks Payments, Android·iOS 앱, 무료 인보이스 생성기, 웹사이트, Payroll, Billing and Upgrade)가 **성능 저하(Degraded Performance)**로 돌아왔고, 지원(Support)은 정상 운영이며 **FreshBooks MCP만 Major Outage**로 남아 있다. 회사는 \"주말 동안 각 단계가 안전한지 테스트·확인하며 단계적으로 복구했다\"고 밝혔다.\n\n"
  "**아직 안 되는 것** — FAQ 기준 현재 사용할 수 없는 기능은 ① ChatGPT·Claude용 **MCP 연결**, ② **AI Invoice builder**, ③ 가져온 은행 거래의 **자동 지출 분류** 세 가지다(외신 ForeThreat는 데이터 내보내기 포함 4개로 전함).\n\n"
  "**데이터·보안** — 회사는 \"지금까지 확인된 바로는 **계정 정보가 영향을 받았다는 징후가 없다**\"고 거듭 밝히며 외부 사이버보안 전문가를 투입해 조사 중이라고 했다. 중단 기간 결제·지급은 결제 파트너가 정상 처리했고 미납 연체료는 부과하지 않는다. 중단 중 구독 결제는 청구되지 않았고, 일부 은행 연결은 재연결이 필요할 수 있다. 다음 업데이트 시각은 따로 공지되지 않았다(모니터링 단계)."),
 pocDetail=(
  "확인된 것: FreshBooks 상태페이지·상태 API(2026-12-20 09:32 EST/23:32 KST 업데이트, incident 'monitoring', indicator 'major'/Partial System Outage, 9개 구성요소 degraded_performance·FreshBooks Support operational·FreshBooks MCP major_outage), FreshBooks FAQ(12/17 보안 위협 탐지 후 격리, 계정 정보 영향 징후 없음, 외부 보안업체 조사, MCP 연결·AI Invoice builder·자동 지출 분류 미제공, 결제·지급 정상 처리·연체료 미부과), ForeThreat 12/20 갱신(데이터 내보내기 포함 4개 기능 중단).\n"
  "확인되지 않은 것: 12월 17일 '보안 위협'의 구체적 성격(침해·랜섬웨어 여부), 공격자·경로, 데이터 접근 여부에 대한 최종 조사 결과, 완전 정상화 시점."),
 action=(
  "① FreshBooks를 쓰는 재무·청구 담당자는 복구 후 청구서·결제·급여 활동 내역을 상태 페이지와 함께 확인하고, 미결제로 보이는 건은 중복 결제 전에 먼저 확인한다. "
  "② 12월 17일 이전 발급한 인보이스·결제 링크는 정상 작동하나, '계정 확인·복구'를 요구하는 사칭 메일·문자 링크는 공식 상태 페이지에서 직접 확인한다. "
  "③ 로그인 후 비밀번호를 바꾸고 2단계 인증을 켜며, 재사용 비밀번호를 쓰던 다른 계정도 함께 교체한다."),
 links=[
  {"label":"FreshBooks Status — Incident(2026-12-20 09:32 EST 모니터링 업데이트)","url":"https://status.freshbooks.com/"},
  {"label":"FreshBooks Status — Incident 상세","url":"https://status.freshbooks.com/incidents/dt5v35rvyq3f"},
  {"label":"FreshBooks — December 2026 Incident FAQ","url":"https://support.freshbooks.com/hc/en-us/articles/51288418846861-December-2026-Incident-Frequently-Asked-Questions-FAQ"},
 ],
)

# 2 Artex
add(
 id="2026-12-21-wsj-artex-ai-hacking-tool-global-weapon-korean-banks-68000",
 category="global", severity="high",
 severityLabel="WSJ 12/20(현지)·연합뉴스 12/21 01:43·뉴시스 05:12 · AI 모의해킹 도구 '아르텍스' 전 세계 공격 무기 · 크라우드스트라이크 AI 지원 공격 대응 7월 5건→11월 457건(전체의 절반 가까이) · 중국 기반 조직 60개국 290여 기관 공격 · 바이두 대회 우승 한 달 안에 국내 금융기관 6만8,000명 유출에 악용 · FBI 경보, 모방 도구까지",
 pocStatus="exploited",
 pocLabel="WSJ 2026-12-20(현지) 보도(연합뉴스 2026-12-21 01:43, 뉴시스 05:12 KST) · 개발자 리푸화(중국 ThreatBook·Autumn-27) 7월 GitHub 공개, 9/3 바이두 주최 해킹대회 우승 후 확산, 10월 초 삭제했으나 복제본 유포 · FBI 경보 발령 · 실제 악용 사례 다수(국내 금융기관 6만8,000명, JP모건·BoA·씨티·비자·마스터카드 협력업체 의심, 레일웨이·체이널리시스 등)",
 title="WSJ \"AI 해킹 도구 '아르텍스', 전 세계 공격 무기로\"…국내 금융기관 6만8,000명 유출에도 악용",
 summary=(
  "기업 네트워크 취약점 점검용으로 개발된 **AI 해킹 도구 '아르텍스(Artex)'**가 오픈소스로 퍼지며 전 세계 사이버 공격의 주력 무기가 됐다고 월스트리트저널(WSJ)이 12월 20일(현지시간) 보도했다. 연합뉴스가 **12월 21일 01:43**, 뉴시스가 **05:12**(한국시간) 전했다.\n\n"
  "**무엇인가** — 중국 사이버보안업체 스렛북(ThreatBook) 소속 연구원 리푸화(온라인 닉네임 'Autumn-27')가 지난 7월 코드 공유 플랫폼 깃허브에 공개한 도구다. 거대언어모델(LLM)로 AI 에이전트 팀을 꾸려 정찰, 취약점 탐색, 시스템 침투를 자동화한다. 보안 지식이 적은 사용자도 몇 시간 만에 숙련된 해커팀이 며칠 걸려야 할 공격을 수행할 수 있다.\n\n"
  "**확산과 피해** — 9월 3일 중국 바이두가 주최한 해킹대회에서 리 연구원 팀이 우승하며 다운로드가 급증했다. **대회 우승 한 달도 안 돼 한국 금융기관에서 6만 8,000명의 개인정보를 탈취하는 데 악용**됐고, 클라우드 업체 레일웨이와 블록체인 분석업체 체이널리시스 등 수백 개 기업을 겨냥한 공격에도 쓰였다. JP모건체이스·뱅크오브아메리카·씨티·비자·마스터카드 등 미국 주요 금융사와 연계된 협력업체 공격 배후로도 의심받는다. 11월에는 보험사 올스테이트가 AI 사이버 공격 정황 속에 고객 서비스와 일부 영업 시스템을 오프라인으로 전환했다. 일부 공격은 미국 금융시스템 정보를 수집하거나 유사시 교란하려 했을 가능성도 제기된다.\n\n"
  "**규모** — 사이버보안업체 크라우드스트라이크가 대응한 AI 기반 사이버 공격은 7월 5건에서 11월 **457건**으로 늘어 전체 침입 대응 건수의 절반에 가까웠다. 크라우드스트라이크는 \"중국 기반 해킹조직 한 곳이 아르텍스를 이용해 **60개국 290여 개 기관**을 공격했다\"고 밝혔다.\n\n"
  "**대응** — 개발자와 스렛북은 10월 초 깃허브에서 프로그램을 삭제했지만 이미 복제본이 퍼진 뒤였다. 미 연방수사국(FBI)은 아르텍스 관련 경보를 발령했고, 마이크로소프트 최고보안책임자(이고르 치간스키)는 이런 도구가 \"인터넷을 타고 불길처럼 번지고 있다\"고 평가했다. 제이미 다이먼 JP모건 CEO는 임직원에게 비필수 출장 자제를 주문했다. 아르텍스를 본뜬 '누마 펜테스트', '케언' 등 모방 도구도 늘고 있다. 체이널리시스 최고정보보호책임자(오메시 아감)는 \"방어는 모든 시도를 막아야 하지만 공격자는 한 번만 운이 좋으면 된다\"고 지적했다."),
 pocDetail=(
  "확인된 것: WSJ 2026-12-20(현지) 보도 및 연합뉴스 01:43·뉴시스 05:12 KST 전재 — 개발자 리푸화(ThreatBook·Autumn-27), 7월 GitHub 공개, 9/3 바이두 해킹대회 우승 후 확산, 10월 초 삭제했으나 복제본 유포, 국내 금융기관 6만8,000명 정보 탈취에 악용, 레일웨이·체이널리시스 등 수백 개 기업 표적, JP모건·BoA·씨티·비자·마스터카드 협력업체 공격 의심, 올스테이트 11월 일부 시스템 오프라인, 크라우드스트라이크 AI 지원 공격 대응 7월 5건→11월 457건, 중국 기반 조직 1곳이 60개국 290여 기관 공격, FBI 경보, 모방 도구(누마 펜테스트·케언) 등장.\n"
  "확인되지 않은 것: 국내 6만8,000명 유출 사건의 피해 기관명과 공식 조사 결과, 아르텍스와 해당 사건의 직접 인과에 대한 공식 확인, 미국 금융사 협력업체 침해의 확정 여부, 아르텍스 복제본 유통 규모."),
 action=(
  "① 외부에 열린 웹·VPN·원격접속 자산은 AI 에이전트가 정찰·자동화 공격으로 상시 탐색한다고 보고, KEV 등재 취약점(NemesIIS·Mitel MiCollab·Barracuda ESG 등)과 기본 자격증명·미사용 계정을 먼저 닫는다. "
  "② 다중 인증 없는 관리자 콘솔·API는 인터넷 노출을 차단하고, 짧은 시간에 여러 경로를 훑는 스캐닝·로그인 시도를 탐지 규칙으로 감시한다. "
  "③ AI 코딩·보안 도구는 출처가 확인된 공식 배포본만 사용하고, 조직 내 비정상 자동화 트래픽을 사고 대응 절차에 넣는다."),
 links=[
  {"label":"연합뉴스 — 보안 점검용이었는데…AI도구 '아르텍스', 전세계 해킹 주무기로(2026-12-21 01:43)","url":"https://www.yna.co.kr/view/AKR20261221001000072"},
  {"label":"뉴시스 — 보안용 AI가 해킹 무기로…\"아텍스, 60개국 290여 기관 해킹\"(2026-12-21 05:12)","url":"https://www.newsis.com/view/NISX20261221_0003916653"},
 ],
)

# 3 IBM TRIRIGA
add(
 id="2026-12-21-ibm-tririga-cve-2026-108370-unauth-rce-9-8",
 category="vuln", severity="critical",
 severityLabel="NVD 12/21 05:14 KST 등재 · IBM TRIRIGA Application Platform 5.0.0~5.0.10 신뢰되지 않은 데이터 역직렬화 → 무인증 원격 코드 실행(CVSS 3.1 9.8) · 공격 벡터 AV:N/AC:L/PR:N/UI:N · 공개 PoC·실제 악용·KEV 등재 확인 없음 · 해결 버전 NVD 미기재(IBM 권고 node/7301287 확인 필요)",
 pocStatus="none",
 pocLabel="NVD 2026-12-20 20:14 UTC(12/21 05:14 KST) 등재 · IBM 보안권고 node/7301287 · CVSS 3.1 9.8(AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H) · 공개 PoC·실제 악용·CISA KEV 등재 확인 없음",
 title="[NVD] IBM TRIRIGA 무인증 원격 코드 실행(CVE-2026-108370, CVSS 9.8)…12/21 새벽 최상위 크리티컬",
 summary=(
  "**IBM TRIRIGA Application Platform 5.0.0~5.0.10**에서 **신뢰되지 않은 데이터의 역직렬화**로 원격의 무인증 공격자가 임의 코드를 실행할 수 있는 **CVE-2026-108370**(CVSS 3.1 **9.8**)이 NVD에 12월 21일 05:14(한국시간) 등재됐다. 공격 벡터는 네트워크(AV:N)·공격 복잡도 낮음(AC:L)·권한 불필요(PR:N)·사용자 상호작용 불필요(UI:N)이며 기밀성·무결성·가용성 모두 높음(C:H/I:H/A:H)으로 평가됐다.\n\n"
  "**영향** — TRIRIGA는 기업 부동산·시설·공간 관리(IWMS) 플랫폼으로 사내 포털·업무 시스템과 연동되는 경우가 많다. NVD 설명은 영향 버전 범위와 '원격 무인증 임의 코드 실행 가능'만 적고 있으며 **패치 버전은 기재돼 있지 않다**. IBM 보안권고(node/7301287)에서 수정 버전·완화책을 확인해야 한다.\n\n"
  "**위험도 판단** — 등재 시점까지 공개 PoC, 실제 악용 정황, CISA KEV 등재는 확인되지 않았다. 다만 무인증·네트워크 공격이 가능한 9.8 등급이므로 외부에 노출된 TRIRIGA 인스턴스는 우선 점검이 필요하다."),
 pocDetail=(
  "확인된 것: NVD 등재(2026-12-20 20:14 UTC/12/21 05:14 KST), CVE-2026-108370, CVSS 3.1 9.8(AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H), 영향 'IBM TRIRIGA Application Platform 5.0.0 through 5.0.10', 내용 '신뢰되지 않은 데이터 역직렬화로 원격 무인증 공격자가 임의 코드 실행', 참조 IBM 지원 문서 node/7301287.\n"
  "확인되지 않은 것: 수정 버전·임시 완화책(IBM 문서 확인 필요), 공개 PoC·익스플로잇 코드, 실제 악용 사례, CISA KEV 등재 여부, 국내 도입 기관."),
 action=(
  "① 자산 목록에서 IBM TRIRIGA Application Platform 5.0.0~5.0.10 사용 여부를 확인하고 IBM 보안권고(node/7301287)의 수정 버전·완화책을 즉시 확인한다. "
  "② 인터넷에 직접 노출된 TRIRIGA 관리·사용자 콘솔은 VPN·접근제어 뒤로 옮기고, 패치 전까지 비정상 자동화 요청·역직렬화 관련 오류를 모니터링한다. "
  "③ 패치 후에도 웹쉘·신규 관리자 계정·비정상 프로세스 생성 흔적을 점검한다."),
 links=[
  {"label":"NVD — CVE-2026-108370 (IBM TRIRIGA Application Platform, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-108370"},
  {"label":"IBM Support — TRIRIGA 보안권고 node/7301287","url":"https://www.ibm.com/support/pages/node/7301287"},
 ],
)

# 4 기업·개발 인프라 크리티컬 묶음
add(
 id="2026-12-21-overnight-critical-cve-roundup-mit-krb5-capz-snipeit-tooljet-ftm-wallos",
 category="vuln", severity="high",
 severityLabel="12/21 06:11~06:22 KST NVD·GitHub Advisory 신규 크리티컬 — MIT Kerberos krb5 1.22.4 kadmind 9.9 · CAPZ 3건 9.6~9.9 · Snipe-IT 9.8 · ToolJet 9.3 · IBM FTM 9.3 · AVideo 9.3 · XStore 9.3 · Wallos 9.1 · SiYuan 9.3(CVSS4) · 공개 PoC·실제 악용 확인 없음 · 12/19 기수록 OpenGrok·R1Soft·Tapflow 제외",
 pocStatus="none",
 pocLabel="NVD·GitHub Advisory 2026-12-20 21:11~21:22 UTC(12/21 06:11~06:22 KST) · MIT krb5 권고 krb5-1.22.5 · CAPZ releases v1.26.3·v1.27.2·v1.28.2 · Snipe-IT GHSA-hr9m-63rg-9v85 · ToolJet GHSA-4r2r-4q39-r74r · IBM node/7300731 · 공개 익스플로잇·실제 악용·KEV 등재 확인 없음",
 title="[NVD·GHSA] 밤사이 크리티컬 10건…Kerberos krb5 9.9·CAPZ 9.9/9.6·Snipe-IT 9.8·ToolJet 9.3·IBM FTM 9.3",
 summary=(
  "12월 21일 06시 무렵(한국시간) NVD와 GitHub Advisory에 새로 올라온 **CVSS 9.0 이상 크리티컬** 가운데 주요 기업·개발 인프라 취약점이다. 12/19 파일에 이미 수록된 Oracle OpenGrok(127465)·R1Soft(155756)·Tapflow(155382)는 제외했다.\n\n"
  "**① MIT Kerberos 5(krb5) 1.22.4 — CVE-2026-155441 (CVSS 3.1 9.9)** — 인증된 공격자가 비밀번호 변경 요청에서 kadmind가 잘못된 포인터를 해제하게 만들어 권한 상승·서비스 장악이 가능하다(AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H). **1.22.5**에서 수정.\n\n"
  "**② Cluster API Provider Azure(CAPZ) 3건 — CVE-2026-153060(9.9)·CVE-2026-150035(9.9)·CVE-2026-153059(9.6)** — 멀티테넌트 관리 클러스터에서 테넌트가 AzureClusterIdentity의 네임스페이스·allowedNamespaces 검증 누락이나 certPath 설정을 악용해 다른 네임스페이스의 서비스 주체 자격증명·인증서, 컨트롤러의 서비스어카운트 토큰·워크로드 아이덴티티 토큰까지 읽을 수 있다. **v1.26.3·v1.27.2·v1.28.2**(및 v1.29.0)에서 수정.\n\n"
  "**③ Snipe-IT 8.8.1 미만 — CVE-2026-156125 (9.8)** — 자산관리 오픈소스. `login_remote_user_header_name`이 `HTTP_` 접두사로 설정된 경우 공격자가 헤더를 위조해 GET /login으로 **MFA·감사 로그 없이 관리자 세션을 장악**한다. 같은 제품의 CSS 살균 우회(CVE-2026-156144, 8.7)도 함께 패치됐다.\n\n"
  "**④ ToolJet 4.0.6-LTS 미만 — CVE-2026-156112 (9.3)** — SSRF 차단 목록이 대괄호 IPv6 리터럴(`[::1]`, `[::ffff:169.254.169.254]`)을 걸러내지 못해 루프백 서비스와 클라우드 메타데이터 자격증명에 접근할 수 있다.\n\n"
  "**⑤ IBM Financial Transaction Manager(FTM) 4.0.6.0~4.0.11.2 — CVE-2026-18088 (9.3)** — 원격 공격자가 XSS로 민감정보를 얻거나 무단 작업을 수행할 수 있다.\n\n"
  "**⑥ 그 외** — **Wallos 5.11.3 미만 CVE-2026-156015(9.1)** 무인증 `/db/wallos.db` 다운로드로 비밀번호 해시·API 키·TOTP 시크릿 유출, **WordPress XStore 9.7.12 미만 CVE-2026-152407(9.3)** 블라인드 SQL 인젝션, **AVideo 29.11.0 미만 CVE-2026-156043·156044(각 9.3)** XSS, **SiYuan 3.9.0 미만 CVE-2026-156080(CVSS 4.0 9.3/3.1 8.6)** 저장형 XSS.\n\n"
  "모두 등재 시점까지 공개 익스플로잇·실제 악용·KEV 등재가 확인되지 않았다."),
 pocDetail=(
  "확인된 것: NVD·GitHub Advisory 등재 시각(12/20 21:11~21:22 UTC/12/21 06:11~06:22 KST)과 CVSS·설명 — CVE-2026-155441(MIT krb5 1.22.4→1.22.5, 9.9), CVE-2026-153060·150035(CAPZ, 각 9.9)·153059(9.6), 수정 v1.26.3·v1.27.2·v1.28.2·v1.29.0, CVE-2026-156125(Snipe-IT <8.8.1, 9.8, GHSA-hr9m-63rg-9v85), CVE-2026-156112(ToolJet <4.0.6-LTS, 9.3, GHSA-4r2r-4q39-r74r), CVE-2026-18088(IBM FTM 4.0.6.0~4.0.11.2, 9.3, IBM node/7300731), CVE-2026-156015(Wallos <5.11.3, 9.1), CVE-2026-152407(XStore <9.7.12, 9.3), CVE-2026-156043·156044(AVideo <29.11.0, 각 9.3), CVE-2026-156080(SiYuan <3.9.0, CVSS4 9.3).\n"
  "확인되지 않은 것: 공개 PoC·익스플로잇 코드 여부, 실제 악용 사례, CISA KEV 등재 여부, 국내 사용 기관."),
 action=(
  "① Kerberos KDC·kadmind 운영 환경(리눅스·AD 연동 등)은 krb5 1.22.5 이상으로 신속히 올린다. "
  "② AKS·CAPZ로 관리 클러스터를 운영 중이면 v1.26.3·v1.27.2·v1.28.2 이상으로 업그레이드하고, 멀티테넌트 테넌트가 AzureClusterIdentity를 만들 수 있는지 권한을 재검토한다. "
  "③ 사내 자산관리(Snipe-IT)·로우코드(ToolJet)·금융 연동(IBM FTM)을 쓰면 최신 패치를 적용하고 인터넷 노출을 최소화한다. "
  "④ Wallos·XStore(WordPress)·AVideo 같은 셀프호스팅 도구는 DB 파일 경로·플러그인 버전을 점검하고 외부 노출을 차단한다."),
 links=[
  {"label":"NVD — CVE-2026-155441 (MIT krb5 kadmind, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-155441"},
  {"label":"MIT Kerberos — krb5 1.22.5 릴리스 노트","url":"https://web.mit.edu/kerberos/krb5-1.22/krb5-1.22.5.html"},
  {"label":"GitHub — cluster-api-provider-azure v1.28.2 릴리스(CAPZ 3건 수정)","url":"https://github.com/kubernetes-sigs/cluster-api-provider-azure/releases/tag/v1.28.2"},
  {"label":"GitHub Advisory — Snipe-IT 인증 우회(CVE-2026-156125)","url":"https://github.com/grokability/snipe-it/security/advisories/GHSA-hr9m-63rg-9v85"},
  {"label":"GitHub Advisory — ToolJet SSRF 우회(CVE-2026-156112)","url":"https://github.com/ToolJet/ToolJet/security/advisories/GHSA-4r2r-4q39-r74r"},
  {"label":"IBM Support — Financial Transaction Manager 보안권고 node/7300731","url":"https://www.ibm.com/support/pages/node/7300731"},
  {"label":"GitHub Advisory — Wallos DB 노출(CVE-2026-156015)","url":"https://github.com/advisories/GHSA-3gq7-qx42-hpxv"},
 ],
)

# 5 IoT·엣지 장비 공개 PoC
add(
 id="2026-12-21-symetrix-linksys-trendnet-draytek-mitrastar-10-0-public-poc-nvd-ghsa",
 category="vuln", severity="high",
 severityLabel="NVD·GitHub Advisory 12/21 06:16~06:17 KST · Symetrix Edge Audio DSP CVSS 10.0 3건 · Linksys MR6350 9.1~10.0 4건 · TRENDnet TEW-921DAP CVSS 10.0 4건 · DrayTek Vigor2960 9.1~9.9 4건(1.5.1.7 패치) · MitraStar GPT-2741GNAC 9.9 · 대부분 공개 PoC 존재, 제조사 무응답 다수",
 pocStatus="poc",
 pocLabel="NVD·GitHub Advisory 2026-12-20 21:16~21:17 UTC(12/21 06:16~06:17 KST) · VulnDB·GitHub 공개 감사 저장소(익스플로잇 공개 표기) · DrayTek은 1.5.1.7로 수정·yikesoftware 공개 분석 · Symetrix·TRENDnet·MitraStar는 제조사 무응답, Linksys 패치 정보 없음 · 실제 악용 정황 미확인",
 title="[NVD] Symetrix·Linksys·TRENDnet 장비 CVSS 10.0 취약점…공개 PoC 존재, DrayTek은 1.5.1.7 긴급 패치",
 summary=(
  "12월 21일 06시 16~17분(한국시간) NVD·GitHub Advisory에 올라온 **라우터·오디오 DSP 등 엣지 장비의 CVSS 9.1~10.0 취약점**이다. 대부분 **공개 PoC(익스플로잇)가 존재**하고 제조사가 응답하지 않은 사례가 많다.\n\n"
  "**① Symetrix Edge Audio DSP 1.26 — CVE-2026-156190·156191·156192 (CVSS 3.1 10.0, 156191는 CVSS 4.0 9.3)** — `arc_mix_cgi`의 OS 명령 주입(156190), `IsUserAuthenticated`의 스택 기반 버퍼 오버플로(156191, 공개 익스플로잇), `arc_mix_cgi`·`arc_web_cgi`·`dialer_cgi`의 부적절한 인증(156192). 모두 원격에서 무인증으로 악용 가능하며 제조사는 사전 연락에 응하지 않았다.\n\n"
  "**② Linksys MR6350 1.1.3.216612/1.1.3.216943 — CVE-2026-155989(10.0)·155991(10.0)·155988(9.9)·155990(9.1)** — `/usr/sbin/sct_server` OS 명령 주입(155989), `/usr/sbin/fwcc` 펌웨어 업데이트 서명 검증 오류(155991), `/usr/sbin/offline-notifier.cron` 명령 주입(155988), JNAP `BTRequestGetSmartConnectStatus`의 pin 명령 주입(155990). 공개 익스플로잇 존재.\n\n"
  "**③ TRENDnet TEW-921DAP 2.13B02/2.18B03 — CVE-2026-155980·155981·155983·155984 (CVSS 3.1 10.0)** — `ezmesh_connect.lua`의 dpp_info 명령 주입(155980), `download_pic`의 url 명령 주입(155981), `cloud_user_list_add`(155983), `/www/cgi/ssi` 인증 누락(155984). 공개 익스플로잇 존재, 제조사 무응답.\n\n"
  "**④ DrayTek Vigor2960 1.5.1.6 — CVE-2026-155966·155967·155968(9.1)·155969(9.9)** — `set_ap_map_config`·`delete_map_profile`·`delete_wlan_profile`(관리자 권한)과 `setSWMOption` mac_addr(낮은 권한) 명령 주입, 공개 익스플로잇 존재. **1.5.1.7**로 업그레이드하면 해결된다. 12/18 브리핑의 Vigor2960 힙 오버플로와는 별개 취약점이다.\n\n"
  "**⑤ MitraStar GPT-2741GNAC — CVE-2026-155970 (9.9)** — `mhs_diagnose.cgi`의 diagAddr 명령 주입(낮은 권한), 공개 익스플로잇 존재, 제조사 무응답."),
 pocDetail=(
  "확인된 것: NVD·GitHub Advisory 등재 시각(12/20 21:16~21:17 UTC/12/21 06:16~06:17 KST), CVSS·설명·참조 — Symetrix Edge Audio DSP 1.26(CVE-2026-156190·156191·156192, 제조사 무응답, GitHub 공개 코드 감사 저장소), Linksys MR6350 1.1.3.216612/216943(CVE-2026-155989·155991·155988·155990, 공개 익스플로잇), TRENDnet TEW-921DAP 2.13B02/2.18B03(CVE-2026-155980·155981·155983·155984, 공개 익스플로잇·제조사 무응답), DrayTek Vigor2960 1.5.1.6(CVE-2026-155966·155967·155968·155969, 수정 1.5.1.7), MitraStar GPT-2741GNAC(CVE-2026-155970, 제조사 무응답).\n"
  "확인되지 않은 것: 실제 악용 정황, 국내 노출 대수, Linksys·TRENDnet·Symetrix·MitraStar 패치 제공 여부."),
 action=(
  "① 자산 목록에서 Symetrix Edge Audio DSP, Linksys MR6350, TRENDnet TEW-921DAP, DrayTek Vigor2960, MitraStar GPT-2741GNAC 사용 여부를 확인한다. "
  "② DrayTek Vigor2960은 1.5.1.7 이상으로 즉시 올리고, 패치가 없는 장비는 관리 인터페이스의 인터넷 노출을 막고 원격 관리·UPnP를 끈 뒤 신뢰망 VLAN으로 격리한다. "
  "③ 공개 PoC가 있으므로 노출 장비의 설정 변경·신규 계정·비정상 재부팅을 점검하고, 교체 가능하면 지원이 확인된 제품으로 바꾼다."),
 links=[
  {"label":"NVD — CVE-2026-156190 (Symetrix Edge Audio DSP, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156190"},
  {"label":"NVD — CVE-2026-155989 (Linksys MR6350 sct_server 명령 주입, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-155989"},
  {"label":"NVD — CVE-2026-155984 (TRENDnet TEW-921DAP 인증 누락, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-155984"},
  {"label":"NVD — CVE-2026-155969 (DrayTek Vigor2960 setSWMOption 명령 주입, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-155969"},
  {"label":"DrayTek — Vigor2960 펌웨어 v1.5.1.7","url":"https://fw.draytek.com.tw/Vigor2960/Firmware/v1.5.1.7/"},
  {"label":"NVD — CVE-2026-155970 (MitraStar GPT-2741GNAC 명령 주입, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-155970"},
 ],
)

# 6 추적
add(
 id="2026-12-21-tracking-psk-qilin-kev-mitel-deadline-public-notices-darksword",
 category="incident", severity="low",
 severityLabel="PSK홀딩스(Qilin) 12/20 23:01 공개 시한 경과·유출 증거 확인 안 됨(12/21 02:05 KST 갱신) · CISA KEV 신규 없음(catalog 12/18, 1,861건), Mitel MiCollab 8건 오늘 12/21 조치 시한 · KISA·개보위·국정원 신규 공지 없음 · 산업인력공단·한수원 밤사이 후속 없음 · DarkSword 매체명 미공개",
 pocStatus="na",
 pocLabel="Mallory 2026-12-20 17:05 UTC(12/21 02:05 KST) 갱신 · CISA KEV JSON catalogVersion 2026.12.18·dateReleased 12/18 19:46 UTC 확인(12/21 06:50 KST 조회) · KISA 보호나라 목록 최신 12/18 · 개인정보위 보도자료 최신 12/18 · 확인된 새 사실 없음",
 title="[추적] PSK홀딩스(Qilin) 23:01 시한 경과·유출 증거 확인 안 됨…CISA KEV 신규 없음, Mitel 8건 오늘 시한",
 summary=(
  "**① PSK홀딩스·Qilin** — 12월 20일 23시 1분(한국시간)으로 예고된 Qilin의 데이터 공개 시한이 지났으나, 12월 21일 02시 5분 기준 확인된 공개 자료(Mallory, 4개 출처 집계)에서는 **침해나 유출이 확인됐다는 증거나 공개된 데이터가 없다**. 조직은 'PSK Holding Group Co., Ltd'와 pskholding.com 도메인을 게재하고 20일 공개를 예고했을 뿐 유출 자료의 종류·규모를 밝히지 않았고, PSK홀딩스도 공식 입장을 내지 않았다. 유출 사이트 게재는 허위·재활용·압박성 주장일 수 있어 검증 전에는 침해로 단정할 수 없다.\n\n"
  "**② CISA KEV** — 12월 21일 06시 50분 현재 KEV 카탈로그 버전은 **2026.12.18**(총 1,861건)로, 12월 18일 이후 **신규 등재가 없다**. 12월 18일 추가된 **Mitel MiCollab·MiVoice 8건의 연방기관 조치 시한이 오늘(12월 21일)**이다(이 중 7건은 BOD 26-04에 따른 포렌식 트리아지 의무, CVE-2026-146879는 제외). Acronis Backup 2건 시한은 2027년 1월 1일이다.\n\n"
  "**③ 공공기관 공지** — KISA 보호나라 보안공지는 최신이 12월 18일(Node.js·SonicWall·Fortinet·PHP·지란지교시큐리티·Trellix)이며 19~20일 신규 공지가 없다. 개인정보보호위원회 보도자료도 최신이 12월 18일 '스마트 글래스 개인정보 보호 안내서'다. 국가사이버안보센터 공공분야 사이버 위기경보는 12월 15일 '주의' 상향 이후 2027년 1월 14일 18시까지 유지된다.\n\n"
  "**④ 국내 후속** — 한국산업인력공단(NCS 8만839명)·한수원(1만6,993명) 유출은 밤사이 공단·회사·당국의 새 발표가 없었다(밤사이 보도는 전날 발표 전재). 국내 언론사 4곳 DarkSword 워터링홀의 **피해 매체명은 여전히 비공개**다."),
 pocDetail=(
  "확인된 것: Mallory 2026-12-21 02:05 KST 갱신(Qilin 게재·20일 공개 예고, 침해·유출 검증 안 됨), CISA KEV JSON(catalogVersion 2026.12.18, count 1,861, dateReleased 2026-12-18 19:46 UTC, 12/18 추가 10건 중 Mitel 8건 dueDate 2026-12-21·Acronis 2건 2027-01-01), KISA 보호나라 공지 목록 최신 12/18, 개인정보위 보도자료 목록 최신 12/18, NCSC 공공 '주의' 2026-12-15 09:00~2027-01-14 18:00.\n"
  "확인되지 않은 것: PSK홀딩스 실제 침해·유출 여부와 규모, 회사·KISA·관계기관 공식 확인, 12/19~20 공공기관 신규 공지(DarkSword 매체명 포함), 산업인력공단·한수원 추가 발표."),
 action=(
  "① PSK홀딩스(피에스케이홀딩스)는 아직 침해가 확인되지 않았으므로, 2차 유포·협박성 게시글이나 '유출 조회' 사칭에 주의하고 회사 공식 공시·공지를 기준으로 판단한다. "
  "② Mitel MiCollab·MiVoice Business SVI 운영 기관은 오늘(12/21)이 KEV 조치 시한이다 — MiCollab 10.3 HF1(10.3.0.105)·MiVB SVI R2.1.0.9-6 이상 적용과 AWV slides 웹쉘 점검을 마친다. "
  "③ 산업인력공단·한수원 유출 대상자는 공식 통지와 문의처를 통해서만 확인하고, 사칭 '보상·확인' 연락을 경계한다."),
 links=[
  {"label":"Mallory — Qilin leak-site claim puts South Korean chip equipment firm PSK HOLDINGS under scrutiny(12/21 02:05 KST 갱신)","url":"https://mallory.ai/stories/01a2946b-4acf-7eaa-9720-ee0ecdf0d8f2"},
  {"label":"CISA — Known Exploited Vulnerabilities Catalog","url":"https://www.cisa.gov/known-exploited-vulnerabilities-catalog"},
  {"label":"CISA — CISA Adds 10 Known Exploited Vulnerabilities to Catalog(2026-12-18)","url":"https://www.cisa.gov/news-events/alerts/2026/12/18/cisa-adds-10-known-exploited-vulnerabilities-catalog"},
  {"label":"KISA 보호나라 — 보안공지 목록(최신 2026-12-18)","url":"https://www.boho.or.kr/kr/bbs/list.do?bbsId=B0000133&categoryCode=&menuNo=205020&pageIndex=1&searchCnd=&searchWrd="},
  {"label":"개인정보보호위원회 — 보도자료 목록(최신 2026-12-18)","url":"https://pipc.go.kr/np/cop/bbs/selectBoardList.do?bbsId=BS074&menuId=MN212"},
 ],
)

# 쓰기
os.makedirs(DATA, exist_ok=True)
out = os.path.join(DATA, f"{D}.json")
with open(out, "w", encoding="utf-8") as f:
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

print("wrote", out, len(items), "items; index head:", idx[:3])
