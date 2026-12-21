# -*- coding: utf-8 -*-
"""2026-12-21 19:00 KST 3시간 모니터링 회차: 신규 3건 + 보완 1건을 오늘 파일에 이어 붙인다."""
import json, os

D = "2026-12-21"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(DATA, f"{D}.json")

with open(OUT, encoding="utf-8") as f:
    items = json.load(f)

SUPERSEDED = {"2026-12-21-totolink-a720r-n600r-cve-2026-156196-156197-10-0"}
items = [x for x in items if x.get("id") not in SUPERSEDED]
have = {x.get("id") for x in items}
new = []

def add(**kw):
    kw.setdefault("date", D)
    if kw["id"] in have:
        return
    new.append(kw)

# 1 dcm4che StoreSCP 경로 순회 (CVE-2026-144471, CVSS 9.1)
add(
 id="2026-12-21-dcm4che-storescp-cve-2026-144471-path-traversal-9-1",
 category="vuln", severity="critical",
 severityLabel="NVD 12/21 18:37 KST 등재 · dcm4che 5.35.2 이하 StoreSCP가 --filepath 미설정 시 C-STORE 요청의 Affected SOP Instance UID를 검증 없이 파일명으로 사용 → '../' 경로 순회로 임의 파일 생성·덮어쓰기(CWE-22, CVSS 3.1 9.1, CVSS 4.0 8.8) · AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H · DICOM 연결만 열면 무인증 원격 공격 가능 · 수정 커밋 271b905(11/13) 반영됐으나 신규 릴리스 미확인(최신 5.35.2) · 실제 악용·KEV 확인 안 됨",
 pocStatus="poc",
 pocLabel="NVD 2026-12-21 09:37 UTC(18:37 KST) 등재 · GitHub 이슈 #1616(2026-10-27, 5.35.2에서 재현 확인)에 재현 절차·결과 공개 · 유지관리자 수정 커밋 271b905(2026-11-13), HL7Rcv·MppsSCP·IanSCP·DcmQRSCP·GetSCU도 PR #1637~#1641로 유사 문제 수정 · 실제 악용·CISA KEV 등재·수정된 신규 릴리스 확인 안 됨",
 title="[NVD] dcm4che StoreSCP 경로 순회(CVE-2026-144471, CVSS 9.1)…무인증 원격 임의 파일 덮어쓰기",
 summary=(
  "Java 기반 오픈소스 DICOM 툴킷 **dcm4che**의 저장 서비스 **StoreSCP**(`org.dcm4che3.tool.storescp.StoreSCP`, dcm4che-tool-storescp)에서 **경로 순회 취약점 CVE-2026-144471**이 NVD에 12월 21일 18:37(한국시간) 등재됐다. CVSS 3.1 **9.1**(Critical), CVSS 4.0 8.8, CWE-22이며 공격 벡터는 네트워크(AV:N)·공격 복잡도 낮음(AC:L)·권한 불필요(PR:N)·사용자 상호작용 불필요(UI:N)다. NVD는 영향 범위를 **5.35.2까지**로 적고 있다.\n\n"
  "**원인** — **--filepath 형식을 지정하지 않은 기본 상태**에서 StoreSCP는 C-STORE 요청의 명령 속성 **(0000,1000) Affected SOP Instance UID**를 저장 디렉터리 아래 **파일 이름으로 그대로** 사용한다. DICOM UID 형식([0-9.]) 검증·정규화 없이 쓰고 경로가 --directory 밖으로 나가는지도 확인하지 않아, UID에 `../`가 들어 있으면 저장 디렉터리 밖에 파일을 만들거나 **기존 파일을 덮어쓴다**(확장자도 붙지 않아 .dcm이 아닌 파일도 대상). 쓰기는 StoreSCP 프로세스 권한으로 이뤄지며 신고자의 컨테이너에서는 root였다.\n\n"
  "**재현** — 5.35.2에서 `StoreSCP -b DCM4CLI:11112 --directory /received --accept-unknown`로 띄우고, SOP Instance UID에 `../../../etc/passwd`를 넣은 C-STORE를 보내면 `/etc/passwd`가 DICOM 스트림으로 덮어써지는 것이 확인됐다(2026-10-27). 별도의 익스플로잇 코드 유통·실제 악용·CISA KEV 등재는 확인되지 않았다.\n\n"
  "**수정** — 유지관리자는 11월 13일 커밋 `271b905`에서 기본 동작으로 C-STORE RQ의 Affected SOP Instance UID를 검증하도록 고쳤다. 이전처럼 데이터셋의 (0008,0018) SOP Instance UID를 검증 없이 쓰려면 `--filepath \"{0008,0018}\"` 옵션을 명시해야 한다. 같은 시기 PR #1637~#1641로 HL7Rcv·MppsSCP·IanSCP·DcmQRSCP·GetSCU의 유사한 파일명 경로 문제도 함께 수정됐다. 다만 19시 기준 최신 릴리스는 10월 15일 **5.35.2**로, **수정이 포함된 신규 배포판은 아직 확인되지 않는다**.\n\n"
  "**위험도** — DICOM 연결을 맺을 수 있는 원격 공격자가 **인증 없이** 임의 파일을 덮어쓸 수 있어 서비스 설정·실행 파일 교체로 이어질 수 있다. DICOM 수신 포트가 외부에 노출된 의료영상 시스템은 우선 점검이 필요하다."),
 pocDetail=(
  "확인된 것: NVD 등재(2026-12-21 09:37:40 UTC / 18:37 KST), CVE-2026-144471, CVSS 3.1 9.1(AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H)·CVSS 4.0 8.8, CWE-22, 영향 'dcm4che through 5.35.2', GitHub 이슈 #1616(2026-10-27 공개, 11-13 종료)의 재현 절차·결과, 그리고 유지관리자 댓글·수정 커밋 271b905(2026-11-13), 관련 PR #1637~#1641·참조 dcm4che/dcm4che, 최신 GitHub 릴리스 5.35.2(2026-10-15).\n"
  "확인되지 않은 것: 수정이 포함된 정식 릴리스 버전·일자, 독립된 공개 익스플로잇 코드, 실제 악용 사례, CISA KEV 등재 여부, 국내 DICOM 서버 노출 현황."),
 action=(
  "① dcm4che 기반 StoreSCP·MppsSCP·IanSCP·DcmQRSCP 등 DICOM 수신 서버의 사용 여부와 버전(5.35.2 이하)을 확인하고, 커밋 271b905가 포함된 빌드로 교체하거나 패치를 적용한다. "
  "② 패치 전까지는 `--filepath` 옵션으로 UID 검증을 끄지 말고 기본 검증을 사용하며, DICOM 포트를 인터넷에 직접 노출하지 말고 VPN·화이트리스트로 제한한다. "
  "③ StoreSCP 서비스 계정 권한을 최소화하고, C-STORE 수신 로그에서 `../`가 들어간 SOP Instance UID나 저장 디렉터리 밖 파일 변경 흔적을 점검한다."),
 links=[
  {"label":"NVD — CVE-2026-144471 (dcm4che StoreSCP 경로 순회, CVSS 9.1)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-144471"},
  {"label":"GitHub — dcm4che/dcm4che 이슈 #1616 (StoreSCP SOPInstanceUID 경로 순회·재현)","url":"https://github.com/dcm4che/dcm4che/issues/1616"},
  {"label":"GitHub — dcm4che/dcm4che 수정 커밋 271b905 (2026-11-13)","url":"https://github.com/dcm4che/dcm4che/commit/271b9050cc7855817f681e81341828b77752a8fc"},
 ],
)

# 2 18:50 VulDB·VulnCheck 배치 CVSS 9.0+ 17건 (TOTOLINK·Linksys·Netis·TRENDnet·D-Link·HeadlessX·Floci)
add(
 id="2026-12-21-evening-vuldb-vulncheck-critical-17-totolink-linksys-netis-trendnet-dlink-floci-headlessx",
 category="vuln", severity="high",
 severityLabel="NVD 12/21 18:50 KST VulDB·VulnCheck 배치 CVSS 9.0+ 18건 중 기수록 D-Link DIR-1260(CVE-2026-156215) 제외 17건 · TOTOLINK 5건(A720R·X5000R·A7100RU 10.0 / N600R 9.9 / A3700R 9.8) · Linksys 6건(WRT320N 9.9·9.1 / Velop LN1100 9.6·9.1×3) · Netis NC63 10.0 · TRENDnet TEW-921DAP 10.0 · D-Link DAP-2310 9.9 · HeadlessX 9.8 · Floci 9.8×2 · 전부 '공개 익스플로잇 공개·사용 가능' 명시 · 제조사 무응답·수정 펌웨어 미제시 다수 · 실제 악용·KEV 확인 안 됨",
 pocStatus="poc",
 pocLabel="NVD 2026-12-21 09:50 UTC(18:50 KST) VulDB(CNA)·VulnCheck(CNA) 배치 · GitHub·Gist 공개 PoC 보고서 다수(Rxlls/IOT_TOTOLINK, w0rkd4tt/Totolink, jackkkk0112/vuls, Zhaoyang-haha/NC63-cves, minifish120·wyxstarry gist 등) · NVD 설명에 'exploit has been disclosed publicly' 문구 · 수정 버전: TOTOLINK·Netis·D-Link·TRENDnet 미제시, HeadlessX 2.2.0·Floci 2.7.0 · 실제 악용·CISA KEV 등재 확인 안 됨",
 title="[NVD] 18:50 크리티컬 17건…TOTOLINK 5·Linksys 6·Netis·TRENDnet·D-Link 공개 PoC, HeadlessX·Floci 9.8",
 summary=(
  "12월 21일 18:50(한국시간) NVD에 **VulDB·VulnCheck**를 CNA로 하는 **CVSS 9.0 이상 18건**이 한꺼번에 등재됐다. 이 가운데 13시 회차에 수록한 D-Link DIR-1260(CVE-2026-156215)을 뺀 **17건**을 정리한다. NVD 설명은 대부분 **공개 익스플로잇이 이미 공개돼 사용될 수 있다**고 적고 있고, 제조사에 조기 연락했지만 응답하지 않았다는 문구도 여러 건에 있다.\n\n"
  "**① TOTOLINK 5건** — **CVE-2026-156196**(10.0, A720R 4.1.5cu.532_B20210610, `/cgi-bin/cstecgi.cgi` `UploadCustomModule`·`File` 인증 누락, CWE-287), **CVE-2026-156211**(10.0, X5000R 9.1.0cu.2350/2415, `cstecgi.cgi` `p` 인자 부적절 인증, GitHub Rxlls/IOT_TOTOLINK), **CVE-2026-156212**(10.0, A7100RU 7.4cu.2313 이하, `setDiagnosisCfg` `ip` 스택 기반 버퍼 오버플로, CWE-119), **CVE-2026-156197**(9.9, N600R 4.3.0cu.7866, `setDiagnosisCfg` `ipDoamin` OS 명령 주입, CWE-77, PR:L), **CVE-2026-156232**(9.8, A3700R 6322, `/www/cgi-bin/cstecgi.cgi` `UploadCustomModule`·`File` 무제한 업로드, CWE-284). 모두 원격에서 무인증 또는 낮은 권한으로 악용 가능하며 **공개 PoC 보고서**가 있다.\n\n"
  "**② Linksys 6건** — **WRT320N 1.0.05.002**: **CVE-2026-156218**(9.9, httpd `get_merge_ipaddr` 스택 버퍼 오버플로, PR:L), **CVE-2026-156219**(9.1, `apply.cgi` `validate_forward_single` `enable` 버퍼 오버플로, PR:H). **Velop LN1100 1.0.9.216616**: **CVE-2026-156238**(9.6, `libolympus_api.so` `Ol_SetSmartConnectServer` `uuid` OS 명령 주입, UI:R), **CVE-2026-156239·156240·156241**(각 9.1, `/etc/init.d/run_central.sh` JNAP SmartConnect 처리의 `pin`·`setupAP` OS 명령 주입, PR:H). Velop는 제조사가 조기 연락에 응답하지 않았다.\n\n"
  "**③ Netis NC63 3.0.0.3327 — CVE-2026-156226 (10.0, CVSS 4.0 9.3)** — `netis.cgi`의 `FUN_00402f84`에서 원격 무인증 스택 기반 버퍼 오버플로(CWE-119). GitHub에 공개 분석 저장소(Zhaoyang-haha/NC63-cves)가 있다.\n\n"
  "**④ TRENDnet TEW-921DAP 2.13B02/2.18B03 — CVE-2026-156245 (10.0)** — `/www/cgi/ssi`의 Action Dispatcher에서 **인증 누락**(CWE-287), 원격 무인증·공개 익스플로잇 존재, 제조사 무응답. 12월 21일 06:16 회차에서 다룬 같은 제품 4건(CVE-2026-155980~155984)과는 **다른 CVE**다.\n\n"
  "**⑤ D-Link DAP-2310 1.00_o772 — CVE-2026-156216 (9.9)** — `/sbin/atp` `ExeShell`이 `exeshell` 인자를 검증 없이 실행해 **OS 명령 주입**(CWE-77, PR:L), 공개 익스플로잇 존재.\n\n"
  "**⑥ VulnCheck 계열 3건** — **HeadlessX 2.2.0 미만 CVE-2026-156301 (9.8)** — 기본 Docker Compose가 PostgreSQL(`postgres:postgres`)과 무암호 Redis를 모든 인터페이스에 노출해 원격 무인증으로 API 키·작업 결과를 읽거나 바꿀 수 있다(CWE-1392). **Floci 2.7.0 미만 CVE-2026-156316 (9.8)** — CodeBuild 에뮬레이션에서 `privilegedMode`로 특권 빌드 컨테이너를 띄워 **Docker 호스트 장악**. **CVE-2026-156317 (9.8)** — Lambda hot-reload가 `Code.S3Key`의 절대 호스트 경로를 `/var/task`에 마운트해 **호스트 파일 읽기·쓰기**(2.2.0 미만은 쓰기 가능).\n\n"
  "실제 악용·CISA KEV 등재는 확인되지 않았다."),
 pocDetail=(
  "확인된 것: NVD 등재(2026-12-21 09:50:28~09:50:55 UTC / 18:50 KST), VulDB·VulnCheck CNA, CVSS 3.1·4.0 — TOTOLINK CVE-2026-156196(10.0/9.3)·156211(10.0/9.3)·156212(10.0/9.3)·156197(9.9/8.6)·156232(9.8/8.9), Linksys CVE-2026-156218(9.9/8.6)·156219(9.1/8.5)·156238(9.6/8.6)·156239·156240·156241(각 9.1/8.5), Netis CVE-2026-156226(10.0/9.3), TRENDnet CVE-2026-156245(10.0/9.3), D-Link CVE-2026-156216(9.9/8.6), HeadlessX CVE-2026-156301(9.8/9.3), Floci CVE-2026-156316·156317(각 9.8/9.3), 각 NVD 설명의 '공개 익스플로잇 공개·사용 가능' 문구와 GitHub·Gist 공개 보고서 참조, 일부 제조사 무응답 문구, HeadlessX 수정 2.2.0·Floci 수정 2.7.0.\n"
  "확인되지 않은 것: 실제 악용 사례, CISA KEV 등재 여부, TOTOLINK·Linksys·Netis·TRENDnet·D-Link 수정 펌웨어, 국내 노출 대수."),
 action=(
  "① 자산 목록에서 TOTOLINK(A720R·X5000R·A7100RU·N600R·A3700R), Linksys(WRT320N·Velop LN1100), Netis NC63, TRENDnet TEW-921DAP, D-Link DAP-2310을 확인하고 제조사 펌웨어·보안 공지를 점검한다. "
  "② 수정 펌웨어가 없거나 지원 종료된 장비는 WAN 원격 관리·포트 포워딩·UPnP를 끄고 기본 비밀번호를 변경하며 교체를 검토한다. "
  "③ HeadlessX는 2.2.0 이상, Floci는 2.7.0 이상으로 올리고 PostgreSQL·Redis를 외부에 노출하지 않는다. "
  "④ 공개 PoC가 있으므로 비정상 설정 변경·모듈 추가·관리자 로그인과 내부 스캔 흔적을 점검한다."),
 links=[
  {"label":"NVD — CVE-2026-156196 (TOTOLINK A720R UploadCustomModule 인증 누락, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156196"},
  {"label":"NVD — CVE-2026-156211 (TOTOLINK X5000R cstecgi.cgi 인증 누락, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156211"},
  {"label":"NVD — CVE-2026-156238 (Linksys Velop LN1100 SmartConnect OS 명령 주입, CVSS 9.6)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156238"},
  {"label":"NVD — CVE-2026-156245 (TRENDnet TEW-921DAP /www/cgi/ssi 인증 누락, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156245"},
  {"label":"NVD — CVE-2026-156316 (Floci CodeBuild 에뮬레이션 권한 상승, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156316"},
 ],
)

# 3 Eclipse Ditto 8건
add(
 id="2026-12-21-eclipse-ditto-8-cve-3-9-12-3-8-17-policy-bypass-xss",
 category="vuln", severity="high",
 severityLabel="NVD 12/21 18:47~18:49 KST 등재 · Eclipse Ditto 3.9.0~3.9.11 / 3.8.16 이하 8건 · things 정책 캐시 교체로 Thing 장악(CVE-2026-151683, CVSS4 8.7) · Explorer UI 저장형 XSS로 운영자 자격증명 탈취(CVE-2026-151685, 8.4) · connectivity JS require() 샌드박스 우회(CVE-2026-155500, 8.2) · 권한 우회·정보 노출 3건(7.1) · 낮음 2건(2.3) · 수정 3.9.12·3.8.17 · GHSA 12/18 공개 · 실제 악용·KEV 확인 안 됨",
 pocStatus="poc",
 pocLabel="NVD 2026-12-21 09:47~09:49 UTC(18:47~18:49 KST) 등재 · Eclipse GitHub 권고 2026-12-18(GHSA-hx7x-932h-mq5h·GHSA-822q-9r9r-ppgj·GHSA-9vrp-8pg4-7wmm·GHSA-g29x-g22f-q87r·GHSA-mcj6-qw43-r7w3·GHSA-jq5h-3q3j-82mf·GHSA-f6pv-ffww-85hw·GHSA-wgxh-7f3w-wg72) · 정책 교체·XSS 권고문에 재현 절차·PoC 스크립트 공개 · 수정 3.9.12·3.8.17 · 실제 악용·CISA KEV 등재 확인 안 됨",
 title="[NVD·GHSA] Eclipse Ditto 8건(최대 CVSS4 8.7)…정책 우회·저장형 XSS, 3.9.12·3.8.17로 수정",
 summary=(
  "오픈소스 IoT 디지털 트윈 플랫폼 **Eclipse Ditto**의 취약점 **8건**이 12월 21일 18:47~18:49(한국시간) NVD에 한꺼번에 등재됐다. Eclipse 프로젝트가 12월 18일 GitHub 보안권고(GHSA)로 공개했고, 영향 버전은 **3.9.0~3.9.11과 3.8.16 이하**(항목별로 0.x~3.x 범위가 다름)이며 **3.9.12·3.8.17**에서 수정됐다.\n\n"
  "**① CVE-2026-151683 (CVSS 4.0 8.7 High, CWE-639) — 정책 캐시 교체로 Thing 장악** — things 서비스(`ThingEnforcerActor`)가 명령을 승인하기 전에 요청의 policyId를 캐시에 저장하는데, 이미 존재하는 Thing에 대한 `create` 명령이 409로 거부돼도 캐시가 남는다. **대상 Thing에 아무 권한도 없는 인증 사용자**가 자기 정책 ID를 담은 create 명령 한 번(빈 결과 409)으로 이후 그 Thing의 모든 명령을 자기 정책으로 승인받아 읽기·수정·정책 변경이 가능하고 원래 소유자를 차단할 수 있다. 기존 Thing을 잘못된 create로 덮어쓰면 그 Thing의 정책이 삭제되는 조건도 있다.\n\n"
  "**② CVE-2026-151685 (8.4 High, CWE-79) — Explorer UI 저장형 XSS** — Ditto Explorer UI가 선택한 Thing의 속성·피처 키와 디바이스 응답을 이스케이프 없이 `innerHTML`에 넣는다. Thing의 속성 하나만 쓸 수 있는 디바이스 주체가 악성 키를 저장하면, 운영자가 그 Thing을 선택하거나 메시지를 보낼 때 스크립트가 실행돼 UI에 입력한 자격증명(DevOps 자격증명 포함)을 탈취한다. 기본 Helm 차트·docker-compose에서 UI가 활성화되며 CSP도 설정되지 않는다.\n\n"
  "**③ CVE-2026-155500 (8.2 High, CWE-73) — connectivity JS `require()` 샌드박스 우회** — JavaScript payload 매핑 스크립트의 CommonJS `require()`가 샌드박스 모듈 경로 확인 전에 모듈을 로드한다. 연결 생성·테스트 권한(기본 DevOps 자격증명) 사용자가 `/etc/passwd`·`/proc/self/environ` 등 임의 파일을 읽거나 내부 서비스로 HTTP GET(SSRF)을 보낼 수 있다.\n\n"
  "**④ 그 외(High 3건, 7.1)** — **CVE-2026-155502**: Thing·Policy 일부에만 READ가 있는 사용자가 이벤트(수정 히스토리) 스트림으로 권한 없는 필드와 전체 Policy를 읽는다. **CVE-2026-152786**: 응답 필터링이 JSON 객체만 걸러 배열·스칼라에 권한 없는 값이 그대로 노출된다. **CVE-2026-152212**: things-search가 정렬(sort) 옵션에 필드별 READ 권한을 적용하지 않아 정렬 순서와 페이징 커서로 권한 없는 값을 유추할 수 있다.\n\n"
  "**⑤ 낮음(2건, 2.3)** — **CVE-2026-155137**(transitiveImports 3단계 이상에서 정책 변경 미반영), **CVE-2026-152757**(ETag 계산 차이로 정보 노출).\n\n"
  "**대응** — Ditto를 **3.9.12 또는 3.8.17 이상**으로 즉시 업그레이드한다. Explorer UI·connectivity·게이트웨이를 인터넷에 노출하지 말고, 기본 설정(모든 인증 사용자 정책 생성 가능·Explorer UI 활성)을 확인한다. 실제 악용·KEV 등재는 확인되지 않았다."),
 pocDetail=(
  "확인된 것: NVD 등재 시각(2026-12-21 09:47:12~09:49:43 UTC / 18:47~18:49 KST)과 CVSS·설명 — CVE-2026-151683(8.7, CWE-639, GHSA-hx7x-932h-mq5h, 3.2.0~3.8.16·3.9.0~3.9.11, 3.8.17·3.9.12 수정, PoC 스크립트 포함), CVE-2026-151685(8.4, CWE-79, GHSA-822q-9r9r-ppgj, 3.1.0~3.8.16·3.9.0~3.9.11), CVE-2026-155500(8.2, CWE-73, GHSA-9vrp-8pg4-7wmm, 2.2.0~3.8.16·3.9.0~3.9.11), CVE-2026-155502(7.1, CWE-204, GHSA-g29x-g22f-q87r), CVE-2026-152786(7.1, CWE-200, GHSA-mcj6-qw43-r7w3, 0.3.0-M2~), CVE-2026-152212(7.1, CWE-200, GHSA-jq5h-3q3j-82mf, 0.9.0~), CVE-2026-155137(2.3, CWE-613, GHSA-f6pv-ffww-85hw, 3.9.0~3.9.11), CVE-2026-152757(2.3, CWE-204, GHSA-wgxh-7f3w-wg72, 0.8.0~), GHSA 게시일 2026-12-18.\n"
  "확인되지 않은 것: 실제 악용 사례, CISA KEV 등재 여부, 국내 Ditto 도입 기관·노출 인스턴스."),
 action=(
  "① Eclipse Ditto 운영자는 3.9.12 또는 3.8.17 이상으로 즉시 업그레이드한다. "
  "② Explorer UI·connectivity·게이트웨이를 인터넷에 직접 노출하지 말고 신뢰망·VPN 뒤에 두며, 기본 설정의 정책 생성 권한과 DevOps 자격증명을 점검한다. "
  "③ 로그에서 409로 거부된 반복적인 Thing create 명령, 예상 밖 정책 변경·게이트웨이 자격증명 재사용 흔적을 확인하고 의심되면 DevOps 자격증명을 재발급한다."),
 links=[
  {"label":"GitHub Advisory — GHSA-hx7x-932h-mq5h (Eclipse Ditto 정책 캐시 교체, CVE-2026-151683, 8.7)","url":"https://github.com/eclipse-ditto/ditto/security/advisories/GHSA-hx7x-932h-mq5h"},
  {"label":"GitHub Advisory — GHSA-822q-9r9r-ppgj (Eclipse Ditto Explorer UI 저장형 XSS, CVE-2026-151685, 8.4)","url":"https://github.com/eclipse-ditto/ditto/security/advisories/GHSA-822q-9r9r-ppgj"},
  {"label":"NVD — CVE-2026-151683 (Eclipse Ditto things 정책 승인 오류, CVSS4 8.7)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-151683"},
  {"label":"NVD — CVE-2026-155500 (Eclipse Ditto connectivity require() 샌드박스 우회, CVSS4 8.2)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-155500"},
 ],
)

# 4 [보완] Samba 15건 (CVE-2026-125632·135113 9.8)
add(
 id="2026-12-21-samba-15-cve-2026-125632-135113-ad-dc-preauth-9-8-backfill",
 category="vuln", severity="high",
 severityLabel="[보완] Samba 보안 릴리스 2026-12-17(4.25.4·4.24.11·4.23.15, 15건) · 12/21 17:17 KST Cyber Security News 보도로 확인 · CVE-2026-125632 svcctl 무인증 힙 유출(CVSS 3.1 9.8) — NT 해시·DC 머신 암호·세션 키 탈취, DC 장악 가능 · CVE-2026-135113 AD DC LDAP 사전 인증 힙 오버플로(9.8) — 무인증 root 코드 실행 가능, 완화책 없음 · 그 외 8.8 5건·8.1 2건 포함 · 공개 익스플로잇·실제 악용 확인 안 됨",
 pocStatus="none",
 pocLabel="Samba 공식 보안 릴리스·권고 2026-12-17(4.25.4·4.24.11·4.23.15 및 4.25.3·4.24.10·4.23.14 패치, 15건) · CybersecurityNews 2026-12-21 17:17 KST 보도 · CVE-2026-125632·135113 CVSS 3.1 9.8(AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H) · NVD에는 CVE-2026-151236(talloc)만 12/18 등재, 125632·135113은 12/21 19시 기준 미등재 · 공개 익스플로잇·실제 악용 확인 안 됨",
 title="[보완] Samba 15건 취약점…AD DC 무인증 LDAP 힙 오버플로·svcctl 메모리 유출(CVSS 9.8), 4.25.4로 수정",
 summary=(
  "Samba 팀이 **12월 17일** 보안 릴리스 **4.25.4·4.24.11·4.23.15**(4.25.3·4.24.10·4.23.14용 패치 포함)로 **15개 CVE**를 수정했다. 12월 21일 17:17(한국시간) Cyber Security News가 이를 정리 보도하면서 다시 확인된 건으로, 12/17~18 회차에서 대시보드에 수록하지 못한 부분을 보완한다.\n\n"
  "**① CVE-2026-125632 (CVSS 3.1 9.8) — svcctl RPC 무인증 힙 메모리 유출** — Samba의 서비스 제어 RPC(svcctl) `QueryServiceStatusEx`가 클라이언트가 고른 응답 버퍼 크기(최대 8 KiB)만큼 내부 버퍼(36바이트) 뒤의 **프로세스 메모리**를 돌려준다. `restrict anonymous` 기본값(0)·1에서 익명 SMB 세션으로 IPC$→svcctl 파이프→기본 서비스(Spooler·NETLOGON·RemoteRegistry·WINS) 조회가 가능하고, 4.16.0부터 root로 도는 `rpcd_classic`이 여러 클라이언트를 함께 처리해 **다른 사용자의 NT 해시·도메인 컨트롤러 머신 암호·SMB 세션 키·ASLR 우회 주소**까지 노출된다. 신고자들은 **기본 설정에서 AD DC의 Administrator 해시 탈취와 DC 머신 암호를 통한 전 도메인 해시 복제(krbtgt 포함)** 를 시연했다. 3.4.0 이후 모든 버전이 영향이며, 완화책은 `restrict anonymous = 2` 또는 SMB 포트(139·445) 접근 제한이다(4.16.0 이상에서는 svcctl 비활성화 불가). 패치 전에 탈취된 해시·머신 암호는 계속 유효하므로 의심되면 계정 암호·DC 머신 암호·krbtgt(두 번)를 변경해야 한다.\n\n"
  "**② CVE-2026-135113 (CVSS 3.1 9.8) — AD DC LDAP 사전 인증 힙 오버플로** — Samba AD DC의 LDAP 서버가 BER 길이(최대 4바이트, 약 4GB)를 읽고 수신 버퍼를 그 크기로 키우는데, talloc 2.6.0 미만에서 크기가 32비트로 잘려 버퍼가 줄어든 뒤 **인증 없이** 보낸 데이터가 버퍼 뒤에 쓰인다. root로 실행되는 LDAP 프로세스의 크래시, 나아가 **root 권한 코드 실행**이 가능하다. 기본 설정의 AD DC가 영향이고 LDAP·LDAPS·Global Catalog 포트 모두 해당된다(32비트 시스템·비 AD DC는 영향 없음). **완화책은 없으며** 4.0.0 이후 모든 버전이 대상이다.\n\n"
  "**③ 그 외** — CVE-2026-135115(8.8, 로컬 RPC 권한 상승), CVE-2026-125636(8.8, AD DC 계정 설정 불일치 → 도메인 장악), CVE-2026-135112·142144(8.8, AD DC LDAP), CVE-2026-142147(8.8, Heimdal Kerberos), CVE-2026-151236(8.1, talloc 메모리 할당 — NVD에 12/18 등재), CVE-2026-142149(8.1), CVE-2026-142145·120375·154253(7.5), CVE-2026-154254(7.1), CVE-2026-154252(6.4), CVE-2026-142146(5.9).\n\n"
  "**대응** — Samba를 **4.25.4·4.24.11·4.23.15 이상**으로 올리거나 해당 패치를 적용한다. 배포판·NAS(TrueNAS 등)는 벤더 패치를 받는다. `restrict anonymous = 2`, SMB·LDAP 포트 노출 제한을 병행하고, 패치 전 침해 여부(SMB·LDAP 접속 로그)와 비밀번호 교체를 점검한다. 보도 기준 실제 악용·공개 익스플로잇은 확인되지 않았다."),
 pocDetail=(
  "확인된 것: Samba 보안 릴리스 페이지·권고(2026-12-17, 15건, 4.25.4·4.24.11·4.23.15, 패치 for 4.25.3·4.24.10·4.23.14) — CVE-2026-125632(3.4.0 이후, 9.8, svcctl QueryServiceStatusEx 무인증 힙 유출, 완화 restrict anonymous=2·SMB 포트 제한, 이용자 Milad Nasr 등), CVE-2026-135113(4.0.0 이후, 9.8, AD DC LDAP BER 길이 사전 인증 힙 오버플로, 완화 없음, 32비트·비 AD DC 미영향), CVE-2026-135115·125636·135112·142144·142147(각 8.8)·151236(8.1)·142149(8.1)·142145·120375·154253(7.5)·154254(7.1)·154252(6.4)·142146(5.9), CybersecurityNews 보도(2026-12-21 08:17 UTC / 17:17 KST), NVD CVE-2026-151236 등재(2026-12-18 06:17 UTC, Awaiting Analysis).\n"
  "확인되지 않은 것: 공개 PoC·익스플로잇 코드, 실제 악용 사례, 국내 Samba AD DC·NAS 노출 현황, CVE-2026-125632·135113의 NVD 등재(19시 기준 미등재)."),
 action=(
  "① Samba를 쓰는 파일 서버·AD DC·NAS(TrueNAS 등)의 버전을 확인하고 4.25.4·4.24.11·4.23.15 이상 또는 배포판 보안 패치를 적용한다. "
  "② AD DC는 특히 우선 적용하고, 적용 전에는 `restrict anonymous = 2` 설정과 SMB(139·445)·LDAP·LDAPS·GC 포트의 외부·내부 접근 제한으로 노출을 줄인다. "
  "③ 침해 의심 시 SMB·LDAP 접속 로그(비정상 svcctl 조회·대용량 LDAP PDU)를 확인하고, 계정 암호·DC 머신 계정 암호·krbtgt(두 번)를 변경한다."),
 links=[
  {"label":"Samba — Security Updates (2026-12-17 보안 릴리스)","url":"https://www.samba.org/samba/history/security.html"},
  {"label":"Samba 권고 — CVE-2026-125632 (svcctl 무인증 힙 유출, CVSS 9.8)","url":"https://www.samba.org/samba/security/CVE-2026-125632.html"},
  {"label":"Samba 권고 — CVE-2026-135113 (AD DC LDAP 사전 인증 힙 오버플로, CVSS 9.8)","url":"https://www.samba.org/samba/security/CVE-2026-135113.html"},
  {"label":"Cyber Security News — Samba Discloses 15 Vulnerabilities Enabling Domain Takeover, RCE and Credential Theft(2026-12-21)","url":"https://cybersecuritynews.com/samba-discloses-vulnerabilities/"},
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

print("wrote", OUT, len(items), "items; new:", len(new), "; index head:", idx[:3])
