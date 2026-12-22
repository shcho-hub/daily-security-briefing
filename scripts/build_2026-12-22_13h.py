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

# 21 [NVD] VulDB 10:18 KST 배치 — TRENDnet 3건(10.0) + TOTOLINK A3700R CVE-2026-156586(9.9)
add(
 id="2026-12-22-vuldb-trendnet-tv-ip121w-tew-751dr-tv-ip751wic-totolink-a3700r-cve-2026-156586-156587-156588-156589-public-poc",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 10:18 KST VulDB CNA 배치 · TRENDnet TV-IP121W 하드코딩 자격증명(CVE-2026-156587, 10.0)·TEW-751DR UPnP 명령 주입(156588, 10.0)·TV-IP751WIC 스택 버퍼 오버플로(156589, 10.0) · TOTOLINK A3700R setWiFiScheduleCfg 스택 오버플로(156586, 9.9) · 4건 모두 공개 PoC, 수정 펌웨어 없음",
 pocStatus="poc",
 pocLabel="NVD 2026-12-22 01:18 UTC(10:18 KST) VulDB CNA 배치 · CVSS 3.1 10.0/10.0/10.0/9.9 (CVSS4 9.3/9.3/9.3/8.6) · 공개 PoC GitHub Zimo-666/cves 3건·hackmd.io 1건·VulDB 462548~462551 · GHSA-qph5-q93w-v72p·GHSA-p6m2-7xc3-gq7c·GHSA-2c6p-frv6-55xv·GHSA-v44c-4qpr-wxf3 · NVD '공개 익스플로잇 사용 가능'",
 title="[NVD] VulDB 크리티컬 4건…TRENDnet 3종 CVSS 10.0·TOTOLINK A3700R 추가 1건, 공개 PoC",
 summary=(
  "12월 22일 10:18(한국시간) NVD에 **VulDB**를 CNA로 하는 **CVSS 3.1 9.9~10.0 크리티컬 4건**이 공개 PoC와 함께 등재됐다. TRENDnet 공유기·IP카메라 3건과, 10:20 회차에 3건을 수록한 TOTOLINK A3700R의 추가 CVE 1건이다.\n\n"
  "**① CVE-2026-156587 (CVSS 3.1 10.0, CVSS4 9.3) — TRENDnet TV-IP121W(펌웨어 1.1.1 Build 36) 하드코딩 자격증명(CWE-259·798)** — 제조사가 심어 둔 자격증명으로 인증 없이 원격 접근할 수 있다. GitHub `Zimo-666/cves`에 상세 PoC가 공개됐다(VulDB 462549).\n\n"
  "**② CVE-2026-156588 (10.0, 9.3) — TRENDnet TEW-751DR(1.03B03) UPnP 명령 주입(CWE-77·78)** — `/htdocs/cgibin`의 `genacgi_main`에서 `service` 인자를 조작하면 OS 명령을 실행할 수 있다. 공개 PoC는 GitHub `Zimo-666/cves/trendnet-tew-751dr`(VulDB 462550).\n\n"
  "**③ CVE-2026-156589 (10.0, 9.3) — TRENDnet TV-IP751WIC(1.03.03) 스택 버퍼 오버플로(CWE-121)** — `/bin/lanconfig`의 `landap_authentication`에서 인증 값(Base64)이 버퍼를 넘친다. 공개 PoC는 GitHub `Zimo-666/cves/trendnet-tv-751wic`(VulDB 462551).\n\n"
  "**④ CVE-2026-156586 (9.9, 8.6) — TOTOLINK A3700R(9.1.2u.6322_20220609) 스택 버퍼 오버플로** — `/www/cgi-bin/cstecgi.cgi`의 `setWiFiScheduleCfg`에서 조작된 입력으로 오버플로가 발생한다. 원격 악용이 가능하지만 인증(PR:L)이 필요하며, hackmd.io에 공개 분석이 있다(VulDB 462548). 같은 모델의 CVE-2026-156581·156583·156584와는 별개 CVE다.\n\n"
  "같은 배치에는 openEQUELLA 2건(8.7·5.1), SGLang 2건(5.5) 등 하위 등급도 섞여 있다. **실무 판단** — 네 건 모두 수명이 오래된 공유기·IP카메라 펌웨어이며 제조사 수정 펌웨어는 제시되지 않았다. 인터넷에 직접 노출된 관리 화면·UPnP·포트포워딩을 차단하고 노후 장비 교체를 검토해야 한다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 01:18 UTC(10:18 KST) VulDB CNA 배치, CVE-2026-156587(TRENDnet TV-IP121W 1.1.1 Build 36, 하드코딩 자격증명, CVSS 3.1 10.0·CVSS4 9.3, PoC GitHub Zimo-666/cves/trendnet-tv-ip121w/01-hardcoded-maker-account, VulDB 462549)·CVE-2026-156588(TRENDnet TEW-751DR 1.03B03, /htdocs/cgibin genacgi_main UPnP 이벤트 핸들러 service 인자 OS 명령 주입, 10.0·9.3, PoC GitHub Zimo-666/cves/trendnet-tew-751dr/01-upnp-gena-cgi-command-injection, VulDB 462550)·CVE-2026-156589(TRENDnet TV-IP751WIC 1.03.03, /bin/lanconfig landap_authentication 스택 버퍼 오버플로, 10.0·9.3, PoC GitHub Zimo-666/cves/trendnet-tv-751wic/01-landap-auth-base64-stack-overflow, VulDB 462551)·CVE-2026-156586(TOTOLINK A3700R 9.1.2u.6322_20220609, cstecgi.cgi setWiFiScheduleCfg 스택 버퍼 오버플로, 9.9·8.6, PR:L, PoC hackmd.io/3GCsP6nHSgq6LoB66epw8w, VulDB 462548), GHSA-qph5-q93w-v72p·GHSA-p6m2-7xc3-gq7c·GHSA-2c6p-frv6-55xv·GHSA-v44c-4qpr-wxf3, 같은 배치 openEQUELLA(8.7·5.1)·SGLang(5.5) 등.\n"
  "확인되지 않은 것: 제조사 수정 펌웨어·권고, 실제 악용 사례, CISA KEV 등재, 국내 노출 대수."
 ),
 action=(
  "① TRENDnet TV-IP121W·TEW-751DR·TV-IP751WIC와 TOTOLINK A3700R은 인터넷에서 관리 화면·UPnP를 노출하지 말고(포트포워딩·원격관리 차단) 기본 비밀번호와 펌웨어를 점검한다. "
  "② 제조사 패치가 없으므로 교체가 가능하면 교체하고, 불가하면 신뢰된 망 안으로 격리한다. "
  "③ 비정상 아웃바운드 연결과 관리자 로그인·설정 변경 기록(cstecgi.cgi·infostat.cgi·lanconfig 요청)을 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-156587 (TRENDnet TV-IP121W 하드코딩 자격증명, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156587"},
  {"label":"NVD — CVE-2026-156588 (TRENDnet TEW-751DR UPnP 명령 주입, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156588"},
  {"label":"NVD — CVE-2026-156589 (TRENDnet TV-IP751WIC 스택 버퍼 오버플로, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156589"},
  {"label":"NVD — CVE-2026-156586 (TOTOLINK A3700R setWiFiScheduleCfg 스택 버퍼 오버플로, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156586"},
  {"label":"GitHub — Zimo-666/cves: TRENDnet TV-IP121W 하드코딩 자격증명 PoC","url":"https://github.com/Zimo-666/cves/tree/main/trendnet-tv-ip121w"},
  {"label":"GitHub — Zimo-666/cves: TRENDnet TEW-751DR UPnP 명령 주입 PoC","url":"https://github.com/Zimo-666/cves/tree/main/trendnet-tew-751dr"},
  {"label":"GitHub — Zimo-666/cves: TRENDnet TV-IP751WIC 스택 버퍼 오버플로 PoC","url":"https://github.com/Zimo-666/cves/tree/main/trendnet-tv-ip751wic"},
  {"label":"hackmd.io — CVE-2026-156586 (TOTOLINK A3700R) 공개 분석","url":"https://hackmd.io/3GCsP6nHSgq6LoB66epw8w"},
  {"label":"GitHub Security Advisory — GHSA-qph5-q93w-v72p (TV-IP121W)","url":"https://github.com/advisories/GHSA-qph5-q93w-v72p"},
 ],
)

# 22 [NVD] VulDB 11:19 KST 배치 — D-Link DIR-868L(10.0) + DCS-1100/DCS-1130L(9.9)
add(
 id="2026-12-22-vuldb-dlink-dir-868l-dcs-1100-dcs-1130l-cve-2026-156590-156591-public-poc",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 11:19 KST VulDB CNA 배치 · D-Link DIR-868L DS-Lite DHCPv6 AFTR 설정 명령 주입(CVE-2026-156590, 10.0) · D-Link DCS-1100·DCS-1130L 웹 인터페이스 infMain.sh QUERY_STRING 명령 주입(CVE-2026-156591, 9.9) · 2건 모두 공개 PoC, 수정 펌웨어 없음",
 pocStatus="poc",
 pocLabel="NVD 2026-12-22 02:19 UTC(11:19 KST) VulDB CNA 배치 · CVSS 3.1 10.0/9.9 (CVSS4 9.3/8.6) · 공개 PoC GitHub Zimo-666/cves 2건·VulDB 462552·462553 · GHSA-xwq5-m9fx-rg62·GHSA-63v4-5pv3-5jr4 · NVD '공개 익스플로잇 사용 가능'",
 title="[NVD] D-Link 크리티컬 2건(CVSS 10.0·9.9)…DIR-868L DHCPv6 설정 명령 주입·DCS-1100 웹 CGI 명령 주입, 공개 PoC",
 summary=(
  "12월 22일 11:19(한국시간) NVD에 **D-Link** 제품의 **CVSS 3.1 10.0·9.9 크리티컬 2건**이 공개 PoC와 함께 등재됐다(VulDB CNA).\n\n"
  "**① CVE-2026-156590 (CVSS 3.1 10.0, CVSS4 9.3) — D-Link DIR-868L(2.03B01·2.05B02) OS 명령 주입(CWE-77·78)** — `IPV4.DSLITE.php`의 **DS-Lite DHCPv6 AFTR 설정 스크립트** 처리에서 조작된 입력이 OS 명령으로 이어진다. 인증 없이 원격에서 악용할 수 있으며 GitHub `Zimo-666/cves/d-link-dir-868l`에 상세 PoC가 있다(VulDB 462552).\n\n"
  "**② CVE-2026-156591 (9.9, 8.6) — D-Link DCS-1100·DCS-1130L(1.08.8707) OS 명령 주입** — 웹 인터페이스 `/var/www/infMain.sh`의 `doIt` 함수가 `QUERY_STRING`을 그대로 셸(`eval`)로 넘긴다. 원격에서 인증(PR:L) 후 악용할 수 있으며 GitHub `Zimo-666/cves/d-link-dcs-1100`에 공개 PoC가 있다(VulDB 462553).\n\n"
  "두 건 모두 NVD가 '공개 익스플로잇이 공개돼 사용될 수 있다'고 적고 있으며, 같은 배치에는 SGLang 관련 하위 등급 2건(5.5)도 포함됐다. 이날 오전 VulDB 배치로만 구형 공유기·IP카메라 공개 PoC 크리티컬이 TRENDnet 3·TOTOLINK 1·D-Link 2로 총 6건 나왔다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 02:19 UTC(11:19 KST) VulDB CNA 배치, CVE-2026-156590(D-Link DIR-868L 2.03B01·2.05B02, IPV4.DSLITE.php DS-Lite DHCPv6 AFTR 설정 스크립트 OS 명령 주입, CVSS 3.1 10.0·CVSS4 9.3, PoC GitHub Zimo-666/cves/d-link-dir-868l/01-dhcpv6-aftr-name-command-injection, VulDB 462552)·CVE-2026-156591(D-Link DCS-1100·DCS-1130L 1.08.8707, /var/www/infMain.sh doIt QUERY_STRING OS 명령 주입, 9.9·8.6, PR:L, PoC GitHub Zimo-666/cves/d-link-dcs-1100/01-shell-cgi-eval-command-injection, VulDB 462553), GHSA-xwq5-m9fx-rg62·GHSA-63v4-5pv3-5jr4, 같은 배치 SGLang 2건(5.5).\n"
  "확인되지 않은 것: 제조사 수정 펌웨어·권고, 실제 악용 사례, CISA KEV 등재, 국내 노출 대수."
 ),
 action=(
  "① D-Link DIR-868L·DCS-1100·DCS-1130L은 인터넷에서 관리 화면을 노출하지 말고(포트포워딩·원격관리 차단) 기본 비밀번호와 펌웨어를 점검한다. "
  "② 제조사 패치가 없으므로 교체가 가능하면 교체하고, 불가하면 신뢰된 망 안으로 격리한다. "
  "③ 비정상 아웃바운드 연결과 관리자 로그인·DS-Lite 설정 변경 기록을 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-156590 (D-Link DIR-868L OS 명령 주입, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156590"},
  {"label":"NVD — CVE-2026-156591 (D-Link DCS-1100·DCS-1130L OS 명령 주입, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156591"},
  {"label":"GitHub — Zimo-666/cves: D-Link DIR-868L DHCPv6 AFTR 명령 주입 PoC","url":"https://github.com/Zimo-666/cves/tree/main/d-link-dir-868l"},
  {"label":"GitHub — Zimo-666/cves: D-Link DCS-1100 명령 주입 PoC","url":"https://github.com/Zimo-666/cves/tree/main/d-link-dcs-1100"},
  {"label":"GitHub Security Advisory — GHSA-xwq5-m9fx-rg62 (DIR-868L)","url":"https://github.com/advisories/GHSA-xwq5-m9fx-rg62"},
  {"label":"GitHub Security Advisory — GHSA-63v4-5pv3-5jr4 (DCS-1100·DCS-1130L)","url":"https://github.com/advisories/GHSA-63v4-5pv3-5jr4"},
 ],
)

# 23 [NVD] VulnCheck·TW-CERT 12:18 KST 배치 — Redis-commander, OpenSign, ZONE Wallet 2건
add(
 id="2026-12-22-vulncheck-twcert-redis-commander-opensign-zone-wallet-cve-2026-157031-157032-157037-157039",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 12:18 KST VulnCheck·TW-CERT CNA 배치 · Redis-commander SSO 전용 설정 시 무인증(CVE-2026-157031, 9.8) · OpenSign 4자리 OTP 무차별 대입 계정 탈취(157032, 9.1) · ZONE Wallet 앱 권한 누락(157037)·취약 자격증명(157039) 각 9.8 · 공개 PoC 없음",
 pocStatus="none",
 pocLabel="NVD 2026-12-22 03:18 UTC(12:18 KST) VulnCheck·TW-CERT CNA 배치 · CVSS 3.1 9.8/9.1/9.8/9.8 (CVSS4 9.3) · GitHub GHSA-59pm-w6r9-r9qm·GHSA-f235-hq54-7mpj·GHSA-wqpg-6h94-349g·GHSA-hqx4-2x4m-7vj5 (12/22 03:31 UTC) · 공개 PoC·실제 악용·KEV 등재 확인 안 됨",
 title="[NVD] VulnCheck·TW-CERT 크리티컬 4건…Redis-commander 무인증(9.8)·OpenSign OTP 무차별(9.1)·ZONE Wallet 2건(9.8)",
 summary=(
  "12월 22일 12:18(한국시간) NVD에 **VulnCheck**와 대만 **TW-CERT**를 CNA로 하는 **CVSS 3.1 9.1~9.8 크리티컬 4건**이 등재됐다. 아직 공개 PoC와 실제 악용은 확인되지 않았다.\n\n"
  "**① CVE-2026-157031 (CVSS 3.1 9.8, CVSS4 9.3) — Redis-commander 0.7.0 이상 1.0.2 미만 무인증(CWE-306)** — **SSO JWT 로그인만 설정하고 정적 HTTP Basic 자격증명이 없으면** `createApp()`이 인증을 비활성화한다. 공격자는 API v3와 레거시 경로를 직접 호출하거나 `/api/v3/auth/sso`, 빈 자격증명 로그인으로 세션 토큰을 얻어 **Redis 키를 읽고·수정·삭제하고 명령을 실행**할 수 있다. 수정 버전은 **1.0.2**(GHSA-ffqj-cp2f-gx9w).\n\n"
  "**② CVE-2026-157032 (9.1, 9.3) — OpenSign 3.3.1 미만 OTP 무차별 대입(CWE-307)** — `AuthLoginAsMail` 클라우드 함수에 시도 횟수 제한이 없다. **피해자 이메일 주소만 알면** `SendOTPMailV1`로 OTP를 보내게 한 뒤 **4자리 코드를 무차별 대입**해 관리자를 포함한 계정을 탈취할 수 있다. 수정 버전은 **3.3.1**(이슈 #2271).\n\n"
  "**③ CVE-2026-157037 (9.8, 9.3) — ZONE Wallet 앱 권한 누락(CWE-862)** — 인증 없이 신원 자격증명을 위조해 의도되지 않은 기능을 호출, **계정 연결 정보를 바꿔 계정을 탈취**할 수 있다.\n\n"
  "**④ CVE-2026-157039 (9.8, 9.3) — ZONE Wallet 앱 취약 자격증명(CWE-1391)** — 사용자 신원 자격증명을 위조해 **생체인증 검증 데이터를 교체**하고 유효한 액세스 토큰을 얻어 계정을 탈취할 수 있다. TW-CERT가 함께 공개한 같은 앱 취약점은 5건(9.8 2건 외 8.7·7.3·5.1)이다.\n\n"
  "**실무 판단** — Redis-commander(Redis 관리 UI)와 OpenSign(전자서명)은 자체 호스팅이 가능해 인터넷에 노출된 인스턴스가 있다면 우선 점검 대상이다. Redis-commander는 SSO 전용 배포에서 인증이 꺼지는 조건이므로 버전과 설정을 함께 확인해야 한다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 03:18 UTC(12:18 KST) VulnCheck·TW-CERT CNA 배치, CVE-2026-157031(Redis-commander 0.7.0~1.0.2 미만, createApp() 인증 비활성화, CVSS 3.1 9.8·CVSS4 9.3, 수정 1.0.2 커밋 4c6b2c79, GHSA-59pm-w6r9-r9qm·GHSA-ffqj-cp2f-gx9w)·CVE-2026-157032(OpenSign 3.3.1 미만 AuthLoginAsMail·SendOTPMailV1 4자리 OTP 무차별 대입, 9.1·9.3, 수정 3.3.1, 이슈 #2271, GHSA-f235-hq54-7mpj)·CVE-2026-157037(ZONE Wallet 앱 Missing Authorization, 9.8·9.3, TW-CERT, GHSA-wqpg-6h94-349g)·CVE-2026-157039(ZONE Wallet 앱 Use of Weak Credentials, 9.8·9.3, TW-CERT, GHSA-hqx4-2x4m-7vj5), 같은 ZONE Wallet 배치 CVE-2026-157036(8.7)·157038(7.3)·157035(5.1), GHSA 4건 12/22 03:31 UTC 등재.\n"
  "확인되지 않은 것: 공개 PoC·익스플로잇 코드, 실제 악용 사례, CISA KEV 등재, 국내 도입·노출 기관."
 ),
 action=(
  "① Redis-commander는 1.0.2 이상으로 올리고, 패치 전에는 SSO 전용 배포에서 HTTP Basic 자격증명·접근 제한(로컬 바인딩·방화벽)이 적용돼 있는지 확인한다. "
  "② OpenSign은 3.3.1 이상으로 올리고 OTP 시도 횟수 제한·알림과 관리자 계정의 최근 로그인 기록을 점검한다. "
  "③ ZONE Wallet 앱 이용자는 계정의 기기 등록·생체인증 정보를 재확인하고, 개발사는 TW-CERT 권고를 확인해 조치한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-157031 (Redis-commander 무인증, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-157031"},
  {"label":"NVD — CVE-2026-157032 (OpenSign OTP 무차별 대입, CVSS 9.1)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-157032"},
  {"label":"NVD — CVE-2026-157037 (ZONE Wallet 앱 권한 누락, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-157037"},
  {"label":"NVD — CVE-2026-157039 (ZONE Wallet 앱 취약 자격증명, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-157039"},
  {"label":"VulnCheck — Redis-commander 0.7.0 before 1.0.2 Missing Authentication via SSO-only Configuration","url":"https://www.vulncheck.com/advisories/redis-commander-0.7.0-before-1.0.2-missing-authentication-via-sso-only-configuration"},
  {"label":"VulnCheck — OpenSign before 3.3.1 Account Takeover via Brute-Forceable OTP in AuthLoginAsMail","url":"https://www.vulncheck.com/advisories/opensign-before-3.3.1-account-takeover-via-brute-forceable-otp-in-authloginasmail"},
  {"label":"TW-CERT — ZONE Wallet App 보안 권고 (2026-12-22)","url":"https://www.twcert.org.tw/en/cp-139-11610-6f174-2.html"},
 ],
)

# 24 Apple iOS 27.3.1 MobileBackup 제로데이 CVE-2026-145459
add(
 id="2026-12-22-apple-ios-27-3-1-ipados-macos-cve-2026-145459-mobilebackup-zero-day",
 category="vuln", severity="high",
 severityLabel="Apple 12/21 보안 릴리스 노트 · iOS·iPadOS 27.3.1에서 MobileBackup CVE-2026-145459(CVSS 7.0) 수정 · Apple 'iOS 27.3 이전 버전에서 특정 표적에 대한 극도로 정교한 공격에 악용됐을 수 있다' · 조작된 SQLite DB 처리 시 임의 코드 실행 · 신고 OpenAI Maddie Stone·시티즌랩 Bill Marczak · WebKit 145443(6.5)·boringssl 114015(8.1) 동시 패치",
 pocStatus="exploited",
 pocLabel="Apple 보안 릴리스 노트 'About the security content of iOS 27.3.1 and iPadOS 27.3.1'(2026-12-21, support.apple.com/en-us/150281) · MobileBackup CVE-2026-145459 '악용됐을 수 있다는 보고 인지' · The Hacker News 2026-12-22 02:39 UTC(11:39 KST) 보도 · CVSS 7.0/6.5/8.1 · 공개 PoC 없음",
 title="[Apple] iOS 27.3.1 긴급 패치…MobileBackup 제로데이(CVE-2026-145459) '극도로 정교한 표적 공격에 악용됐을 수 있다'",
 summary=(
  "Apple이 12월 21일(현지시간) **iOS·iPadOS 27.3.1** 등을 공개하며 **MobileBackup 제로데이 CVE-2026-145459**(CVSS 7.0)를 포함한 취약점 3건을 수정했다. Apple은 이 취약점이 **'iOS 27.3 이전 버전에서 특정 표적 개인을 겨냥한 극도로 정교한 공격에 악용됐을 수 있다'**고 밝혔다(더 해커뉴스 12/22 11:39 KST).\n\n"
  "**① CVE-2026-145459 — MobileBackup(CVSS 7.0)** — 조작된 **SQLite 데이터베이스**를 처리할 때 임의 코드 실행으로 이어질 수 있다. 백업 시 SQLite DB를 처리하는 폴더를 제한해 수정했다. 발견·신고자는 **OpenAI의 Maddie Stone**과 **토론토대 시티즌랩의 Bill Marczak**이며, 시티즌랩이 관여한 점에서 상용 스파이웨어 표적 공격 가능성이 제기된다.\n\n"
  "**② CVE-2026-145443 — WebKit(CVSS 6.5)** — 웹사이트가 **프라이빗 릴레이(Private Relay)가 켜져 있어도 사용자 IP 주소를 알아낼 수 있다**. 지난주 iOS 27.3에서 재발한 결함을 고쳤다(WebKit Bugzilla 336615).\n\n"
  "**③ CVE-2026-114015 — boringssl(CVSS 8.1)** — 네트워크상 특권 위치의 공격자가 인증서 검증 오류를 이용해 트래픽을 가로챌 수 있다.\n\n"
  "**영향 범위** — iPhone 11 이상, iPad Pro 12.9인치 4세대·11인치 2세대 이상, iPad Air 4세대 이상, iPad 9세대 이상, iPad mini 6세대 이상이 대상이다. iOS·iPadOS 27.3.1과 함께 iPadOS 26.7.5, iOS·iPadOS 18.7.13, iPadOS 17.7.12, macOS Golden Gate 27.3.1·Tahoe 26.7.5·Sequoia 15.8.5·Sonoma 14.8.10, watchOS·tvOS·visionOS 27.3.1, Safari 27.3.1 등에도 패치가 나왔다."
 ),
 pocDetail=(
  "확인된 것: Apple 보안 릴리스 노트 'About the security content of iOS 27.3.1 and iPadOS 27.3.1'(2026-12-21) — CVE-2026-145459 MobileBackup(조작된 SQLite DB 처리 시 임의 코드 실행, iOS 27.3 이전 버전에서 '극도로 정교한 공격'에 악용됐을 수 있다는 보고 인지, 백업 시 SQLite DB 처리 폴더 제한으로 수정, Maddie Stone(OpenAI)·Bill Marczak(시티즌랩)), CVE-2026-145443 WebKit(Private Relay 켠 상태에서 IP 노출, WebKit Bugzilla 336615), CVE-2026-114015 boringssl(특권 네트워크 위치 공격자의 트래픽 가로채기). The Hacker News 2026-12-22 02:39 UTC(11:39 KST) 보도(CVSS 7.0/6.5/8.1), iPadOS 26.7.5·iOS 18.7.13·iPadOS 17.7.12·macOS 27.3.1·26.7.5·15.8.5·14.8.10·watchOS/tvOS/visionOS 27.3.1·Safari 27.3.1 동시 배포.\n"
  "확인되지 않은 것: 실제 공격 표적·스파이웨어 이름, CVE-2026-145459의 공개 PoC, 국내 피해."
 ),
 action=(
  "① iPhone·iPad는 설정 > 일반 > 소프트웨어 업데이트에서 iOS·iPadOS 27.3.1(구기기는 18.7.13·iPadOS 17.7.12·iPadOS 26.7.5)로 즉시 업데이트한다. "
  "② Mac은 macOS Golden Gate 27.3.1·Tahoe 26.7.5·Sequoia 15.8.5·Sonoma 14.8.10, 그 밖에 watchOS·tvOS·visionOS·Safari 27.3.1도 함께 적용한다. "
  "③ 자동 업데이트를 켜 둔다. 시티즌랩·OpenAI가 관여한 제로데이로, 특정 표적(기자·활동가·정치인 등)은 즉시 적용이 중요하다."
 ),
 links=[
  {"label":"Apple — About the security content of iOS 27.3.1 and iPadOS 27.3.1 (2026-12-21)","url":"https://support.apple.com/en-us/150281"},
  {"label":"The Hacker News — Apple Patches iPhone Zero-Day Vulnerability Suspected of Exploitation in Targeted Attacks (2026-12-22)","url":"https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html"},
  {"label":"NVD — CVE-2026-145459","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-145459"},
 ],
)

# 25 ClickDimensions (Click) platform offline — app secrets abuse across 18 tenants
add(
 id="2026-12-22-clickdimensions-click-platform-offline-app-secrets-abuse-18-tenants-huntress",
 category="global", severity="high",
 severityLabel="더 해커뉴스 12/22 11:26 KST · 마케팅 자동화 Click(옛 ClickDimensions) 플랫폼 임시 오프라인 · Huntress, Microsoft 365·Google Workspace 테넌트 18곳에서 고객 앱 시크릿 '비인가 악용' 관측 · Dataverse·Azure Resource Manager·Graph 토큰 획득, 한 테넌트 앱소유자 계정 탈취 후 앱 3개에 시크릿 6개 추가 · Click 'Entra ID 앱 시크릿 제거, 대체 시크릿 입력 보류'",
 pocStatus="exploited",
 pocLabel="The Hacker News 2026-12-22 02:26 UTC(11:26 KST) · Huntress Labs 관측·X 게시(12/22) · Click 상태페이지 status.clickdimensions.com·고객 알림 · IoC IP 38.179.74.0/24·149.126.93.0/24·154.64.155.0/24, User-Agent Python-urllib/3.12·python-requests/2.34.2 · 실제 악용 진행 중",
 title="ClickDimensions(Click) 플랫폼 오프라인…고객 앱 시크릿 악용, Huntress가 18개 테넌트에서 관측",
 summary=(
  "마케팅 자동화 플랫폼 **Click(옛 ClickDimensions)** 이 고객 애플리케이션 시크릿의 '비인가 악용' 신고를 받고 **플랫폼을 임시 오프라인**으로 전환했다(더 해커뉴스 12/22 11:26 KST).\n\n"
  "**무슨 일** — Huntress는 자사 관리형 고객 중 **Microsoft 365 또는 Google Workspace 테넌트 18곳**에서 ClickDimensions 고객사 앱 시크릿이 악용되는 패턴을 관측했다. 공격자는 시크릿으로 **서비스 주체(Service Principal)로 인증**해 **Dataverse·Azure Resource Manager·Microsoft Graph** 토큰을 획득했다. 한 테넌트에서는 **앱 소유자의 비밀번호 전용 계정을 탈취**하고 3개 앱에 **새 시크릿 6개**를 추가하기도 했다. Huntress는 탐지된 테넌트의 시크릿을 대신 폐기했다.\n\n"
  "**Click 조치** — 온라인 고객은 **Microsoft Entra ID의 Click 앱 등록에서 클라이언트 시크릿을 제거**하고 별도 안내가 있을 때까지 새 시크릿을 넣지 말 것. 온프레미스 고객은 서비스 계정 비밀번호를 바꿀 것.\n\n"
  "**지표(IoC)** — IP `38.179.74.0/24`, `149.126.93.0/24`, `154.64.155.0/24`; User-Agent `Python-urllib/3.12`, `python-requests/2.34.2`.\n\n"
  "**판단** — Ivanti ITSM·ARTEX 사고와 비슷하게 **앱 시크릿·서비스 주체 자격증명**이 표적이 된 사례다. Click을 Microsoft Entra ID와 연동해 쓰는 조직은 앱 로그인 기록에서 낯선 계정·권한·시크릿 추가 여부를 확인하고, 앱 소유자 계정에 MFA를 걸어야 한다."
 ),
 pocDetail=(
  "확인된 것: The Hacker News 2026-12-22 02:26 UTC 보도, Click(옛 ClickDimensions) 플랫폼 임시 오프라인·고객 조치 안내(Entra ID 앱 등록 클라이언트 시크릿 제거, 온프레미스 서비스 계정 비밀번호 변경), Huntress 관측 18개 Microsoft 365·Google Workspace 테넌트, 앱 시크릿으로 서비스 주체 인증 후 Dataverse·Azure Resource Manager·Microsoft Graph 토큰 획득, 한 테넌트 앱 소유자 비밀번호 전용 계정 탈취·3개 앱에 새 시크릿 6개 추가, Huntress 대리 폐기, IoC IP·User-Agent, Click 상태페이지.\n"
  "확인되지 않은 것: 침해 규모·기간, 유출 데이터 범위, 공격자 신원, 국내 이용 기업 피해 여부."
 ),
 action=(
  "① Click을 Microsoft Entra ID(또는 Google Workspace)와 연동해 쓰는 조직은 안내대로 Click 앱 등록의 클라이언트 시크릿을 폐기하고, 재발급 전까지 대체 시크릿을 넣지 않는다. "
  "② 앱 로그인 기록에서 해외·낯선 IP, 새로 추가된 시크릿·권한, 앱 소유자 계정의 비정상 로그인을 확인하고 앱 소유자 계정 MFA를 켠다. "
  "③ IoC IP·User-Agent를 차단하고, 침해 정황이 있으면 관련 앱 시크릿·토큰을 모두 교체한다."
 ),
 links=[
  {"label":"The Hacker News — ClickDimensions Takes Platform Offline as Hackers Abuse App Secrets Across 18 Tenants (2026-12-22)","url":"https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html"},
  {"label":"Click — Status","url":"https://status.clickdimensions.com/"},
  {"label":"Huntress Labs — 게시 (2026-12-22)","url":"https://x.com/HuntressLabs/status/2135095973110235579"},
 ],
)

# 26 [후속] Ivanti Storm-3429 — Microsoft attribution
add(
 id="2026-12-22-ivanti-storm-3429-microsoft-entra-graph-credential-abuse-followup",
 category="global", severity="medium",
 severityLabel="[후속] 더 해커뉴스 12/22 11:28 KST · 마이크로소프트 '12/19 이후 Ivanti 서비스 주체·Entra ID 앱 통합 겨냥 AI 지원 캠페인'을 Storm-3429로 추적 · 앱 자격증명으로 Microsoft Graph 접근·정찰·메일함 검색·지속 접근 · Ivanti VPN·BIDS·Anonymous User 서비스도 선제 중단, '소수 고객' 영향 가능성 · ARTEX 사용·제로데이 아님 확인, 30종 자격증명 교체 권고",
 pocStatus="exploited",
 pocLabel="The Hacker News 2026-12-22 02:28 UTC(11:28 KST) · Microsoft Security Intelligence X 게시(@MsftSecIntel) · Ivanti 고객 권고·상태페이지 · Ivanti '소수 고객 영향 가능·ARTEX 자동 공격·제로데이 증거 없음' · 실제 악용 진행 중",
 title="[후속] 마이크로소프트, Ivanti 자격증명 악용을 'Storm-3429'로 추적…Entra 앱 자격증명으로 Graph 접근·메일함 검색",
 summary=(
  "마이크로소프트가 12월 21일(현지시간) **Ivanti** 클라우드 ITSM 자격증명 악용 캠페인을 **Storm-3429**로 추적한다고 공개했다(더 해커뉴스 12/22 11:28 KST). 이날 12:22 KST 회차에 수록한 Ivanti ITSM 중단 사고의 후속이다.\n\n"
  "**새로 확인된 내용** — Microsoft는 **12월 19일 이후** Ivanti의 **Entra ID 테넌트에 만들어진 서비스 주체와 애플리케이션 통합**을 겨냥한 **AI 지원 캠페인**이라고 밝혔다. 무단 앱 자격증명 사용으로 **Microsoft Graph**에 접근해 정찰, **메일함 검색**, 지속 접근 유지를 시도했다.\n\n"
  "**Ivanti 조치** — 클라우드 ITSM에 이어 **VPN, BIDS, Anonymous User 서비스도 선제 중단**했다. '영향을 받았을 수 있는 고객은 소수(handful)'라며 해당 고객과 연락 중이라고 했다. 공격은 자동화됐으며 **ARTEX**가 사용됐고 **제로데이 증거는 없다**고 확인했다. 공격에서 수집된 자격증명이 소수 고객 환경에 실제 사용됐다며 **30종 자격증명 교체**를 권고했다.\n\n"
  "**Microsoft 권고** — 서비스 주체 로그인에서 평소 Ivanti 애플리케이션이 쓰지 않는 네트워크 대역·활동 IP의 비정상 로그인을 검토하고, 무단 생성된 앱·시크릿·권한 부여를 조사하라고 당부했다."
 ),
 pocDetail=(
  "확인된 것: The Hacker News 2026-12-22 02:28 UTC 보도, Microsoft Security Intelligence X 게시(Storm-3429, 2026-12-19 이후 Ivanti 서비스 주체·Entra ID 앱 통합 겨냥 AI 지원 캠페인, 앱 자격증명으로 Microsoft Graph 접근·정찰·메일함 검색·지속 접근), Ivanti VPN·BIDS·Anonymous User 서비스 선제 중단, '소수 고객 데이터 영향 가능'·해당 고객 연락, ARTEX 자동 공격·제로데이 증거 없음 확인, 30종 자격증명 교체 권고, Ivanti 상태페이지·고객 권고.\n"
  "확인되지 않은 것: 실제 영향 고객 수·이름, 유출 데이터 범위, Storm-3429의 귀속 국가·조직, 국내 Ivanti 고객 영향."
 ),
 action=(
  "① Ivanti 클라우드 ITSM을 쓰던 조직은 Ivanti 안내대로 이메일·협업·ID·접근관리 자격증명부터 교체하고, 12월 17일 이후 서비스 주체·앱 로그인과 Graph 활동을 확인한다. "
  "② Microsoft Entra ID에서 Ivanti 통합 앱의 권한·시크릿을 재점검하고, 쓰지 않는 앱·권한·시크릿을 제거한다. "
  "③ Ivanti 클라우드 ITSM·VPN·BIDS·Anonymous User 서비스 재개 여부는 Ivanti 상태페이지에서 확인한다."
 ),
 links=[
  {"label":"The Hacker News — Microsoft Links Ivanti Credential Abuse to Suspected AI-Assisted Storm-3429 Campaign (2026-12-22)","url":"https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html"},
  {"label":"Microsoft Security Intelligence — Storm-3429 게시 (X)","url":"https://x.com/MsftSecIntel/status/2135135786915807389"},
  {"label":"Ivanti — IT Service Management Security Incident (고객 권고)","url":"https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US"},
  {"label":"Ivanti — Cloud Status Incident","url":"https://status.ivanticloud.com/incidents/7s1snlgcr914"},
 ],
)

# 27 Yotpo / IKEA — product review vendor breach
add(
 id="2026-12-22-yotpo-ikea-product-review-data-breach-60-companies",
 category="global", severity="medium",
 severityLabel="뉴시스 12/22 11:26 KST · 이케아 상품 후기·평점 관리업체 욧포(Yotpo) 내부 데이터 시스템 무단 접근·다운로드 · 2024년까지 후기 작성 고객 이름·별명·이메일 유출, 결제정보·비밀번호 미포함 · 독일·호주·싱가포르·네덜란드 등 여러 국가 통지 · 가디언 '전 세계 60여 개 기업 통보' · 한국 고객 피해 여부 미확인",
 pocStatus="na",
 pocLabel="뉴시스 2026-12-22 11:26 KST(파이낸셜뉴스 게재) · 유로뉴스 2026-12-21 · 잉카그룹(Ingka Group) 성명 12/16 · 이케아 독일·호주 공지 12/17~21 · CNA·스트레이츠타임스 12/20 · Yotpo '12/10 인지, 12/14 차단'",
 title="이케아 상품 후기 관리업체 욧포(Yotpo) 해킹…후기 작성 고객 이름·이메일 유출, 60여 개 기업 통보",
 summary=(
  "스웨덴 가구업체 **이케아**의 온라인 상품 후기·평점 관리 업체 **욧포(Yotpo)** 가 해킹당해, 이케아 상품 후기를 남긴 고객의 이름·이메일 등이 유출됐다(뉴시스 12/22 11:26, 유로뉴스 12/21).\n\n"
  "**경위** — Yotpo는 **12월 10일** 외부인이 자사 데이터에 접근했다는 주장을 인지하고 조사해, 내부 데이터 시스템에 무단 접근해 데이터를 내려받은 사실을 확인했다. 무단 접근은 **12월 14일** 기준 차단됐다. 이케아 최대 프랜차이즈 운영사 **잉카그룹(Ingka Group)** 은 12월 16일 Yotpo 침해로 데이터 유출이 있었다고 확인했다.\n\n"
  "**유출 항목** — **2024년까지** 이케아 온라인 상품 후기를 작성한 고객의 **이름 또는 별명, 이메일 주소** 등이다. 싱가포르 이케아에서는 성의 첫 글자, 거주 국가, 상품 후기와 평점, 주문번호·주문 날짜도 포함됐고, **결제 정보와 비밀번호는 유출 정황이 없다**.\n\n"
  "**확산** — 독일·호주·싱가포르·네덜란드·핀란드 등 여러 국가의 이케아가 고객에게 통지했다. **가디언**에 따르면 전 세계 **60개 이상 기업**이 욧포 해킹과 관련해 고객에게 유출 사실을 통보했다. 이케아코리아 이용약관에도 욧포가 서비스 제공업체로 명시돼 있으나 **한국 고객 피해 여부는 확인되지 않았다**.\n\n"
  "**대응** — 이케아와 Yotpo는 당국에 신고하고 영향 고객에게 개별 통지 중이다. 이케아를 사칭한 주문·환불·배송 안내 메일에 주의해야 한다."
 ),
 pocDetail=(
  "확인된 것: 뉴시스 2026-12-22 11:26 KST(파이낸셜뉴스 게재), 유로뉴스 2026-12-21 보도, 잉카그룹 성명(12/16), 이케아 독일·호주·싱가포르 공지(12/17~21), 싱가포르 CNA·스트레이츠타임스(12/20), Yotpo '12/10 외부인의 데이터 접근 주장 인지·외부 보안전문가 조사·12/14 차단', 잉카그룹 'Yotpo 데이터 유출 확인·영향 범위 파악 중·당국 신고·고객 통지 진행', 유출 항목(2024년까지 후기 작성 고객 이름·별명·이메일, 싱가포르는 성 첫 글자·국가·후기·평점·주문번호·주문일), 결제정보·비밀번호 미포함, 가디언 '전 세계 60여 개 기업 통보', 이케아코리아 약관에 Yotpo 서비스 제공업체 명시·한국 고객 피해 미확인.\n"
  "확인되지 않은 것: 전체 피해 인원, 침해 방식·취약점, 공격자 신원, 한국 고객 유출 여부."
 ),
 action=(
  "① 이케아 온라인 상품 후기를 남긴 적이 있다면 이메일 주소·이름/별명이 노출됐을 수 있으므로, 이케아를 사칭한 주문·환불·배송·쿠폰 안내 메일의 링크를 누르지 않는다. "
  "② 기업은 후기·마케팅 등 제3자 서비스에 연동된 고객 데이터 최소화와 제공 범위 점검을 재확인한다."
 ),
 links=[
  {"label":"뉴시스·파이낸셜뉴스 — 이케아 고객정보 유출…상품 후기 관리업체 해킹당해 (2026-12-22 11:26)","url":"https://www.fnnews.com/news/202612221126532259"},
  {"label":"Euronews — IKEA customers' data exposed in 'breach' at third-party provider (2026-12-21)","url":"https://www.euronews.com/2026/12/21/ikea-customers-data-exposed-in-breach-at-third-party-provider"},
  {"label":"Ingka Group — Third-Party Data Security Incident – Yotpo","url":"https://www.ingka.com/newsroom/corporate-statements/third-party-data-security-incident-yotpo/"},
  {"label":"IKEA Deutschland — Sicherheitsvorfall beim Dienstleister Yotpo","url":"https://www.ikea.com/de/de/customer-service/aktuelle-informationen-pub54d3ddda/"},
 ],
)

# 28 소노스테이션 아임레디몰 회원 정보 유출
add(
 id="2026-12-22-sonostation-aimready-mall-member-info-leak-confirmed",
 category="incident", severity="medium",
 severityLabel="연합뉴스 12/22 10:28 KST·데일리시큐 12:18 · 소노트리니티그룹 상조·라이프 기업 소노스테이션 '아임레디몰' 외부 비인가 접근(12/3 확인) · 협력사 임직원·업무용 계정(12/11 안내)에 이어 회원 개인정보 유출 확인(12/18 공지) · 아이디·암호화 비밀번호·회원번호·이름·생년월일·성별·이메일·휴대전화·주소·회원 CI · 규모 미공개, 개보위·KISA 신고",
 pocStatus="na",
 pocLabel="연합뉴스 2026-12-22 10:28 KST(이상서) · 데일리시큐 2026-12-22 12:18 · 소노스테이션 '소노아임레디' 홈페이지 변경 공지(12/18)·1차 안내(12/11) · 개인정보보호위원회·한국인터넷진흥원 신고 · 외부 보안업체 정밀 조사 중",
 title="소노스테이션 '아임레디몰' 해킹…협력사 임직원 이어 회원 아이디·주소·연계정보(CI) 유출 확인",
 summary=(
  "상조·라이프 서비스 기업 **소노스테이션**(소노트리니티그룹 계열, 옛 대명스테이션)이 회원 전용 쇼핑몰 **'아임레디몰'** 해킹으로 **협력사 임직원에 이어 회원의 개인정보까지 유출된 사실이 12월 22일 확인됐다**(연합뉴스 10:28).\n\n"
  "**경위** — 회사는 **12월 3일** 시스템에 대한 외부의 비인가 접근을 확인하고 경로를 차단했다. 12월 11일에는 협력사 임직원 정보와 업무용 계정 일부가 유출됐다고 안내하고 관리자 서비스 운영을 중단했으며, 12월 18일 변경 공지에서 **일부 회원의 개인정보 유출을 확인**했다고 밝혔다.\n\n"
  "**유출 항목** — 아이디, 비밀번호(**일방향 암호화**), 회원번호, 이름, 생년월일, 성별, 이메일 주소, 휴대전화번호, 주소, **회원 연계정보(CI)** 등이며 회원별로 유출 항목이 다르다. 구체적인 유출 규모는 공개되지 않았다.\n\n"
  "**조치** — 비인가 접근 경로 차단, 보안 모니터링 강화, 개인정보보호위원회·KISA 신고, 유출 확인 회원 문자 개별 안내, 외부 보안업체 정밀 조사를 진행 중이다. 회사는 소노스테이션을 사칭한 전화·문자·이메일에 주의하고 비밀번호를 변경하라고 당부했다."
 ),
 pocDetail=(
  "확인된 것: 연합뉴스 2026-12-22 10:28 KST, 데일리시큐 2026-12-22 12:18, 소노스테이션 '소노아임레디' 홈페이지 12/18 변경 공지·12/11 협력사 유출 안내, 12/3 시스템 비인가 접근 확인, 유출(가능) 항목 아이디·일방향 암호화 비밀번호·회원번호·이름·생년월일·성별·이메일·휴대전화번호·주소·회원 CI, 협력사 임직원·업무용 계정 일부 유출, 관리자 서비스 운영 중단, 개인정보보호위원회·KISA 신고, 문자 개별 안내, 외부 보안업체 조사.\n"
  "확인되지 않은 것: 유출 회원 수·규모, 침입 경로·악용 취약점, 협력사 계정과 회원 정보 유출의 직접 연관성, 공격자."
 ),
 action=(
  "① 소노스테이션(소노아임레디몰) 회원은 비밀번호를 바꾸고 같은 비밀번호를 쓰는 다른 사이트도 함께 변경한다. "
  "② 소노스테이션·상조 가입/해약·환급을 언급하는 전화·문자·이메일의 링크는 누르지 말고 공식 고객센터(1588-8511)로 확인한다. "
  "③ 연계정보(CI)까지 포함된 유출이므로 본인 명의로 알 수 없는 가입·계정이 생성되지 않았는지 확인한다."
 ),
 links=[
  {"label":"연합뉴스 — 소노스테이션, 해킹으로 회원 개인정보 유출…연락처·주소 포함 (2026-12-22 10:28)","url":"https://www.yna.co.kr/view/AKR20261222068300030"},
  {"label":"데일리시큐 — 소노스테이션 해킹 피해 확대…협력사 임직원 이어 일반 회원 개인정보도 유출 (2026-12-22 12:18)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210430"},
 ],
)

# 29 [보완] 이민정책연구원 — Douzone Bizbox Alpha 이전 그룹웨어 유출 가능성 공지
add(
 id="2026-12-22-mrtc-douzone-bizbox-alpha-prior-groupware-leak-possible-backfill",
 category="incident", severity="low",
 severityLabel="[보완] 데일리시큐 12/22 09:59 KST · 이민정책연구원 12/21 공지 '과거 더존 Bizbox Alpha 공격으로 이전 그룹웨어 사용자(퇴직자 등) 개인정보 유출 가능성 통지' · 2026-06-04 공격, 더존 08-15 KISA 신고 · 로그인ID·메일ID·이름·연락처·직급·직책·암호화된 패스워드·부서·회사명·사번 11개 항목 · 인원 미공개",
 pocStatus="na",
 pocLabel="이민정책연구원 공식 홈페이지 공지(2026-12-21, mrtc.re.kr community 01.php no=29818) · 데일리시큐 2026-12-22 09:59(김민권)·내외경제TV 12/22 · 더존비즈온 '공격자 IP 차단·취약 API 호출 차단, 8/15 KISA 침해사고 신고' · 유출 '가능성' 통지",
 title="[보완] 이민정책연구원, 더존 Bizbox Alpha 공격 여파…퇴직자 등 이전 사용자 11개 항목 유출 가능성",
 summary=(
  "**이민정책연구원(MRTC)** 이 과거 쓰던 그룹웨어 **더존비즈온 'Bizbox Alpha'** 침해사고 여파로 이전 사용자(퇴직자 등)의 개인정보가 유출됐을 가능성을 12월 21일 홈페이지에 공지했다. 데일리시큐가 12월 22일 09:59 보도했다.\n\n"
  "**경위** — 공지에 따르면 **2026년 6월 4일** 신원 미상의 공격자가 더존비즈온 Bizbox Alpha를 공격해 연구원 데이터가 반환된 정황이 확인됐다. 더존비즈온은 공격자 IP 차단과 보안 취약 API 호출 차단 조치를 했고 **8월 15일 KISA에 침해사고 신고**를 마쳤다.\n\n"
  "**유출 가능 항목(11개)** — 로그인 ID, 메일 ID, 이름, 전화번호, 휴대전화, 직급, 직책, **암호화된 패스워드**, 부서 이름, 회사 이름, 사원번호.\n\n"
  "**확인되지 않은 것** — 유출 인원, 더존의 통지 시점, 패스워드 암호화 방식. 연구원은 이전 그룹웨어 비밀번호를 다른 서비스에도 쓰고 있다면 즉시 바꾸고, 연구원·더존비즈온·금융·공공기관을 사칭한 연락에 주의하라고 당부했다."
 ),
 pocDetail=(
  "확인된 것: 이민정책연구원 공식 공지(2026-12-21), 데일리시큐 2026-12-22 09:59 보도, 2026-06-04 더존비즈온 Bizbox Alpha 공격·데이터 반환 정황, 유출 가능 항목 11개(로그인ID·메일ID·이름·전화번호·휴대전화·직급·직책·암호화된 패스워드·부서이름·회사이름·사원번호), 대상 이전 그룹웨어 사용자(퇴직자 등), 더존 공격자 IP 차단·취약 API 호출 차단·2026-08-15 KISA 신고.\n"
  "확인되지 않은 것: 유출 인원, 더존의 연구원 통지 시점, 패스워드 암호화 방식, 확정 유출 여부."
 ),
 action=(
  "① 이민정책연구원의 과거 그룹웨어를 썼던 사람은 그때 쓴 비밀번호를 다른 서비스에도 쓰고 있다면 즉시 바꾼다. "
  "② 연구원·더존비즈온·금융·공공기관을 사칭한 메일·문자·전화의 링크는 누르지 말고 공식 창구로 확인한다. "
  "③ 조직은 사용하지 않는 구 그룹웨어·협력사 계정의 개인정보 보관·파기 상태를 점검한다."
 ),
 links=[
  {"label":"이민정책연구원 — [공지] 이전 그룹웨어(더존 Bizbox Alpha) 침해사고에 따른 개인정보 유출 가능성 통지 (2026-12-21)","url":"https://www.mrtc.re.kr/community/01.php?admin_mode=read&no=29818"},
  {"label":"데일리시큐 — 이민정책연구원, 더존비즈온 그룹웨어 해킹 여파…개인정보 11개 항목 유출 가능성 (2026-12-22 09:59)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210418"},
 ],
)

# 30 [후속] 네슬레코리아 — 글로벌 시스템 침해 국내 공지
add(
 id="2026-12-22-nestle-korea-notice-information-leak-job-applicant-info-followup",
 category="incident", severity="low",
 severityLabel="[후속] 데일리시큐 12/22 12:01 KST · 네슬레코리아 12/12 홈페이지 공지 · 11/19~28 외부 비인가 접근, 12/9 유출 확인 · 성명·생년월일·연락처·주소·입사지원 정보 유출 가능 · 피해 시스템 격리·운영 중단, 피해 인원·국내 규모·신고 여부 미공개",
 pocStatus="na",
 pocLabel="데일리시큐 2026-12-22 12:01(김민권) · 네슬레코리아 공식 홈페이지 공지(2026-12-12) · '글로벌 네슬레 시스템에 대한 외부 사이버 공격' · 피해 시스템 격리·운영 중단·보안 강화 조치",
 title="[후속] 네슬레코리아, 글로벌 시스템 침해로 국내 고객·입사지원 정보 유출 가능성…입사지원 정보 포함",
 summary=(
  "**네슬레코리아**가 글로벌 네슬레 시스템에 대한 사이버 공격으로 국내 정보주체의 개인정보가 유출됐을 가능성을 **12월 12일** 홈페이지 공지로 알렸다(데일리시큐 12/22 12:01 보도).\n\n"
  "**경위** — **11월 19일경부터 28일경**까지 외부 비인가 접근이 있었고, 네슬레는 **12월 9일경** 유출 사실을 확인했다. 회사는 피해 시스템을 격리·운영 중단하고 보안 강화 조치를 했다.\n\n"
  "**유출 가능 항목** — 성명, 생년월일, 연락처, 주소, **입사지원 정보**. 정보주체별로 항목이 다르다. 이력서·자기소개서 등 구체적으로 어떤 채용 정보가 노출됐는지, 전체 피해 인원과 국내 규모, 취약점·신고 여부는 공개되지 않았다.\n\n"
  "**맥락** — 네슬레코리아 자체 시스템이 아닌 글로벌 네슬레 시스템 침해가 국내 정보까지 영향을 준 사례다. 이날 파일에 이미 수록된 HIBP '100만 계정' 확인·엠페라도르 주장과 별개로, 국내 공지 기준 유출 항목이 확인된 것이다. 회사는 채용기관을 사칭한 피싱·스미싱에 주의하라고 당부했다."
 ),
 pocDetail=(
  "확인된 것: 데일리시큐 2026-12-22 12:01 보도, 네슬레코리아 12/12 홈페이지 공지, 11/19~28 외부 비인가 접근·12/9 유출 확인, 유출 가능 항목 성명·생년월일·연락처·주소·입사지원 정보, 피해 시스템 격리·운영 중단·보안 강화 조치, 채용기관 사칭 피싱 주의 당부. 이날 파일의 글로벌 네슬레 항목(HIBP 100만+ 이메일 확인, 엠페라도르 51GB·8,000만 달러 요구)과 별개 근거.\n"
  "확인되지 않은 것: 전체·국내 피해 인원, 노출된 채용 정보 범위, 취약점·침입 경로, KISA·개보위 신고 여부."
 ),
 action=(
  "① 최근 네슬레코리아에 입사지원했거나 네슬레 계열 서비스·채용에 개인정보를 제공했다면, 네슬레·채용기관을 사칭한 메일·문자·전화의 링크를 누르지 않고 공식 창구로 확인한다. "
  "② 지원 당시 사용한 비밀번호를 다른 사이트에도 쓴다면 변경하고, 이름·연락처·지원 직무를 언급하는 표적 피싱을 주의한다."
 ),
 links=[
  {"label":"데일리시큐 — 네슬레코리아, 사이버 공격으로 개인정보 유출…입사지원 정보도 포함 (2026-12-22 12:01)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210427"},
 ],
)

items.extend(new_items)
with open(out, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(items), "items (+%d)" % len(new_items))
