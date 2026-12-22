# -*- coding: utf-8 -*-
import json, os

D = "2026-12-22"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
out = os.path.join(DATA, D + ".json")

with open(out, encoding="utf-8") as f:
    items = json.load(f)

existing_ids = {x["id"] for x in items}
new_items = []

def add(**kw):
    kw.setdefault("date", D)
    if kw["id"] in existing_ids:
        raise SystemExit("duplicate id: " + kw["id"])
    new_items.append(kw)

# 16 NemesIIS 국내 확산 후속
add(
 id="2026-12-22-nemesiis-domestic-spread-21-orgs-hanmi-webshell-followup",
 category="incident", severity="high",
 severityLabel="[후속] 보안뉴스 12/22 08:15 KST · SOCRadar CTI 국내 기업·기관 21곳에서 NemesIIS(CVE-2026-142748) 침해 정황·시도 관찰 · 한미약품·한미사이언스 자격증명 탈취·웹셸·로더 배포 흔적, 일부 물류기업 활성 웹셸·명령 실행 · 언론사·교육기관·정부부처·일반기업까지 확산 정황 · 한미약품 유출과의 관련성은 미입증",
 pocStatus="exploited",
 pocLabel="보안뉴스 2026-12-22 08:15 KST(강현주 기자) · SOCRadar CTI 분석·인사이트그룹 Recorded Future CTI 조사·Lupovis 관측 인용 · CVE-2026-142748, CISA KEV 등재(12/09, 마감 12/12)·실제 악용 확인",
 title="[후속] '네메스IIS' 국내 확산…한미약품 등 20여 기업·기관·언론사까지 침해 정황",
 summary=(
  "**NemesIIS(CVE-2026-142748)** 취약점을 악용한 침해 피해 또는 공격 시도 정황이 **한미약품 등 국내 20곳 이상 기업·기관**에서 포착됐다고 12월 22일 08:15 보안뉴스가 보도했다.\n\n"
  "**CTI 분석 결과** — 인사이트그룹은 레코디드퓨처 CTI 플랫폼으로 조사해 **11월 다크웹 '러시안 마켓'(Russian Market) 자격증명 로그 목록**에서 한미약품 도메인이 언급된 흔적을 확인했다. SOC레이더(SOCRadar) CTI 분석에서는 **국내 기업·기관 21곳**에서 이 취약점으로 인한 침해 정황 또는 시도가 관찰됐다. 제약 분야의 **한미약품·한미사이언스**에서 자격증명 탈취 정황과 **웹셸·로더** 배포 흔적이 보였다. 루포비스는 국내 제약사 내부 서버 침해와 5.5GB 데이터 유출 정황을 밝힌 바 있으며, 전 세계 약 5,300대 서버(한국 서버 약 170대)가 피해를 봤다고 관측했다.\n\n"
  "**확산 범위** — 언론사, 교육기관, 일반 기업까지 국내 전반에서 포착됐다. 일부 물류기업에서는 **활성 웹셸과 명령 실행** 흔적이 보였고, **정부부처와 일부 언론사**를 포함한 여러 조직에도 공격 시도 정황이 있었다. 다만 각 기관의 실제 침투 경로와 피해 규모는 추가 조사가 필요하다.\n\n"
  "**한미약품 유출과의 관계** — 한미약품·한미사이언스·온라인팜은 12월 11일 공격으로 개인정보가 유출된 사실을 14일 공지했다. 이번 CTI상의 NemesIIS 악용 정황이 최근 개인정보 유출과 직접 관련됐다는 점은 입증되지 않았으나, 일각에서 연관 가능성도 제기된다.\n\n"
  "**대응** — 인터넷에 노출된 IIS·ASP.NET 서버에 패치를 신속히 적용하고, 이미 노출됐던 서버는 웹셸 존재 여부, 비정상 애플리케이션 풀 자식 프로세스, 머신 키 변경 흔적을 정밀 탐색해야 한다. 패치에 그치지 않고 자격증명·키 전면 교체와 내부망 이동 징후 점검이 병행돼야 한다."
 ),
 pocDetail=(
  "확인된 것: 보안뉴스 2026-12-22 08:15 KST 보도, CVE-2026-142748(NemesIIS, CVSS 9.8, IIS·ASP.NET 무인증 RCE), SOCRadar CTI 국내 21곳 침해 정황·시도, 한미약품·한미사이언스 자격증명 탈취·웹셸·로더 배포 흔적, 인사이트그룹의 러시아 마켓 11월 자격증명 로그 언급, 루포비스 제약사 5.5GB·전 세계 5,300대·한국 170여 대, 일부 물류기업 활성 웹셸·명령 실행, 정부부처·일부 언론사 공격 시도 정황, 한미약품·한미사이언스·온라인팜 12/11 공격·14일 공지, CISA KEV 등재(12/09, 마감 12/12).\n"
  "확인되지 않은 것: 한미약품 유출과 NemesIIS 악용의 직접 연관성, 기관별 침투 경로·피해 규모·유출 항목, 21곳 기관 명단, 해외 관측치의 독립 검증."
 ),
 action=(
  "① 인터넷에 노출된 IIS·ASP.NET 서버는 CVE-2026-142748 패치를 적용하고 시스템을 재부팅한다. "
  "② 패치 전 침해 의심 서버는 웹셸 파일, w3wp.exe의 비정상 자식 프로세스(cmd·powershell), ASP.NET 머신 키 변경과 `web.config` 변조를 점검한다. "
  "③ 노출됐을 수 있는 자격증명·API 키·머신 키를 교체하고, 내부망 이동 징후와 비정상 로그인을 확인한다."
 ),
 links=[
  {"label":"보안뉴스 — '네메스IIS' 취약점 공격 국내 확산... 한미약품 등 20여 기업·기관·언론사까지 (2026-12-22 08:15)","url":"https://www.boannews.com/news/articleView.html?idxno=148151"},
  {"label":"NVD — CVE-2026-142748 (NemesIIS, IIS/ASP.NET 무인증 RCE, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-142748"},
 ],
)

# 17 Sitejet Builder for cPanel CVE-2026-152738
add(
 id="2026-12-22-sitejet-builder-cpanel-cve-2026-152738-unauth-rce-9-8",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 07:19 KST 등재 · Sitejet Builder for cPanel(cpanel-sitejet-plugin) 4.15.6-1 미만 폼 핸들러 인자 주입(CWE-88) → 무인증 원격 명령 실행, 웹사이트 소유 cPanel 계정 권한 · CVSS 3.1 9.8 · Sitejet Builder로 게시한 사이트만 영향 · 4.15.6-1+cpanel-plugin-common 1.26.1 이상으로 수정 · 공개 PoC·KEV 없음",
 pocStatus="none",
 pocLabel="NVD 2026-12-21 22:19 UTC(12/22 07:19 KST) 등재 · HackerOne CNA 22:03 UTC · cPanel 권고 2026-12-17 · CVSS 3.1 9.8 · 공개 PoC 없음 · CISA KEV 미등재(카탈로그 2026.12.18) · EPSS 미채점",
 title="[NVD] Sitejet Builder for cPanel 무인증 RCE(CVE-2026-152738, CVSS 9.8)…게시 사이트 폼 핸들러 인자 주입",
 summary=(
  "**Sitejet Builder for cPanel**(`cpanel-sitejet-plugin`) **4.15.6-1 미만**에서 웹사이트와 함께 게시되는 **폼 핸들러(form handler)**의 인자 주입(CWE-88)으로, 계정·자격증명이 없는 원격 공격자가 해당 웹사이트를 소유한 **cPanel 계정 권한으로 서버 명령을 실행**할 수 있는 **CVE-2026-152738**(CVSS 3.1 **9.8**)이 12월 22일 07:19(한국시간) NVD에 등재됐다.\n\n"
  "**영향 범위** — cPanel 권고에 따르면 **Sitejet Builder for cPanel로 게시(publish)한 웹사이트**만 영향을 받는다(빌더를 사용하지 않은 서버는 폼 핸들러가 노출되지 않음). 공격자는 게시된 사이트의 폼 엔드포인트에 조작된 요청을 보내 계정 소유자 권한으로 명령을 실행할 수 있어, 웹사이트 파일·계정이 접근할 수 있는 데이터베이스·저장된 자격증명·같은 cPanel 사용자의 다른 사이트까지 위험하다.\n\n"
  "**수정·대응** — cPanel은 **4.15.6-1 이상**(`cpanel-plugin-common` 1.26.1 이상 필요)을 제공한다. SSH에서 `yum update cpanel-sitejet-plugin`으로 업데이트하면 이미 게시된 사이트의 폼 핸들러도 다시 작성된다. 4.15.6-1 이전 백업에서 사이트를 복원·이전한 경우에는 Sitejet Builder에서 다시 게시해야 한다. Sitejet은 상류에서도 공격을 차단하는 수정을 배포했다. 제보자는 Kaj Kuosmanen/Blackrose.fi이며, 등재 시점까지 공개 PoC·실제 악용·CISA KEV 등재는 확인되지 않았다."
 ),
 pocDetail=(
  "확인된 것: NVD 등재(2026-12-21 22:19 UTC/12-22 07:19 KST), CVE-2026-152738, CVSS 3.1 9.8(AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H), CWE-88, 영향 Sitejet Builder for cPanel(cpanel-sitejet-plugin) 4.15.6-1 미만(게시 사이트만), 수정 4.15.6-1+cpanel-plugin-common 1.26.1 이상, cPanel 권고 12/17, 제보 Kaj Kuosmanen/Blackrose.fi, CISA KEV 미등재(카탈로그 2026.12.18), 공개 PoC 없음.\n"
  "확인되지 않은 것: 실제 악용 사례, 국내 cPanel 호스팅 사용 현황."
 ),
 action=(
  "① cPanel 서버 관리자는 `cpanel-sitejet-plugin`을 4.15.6-1 이상으로 업데이트하고 `cpanel-plugin-common` 1.26.1 이상을 확인한다. "
  "② 4.15.6-1 이전 백업에서 복원·이전한 Sitejet 사이트는 다시 게시한다. "
  "③ Sitejet Builder를 쓰지 않거나 노출이 불필요한 서버는 플러그인 제거·비활성화를 검토하고, 게시된 사이트 폼 핸들러 요청 로그에서 비정상 명령·아웃바운드 흔적을 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-152738 (Sitejet Builder for cPanel, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-152738"},
  {"label":"cPanel — Vulnerability CVE-2026-152738: Unauthenticated Remote Code Execution in Sitejet Builder for cPanel","url":"https://support.cpanel.net/hc/en-us/articles/45887408663063-Vulnerability-CVE-2026-152738-Unauthenticated-Remote-Code-Execution-in-Sitejet-Builder-for-cPanel"},
  {"label":"Rapid7 Vulnerability DB — CVE-2026-152738","url":"https://www.rapid7.com/db/vulnerabilities/cve-2026-152738/"},
 ],
)

# 18 VulnCheck 3 criticals
add(
 id="2026-12-22-vulncheck-ikaros-smodels-khoj-cve-2026-156925-156935-156964-9-8",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 08:19 KST VulnCheck CNA 배치 · Ikaros 0.11.0~1.2.6 Spring Boot Actuator 무인증(CVE-2026-156925, 9.8) → /actuator/logfile 평문 super-master 비밀번호 탈취·/console 관리자 로그인 · SModelS 3.3.0 미만 databaseServer eval 주입(CVE-2026-156935, 9.8) · Khoj 1.42.0~2.0.0 미만 VNC 5900 전체 인터페이스 노출·하드코딩 비밀번호(CVE-2026-156964, 9.8) · 3건 모두 수정 버전 존재",
 pocStatus="none",
 pocLabel="NVD 2026-12-21 23:19 UTC(12/22 08:19 KST) VulnCheck CNA 배치 · CVSS 3.1 9.8 / CVSS4 9.3(3건 동일) · GitHub Security Advisory GHSA-49x8-p2xw-rj27(Ikaros)·GHSA-p6rw-cmqg-2qh7(SModelS)·GHSA-7q2q-q8mc-c79c(Khoj) · 공개 PoC·실제 악용·KEV 등재 확인 안 됨",
 title="[NVD] VulnCheck 크리티컬 3건(CVSS 9.8)…Ikaros 액추에이터 무인증·SModelS eval 주입·Khoj VNC 노출",
 summary=(
  "12월 22일 08:19(한국시간) NVD에 **VulnCheck**를 CNA로 하는 **CVSS 3.1 9.8·CVSS4 9.3 크리티컬 3건**이 등재됐다. 세 건 모두 수정 버전과 GitHub 권고가 함께 공개됐으며, 등재 시점까지 공개 PoC·실제 악용은 확인되지 않았다.\n\n"
  "**① Ikaros 0.11.0~1.2.6 — CVE-2026-156925 (9.8/9.3)** — `/actuator/**` 요청이 어떤 보안 필터 체인에도 매칭되지 않아 **Spring Boot Actuator 엔드포인트에 인증 없이 접근**할 수 있다(CWE-306). 공격자는 관리 데이터를 읽고 로거 레벨을 바꿀 수 있으며, `/actuator/logfile`에서 **평문 super-master 비밀번호**를 꺼내 `/console` 관리자 인터페이스에 로그인할 수 있다. 수정 버전은 **1.2.7**.\n\n"
  "**② SModelS 3.3.0 미만 — CVE-2026-156935 (9.8/9.3)** — `DatabaseServer.lookUpResult()`가 쿼리 패킷의 마지막 콜론 구분 필드를 `eval()`해, **인증 없는 데이터베이스 서버 소켓에 접속할 수 있는 공격자**가 서버 사용자 권한으로 파이썬 코드를 실행한다(CWE-95). 수정 버전은 **3.3.0**.\n\n"
  "**③ Khoj 1.42.0 이상 2.0.0 미만 — CVE-2026-156964 (9.8/9.3)** — 기본 설정이 computer 서비스의 **VNC 포트 5900을 모든 인터페이스에 노출**하고 **하드코딩된 비밀번호**를 쓴다(CWE-1188). 원격 무인증 공격자가 VNC 데스크톱에 로그인한 뒤 비밀번호 없는 sudo로 **루트 코드 실행**과 다른 Khoj 서비스 접근이 가능하다. 수정 버전은 **2.0.0**.\n\n"
  "**실무 판단** — 셋 다 인터넷에 노출될 수 있는 자체 호스팅·개발 도구다. 해당 제품을 쓰지 않으면 해당 없지만, 노출된 Ikaros Actuator·SModelS 데이터베이스 소켓·Khoj VNC 포트 5900이 있는지 자산 목록에서 먼저 확인해야 한다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-21 23:19 UTC(12/22 08:19 KST) VulnCheck CNA 배치, CVE-2026-156925(Ikaros 0.11.0~1.2.7 미만, /actuator/** 무인증·/actuator/logfile 평문 super-master 비밀번호, 수정 1.2.7), CVE-2026-156935(SModelS 3.3.0 미만, eval 주입, 수정 3.3.0, GitHub issue #58), CVE-2026-156964(Khoj 1.42.0~2.0.0 미만, VNC 5900·하드코딩 비밀번호, 수정 2.0.0), CVSS 3.1 9.8·CVSS4 9.3, GHSA-49x8-p2xw-rj27·GHSA-p6rw-cmqg-2qh7·GHSA-7q2q-q8mc-c79c, VulnCheck 권고.\n"
  "확인되지 않은 것: 공개 PoC·익스플로잇 코드, 실제 악용 사례, CISA KEV 등재, 국내 도입 기관."
 ),
 action=(
  "① Ikaros를 1.2.7 이상, SModelS를 3.3.0 이상, Khoj를 2.0.0 이상으로 업그레이드한다. "
  "② 패치 전까지 Ikaros `/actuator/**`·`/console`, SModelS 데이터베이스 서버 포트, Khoj VNC 5900의 외부 노출을 차단하고 인증·방화벽 뒤로 제한한다. "
  "③ 노출 이력이 있으면 Actuator 로그·Khoj VNC 접속 기록과 관리자 비밀번호·자격증명 변경 여부를 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-156925 (Ikaros Actuator 무인증, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156925"},
  {"label":"NVD — CVE-2026-156935 (SModelS eval 주입, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156935"},
  {"label":"NVD — CVE-2026-156964 (Khoj VNC 노출, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156964"},
  {"label":"VulnCheck — Ikaros 0.11.0 before 1.2.7 Missing Authentication on Actuator Endpoints","url":"https://www.vulncheck.com/advisories/ikaros-0.11.0-before-1.2.7-missing-authentication-on-actuator-endpoints"},
  {"label":"VulnCheck — SModelS before 3.3.0 Unauthenticated Code Execution via eval() in databaseServer","url":"https://www.vulncheck.com/advisories/smodels-before-3.3.0-unauthenticated-code-execution-via-eval-in-databaseserver"},
  {"label":"VulnCheck — Khoj 1.42.0 before 2.0.0 Insecure Default Configuration via Exposed VNC Service","url":"https://www.vulncheck.com/advisories/khoj-1.42.0-before-2.0.0-insecure-default-configuration-via-exposed-vnc-service"},
 ],
)

# 19 TOTOLINK A3700R 추가 3건
add(
 id="2026-12-22-totolink-a3700r-cve-2026-156581-156583-156584-public-poc",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 09:20 KST 등재 · TOTOLINK A3700R 9.1.2u.6322_20220609 추가 3건 · infostat.cgi main 스택 버퍼 오버플로(CVE-2026-156581, 9.9) · cstecgi.cgi setStaticDhcpRules mac OS 명령 주입(CVE-2026-156583, 9.1) · mac_del_split 범위 밖 쓰기(CVE-2026-156584, 9.9) · 3건 모두 공개 PoC 명시 · 같은 모델 기수록 CVE-2026-156232(9.8)와 별개 CVE · 제조사 수정 펌웨어 미제시",
 pocStatus="poc",
 pocLabel="NVD 2026-12-22 00:20 UTC(09:20 KST) VulDB CNA 배치 · CVSS 3.1 9.9/9.1/9.9(CVSS4 8.6/8.5/8.6) · 공개 PoC hackmd.io 3건·VulDB 462544·462545·462546 · GitHub GHSA-76q2-c37q-2q72·GHSA-rq8f-4x5h-cw6m·GHSA-c232-cp9h-c3wf · NVD '공개 익스플로잇 사용 가능'",
 title="[NVD] TOTOLINK A3700R 추가 3건(CVSS 9.9·9.9·9.1)…공개 PoC, 같은 모델 무제한 업로드에 이어",
 summary=(
  "12월 22일 09:20(한국시간) NVD에 **TOTOLINK A3700R**(펌웨어 **9.1.2u.6322_20220609**)의 **CVSS 9.0 이상 3건**이 공개 PoC와 함께 추가 등재됐다. 전날 18:50 회차에 다룬 같은 모델 **CVE-2026-156232**(9.8, `UploadCustomModule` 무제한 업로드)와는 별개 CVE다.\n\n"
  "**① CVE-2026-156581 (CVSS 3.1 9.9, CVSS4 8.6)** — `infostat.cgi`의 `main` 함수에서 조작된 입력으로 **스택 기반 버퍼 오버플로**(CWE-121)가 발생한다. PR:L·원격 악용 가능하며 공개 익스플로잇이 있다(VulDB 462544, hackmd.io/4EsG11U6RaSRQ78oIWnIsQ).\n\n"
  "**② CVE-2026-156583 (9.1, CVSS4 8.5)** — `/www/cgi-bin/cstecgi.cgi`의 `setStaticDhcpRules`에서 `mac` 인자 조작으로 **OS 명령 주입**(CWE-78)이 가능하다. PR:H(관리자 권한) 조건이며 공개 PoC가 있다(VulDB 462545).\n\n"
  "**③ CVE-2026-156584 (9.9, CVSS4 8.6)** — 같은 `cstecgi.cgi`의 `mac_del_split`에서 **범위 밖 쓰기(out-of-bounds write)**가 발생한다. PR:L·원격 악용 가능, 공개 PoC가 있다(VulDB 462546).\n\n"
  "NVD는 세 건 모두 '공개 익스플로잇이 공개돼 사용될 수 있다'고 적고 있으며, 같은 배치에는 CVE-2026-156585(7.3, `getCrpcConfig`) 등 하위 등급도 포함됐다. 제조사 수정 펌웨어는 제시되지 않았다. A3700R은 전날 기수록된 A720R·X5000R·A7100RU·N600R과 함께 국내에서도 쓰이는 TOTOLINK 공유기 모델이다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 00:20 UTC(09:20 KST) VulDB CNA 배치, TOTOLINK A3700R 9.1.2u.6322_20220609, CVE-2026-156581(9.9, infostat.cgi main 스택 버퍼 오버플로)·CVE-2026-156583(9.1, cstecgi.cgi setStaticDhcpRules mac OS 명령 주입)·CVE-2026-156584(9.9, cstecgi.cgi mac_del_split 범위 밖 쓰기), CVSS4 8.6/8.5/8.6, 공개 PoC hackmd.io 3건·VulDB 462544/462545/462546, GHSA-76q2-c37q-2q72·GHSA-rq8f-4x5h-cw6m·GHSA-c232-cp9h-c3wf, 같은 배치 CVE-2026-156585(7.3), 전날 기수록 CVE-2026-156232와 별개 CVE.\n"
  "확인되지 않은 것: 제조사 수정 펌웨어·권고, 실제 악용 사례, CISA KEV 등재, 국내 노출 대수."
 ),
 action=(
  "① TOTOLINK A3700R 사용자는 인터넷 직접 노출(원격 관리·UPnP·포트포워딩)을 차단하고 기본 비밀번호를 바꾼다. "
  "② 제조사 수정 펌웨어 공지가 나오면 즉시 적용하고, 지원 종료·패치 부재 시 교체를 검토한다. "
  "③ 관리자 로그인·DHCP 예약 설정 변경과 비정상 아웃바운드 통신, `cstecgi.cgi`·`infostat.cgi` 비정상 요청 로그를 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-156581 (TOTOLINK A3700R infostat.cgi 버퍼 오버플로, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156581"},
  {"label":"NVD — CVE-2026-156583 (TOTOLINK A3700R setStaticDhcpRules OS 명령 주입, CVSS 9.1)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156583"},
  {"label":"NVD — CVE-2026-156584 (TOTOLINK A3700R mac_del_split 범위 밖 쓰기, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156584"},
  {"label":"VulDB — CVE-2026-156581 (462544)","url":"https://vuldb.com/vuln/462544"},
 ],
)

# 20 [보완] DOJ ShinyHunters indictment
add(
 id="2026-12-22-doj-shinyhunters-el-mainy-lenoir-breachforums-indictment-backfill",
 category="global", severity="low",
 severityLabel="[보완] 美 법무부 12/22 04:48 KST 기소 공개 · ShinyHunters 핵심 멤버 Adel Zohair El Mainy(23)·Rafael Lenoir(27, 프랑스 국적) 기소 · 2020~2021 60여 기업 해킹, 2023년 6월 BreachForums 창설·운영 · El Mainy 2023~2025 30곳 협박 3,000만 달러 이상 요구·690만 달러 이상 수령 · 프랑스서 2025년 체포·구금",
 pocStatus="na",
 pocLabel="미 법무부(DOJ) 2026-12-21 19:48 UTC(12/22 04:48 KST) 보도자료 · 워싱턴서부 연방법원 공소장 공개(2025년 12월 반환) · The Register 12/22 00:02 UTC·The Record 12/21 21:23 UTC·AP·Krebs 보도",
 title="[보완] 美 법무부, ShinyHunters 2명·BreachForums 공동 창설자 기소 공개…60여 기업 해킹·3,000만 달러 협박",
 summary=(
  "미 법무부(DOJ)가 12월 21일(현지시간) 워싱턴서부 연방법원에서 공개된 공소장으로 **ShinyHunters** 핵심 멤버 두 명의 신원을 공개했다. 프랑스 국적인 **아델 조하이르 엘 마이니(Adel Zohair El Mainy, 23)**와 **라파엘 르누아르(Rafael Lenoir, 27)**로, 2025년 프랑스에서 체포돼 구금 중이며 프랑스에서 재판을 받는다.\n\n"
  "**혐의** — 두 사람은 2020~2021년 ShinyHunters의 핵심 구성원으로 미국을 포함한 **60여 기업**의 데이터를 해킹·탈취하고 몸값을 요구한 혐의, 2023년 6월 **BreachForums**를 창설해 2025년 6월까지 운영한 혐의를 받는다. 엘 마이니는 2023년 7월~2025년 6월 **최소 30곳**을 협박해 **3,000만 달러 이상**을 요구하고 **690만 달러 이상**을 받은 혐의도 받는다. 2024년 1월에는 통신사에서 해킹한 **7,000만 건 고객 기록**(사회보장번호·생년월일 포함)을 BreachForums 회원에게 **1만 달러**에 판매했다는 혐의가 적혀 있다. 미 법무부는 이 통신사 이름을 밝히지 않았지만 The Register는 시점과 규모가 AT&T 유출과 맞는다고 전했다.\n\n"
  "**맥락** — 같은 날 네덜란드 로테르담 법원에서는 ShinyHunters 연루 혐의로 구속된 페핀 판 데어 스탑의 첫 공개 심리가 열려 구글 연구자 등 2명 살해 교사 혐의가 공개됐다(당일 별도 수록). DOJ는 이번 기소가 FBI 구인 포털 해킹과는 무관하다고 밝혔다. 공소장 내용은 혐의일 뿐 유죄 판결이 아니다."
 ),
 pocDetail=(
  "확인된 것: DOJ 보도자료(2026-12-21), 워싱턴서부 연방법원 공소장 공개(2025년 12월 반환), 피고 Adel Zohair El Mainy(23)·Rafael Lenoir(27), 2020~2021 60여 기업 해킹, 2023~2025 BreachForums 창설·운영(2025년 3월 회원 29만 2,000명 이상), El Mainy 30곳 협박·3,000만 달러 이상 요구·690만 달러 이상 수령, 7,000만 건 기록 1만 달러 판매 혐의, 2025년 프랑스 체포·구금, The Register 12/22 00:02 UTC·The Record·AP·Krebs 보도.\n"
  "확인되지 않은 것: 재판 결과(혐의 단계), 7,000만 건 통신사 유출과 AT&T 사건의 공식 연결, 판 데어 스탑 사건과의 직접 연관."
 ),
 action=(
  "① ShinyHunters 유출을 협박 소재로 쓰는 사칭 메일·전화에 주의하고, Have I Been Pwned 등 유출 조회 서비스에서 본인 이메일 노출 여부를 확인한다. "
  "② ShinyHunters와 연관된 유출을 겪은 서비스(통신사·티켓마스터·오디도 등) 이용자는 비밀번호·2단계 인증을 재점검한다. "
  "③ 이번 기소는 2020~2021년 침해 및 2023~2025년 협박 혐의에 대한 것이므로, 최근 침해 사고와의 연관은 공식 수사 발표로 확인한다."
 ),
 links=[
  {"label":"U.S. DOJ — Two Members of 'ShinyHunters' Hacking Group and Founders of BreachForums Indicted (2026-12-21)","url":"https://www.justice.gov/opa/pr/two-members-shinyhunters-hacking-group-and-founders-breachforums-indicted"},
  {"label":"The Register — Two more alleged ShinyHunters named while accusations fly of murder-for-hire plot (2026-12-22 00:02 UTC)","url":"https://www.theregister.com/security/2026/12/22/two-more-alleged-shinyhunters-named-while-accusations-fly-of-murder-for-hire-plot-against-ex-google-threat-hunter/5318089"},
  {"label":"The Record — US unseals indictment of two alleged members of ShinyHunters cybercrime group (2026-12-21)","url":"https://therecord.media/shinyhunters-breachforums-suspects-us-indictment-unsealed"},
 ],
)

items.extend(new_items)
with open(out, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(items), "items (+%d)" % len(new_items))
