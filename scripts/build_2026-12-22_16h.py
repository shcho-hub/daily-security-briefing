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
    if kw["id"] in existing_ids or any(x["id"] == kw["id"] for x in new_items):
        raise SystemExit("duplicate id: " + kw["id"])
    new_items.append(kw)

# 31 [후속] 국가안보실 — 범정부 '해커 무력화 협의체' 출범 (데일리시큐 15:17)
add(
 id="2026-12-22-nso-hacker-neutralization-council-launched-followup",
 category="incident", severity="medium",
 severityLabel="[후속] 데일리시큐 12/22 15:17 KST · 국가안보실 12/21 송기호 제3차장 주재 범정부 '해커 무력화 협의체' 발족 · 수사·조사·국제협력 3개 분과(경찰청·과기정통부·KISA·국정원·금융위·금보원·외교부·법무부 등) · 침해 초기부터 정보 공유→해커 추적·검거, 공격 인프라 차단, 범죄수익 동결 추진 · 12/18 '사이버보안·개인정보보호 종합대책' 후속",
 pocStatus="na",
 pocLabel="데일리시큐 2026-12-22 15:17(김민권) · 국가안보실 12/21 발족·송기호 제3차장 주재 · 12/18 '선제적·회복력 중심 사이버보안·개인정보보호 종합대책' 후속 조치",
 title="[후속] 국가안보실, 범정부 '해커 무력화 협의체' 출범…수사·조사·국제협력 3개 분과, 범죄수익 동결까지",
 summary=(
  "**국가안보실**이 12월 21일 **송기호 제3차장** 주재로 관계기관 합동 **'해커 무력화 협의체'** 를 발족했다(데일리시큐 12/22 15:17 KST). 12월 18일 정부가 발표한 **'선제적·회복력 중심 사이버보안·개인정보보호 종합대책'** 의 후속 조치다.\n\n"
  "**구성(3개 분과)** — 수사분과에는 경찰청·중대범죄수사청, 조사분과에는 과학기술정보통신부·KISA·국방부·사이버작전사령부·국가정보원·금융위원회·금융보안원, 국제협력분과에는 외교부·법무부·공소청이 참여한다. 민간·공공·국방·금융의 침해사고 조사 역량을 수사기관·국제협력 기관과 연계하는 구조다.\n\n"
  "**기능** — 침해사고 발생 초기부터 참여기관 간 정보를 공유해 국내외 해커를 추적·검거하고, **공격 인프라 차단**과 **범죄수익 동결**로 공격자의 활동 기반을 무력화한다. 관계기관 간 정보 공유·공동 대응을 저해하는 제도적·행정적 장애요인도 파악해 개선한다.\n\n"
  "**발언** — 송기호 3차장은 기관 간 경계를 넘어 정보 공유와 공동 대응 역량을 결집해 AI 기반 해킹 등 지능화된 사이버 위협을 추적하고 공격자에게 책임을 묻겠다는 취지라고 밝혔다.\n\n"
  "**남은 과제** — 협의체의 구체적 운영 방식과 기관별 권한·책임, 민간기업의 침해사고 신고 이후 공동 대응 절차, 디지털 증거 확보와 해외 수사기관 공조 방안은 아직 공개되지 않았다."
 ),
 pocDetail=(
  "확인된 것: 데일리시큐 2026-12-22 15:17(KST) 보도, 국가안보실 12/21 송기호 제3차장 주재 '해커 무력화 협의체' 발족, 12/18 '선제적·회복력 중심 사이버보안·개인정보보호 종합대책' 후속, 3개 분과(수사: 경찰청·중대범죄수사청 / 조사: 과기정통부·KISA·국방부·사이버작전사령부·국가정보원·금융위·금융보안원 / 국제협력: 외교부·법무부·공소청), 침해 초기 정보 공유·해커 추적·검거·공격 인프라 차단·범죄수익 동결 추진, 송기호 3차장 AI 기반 해킹 대응·책임 추궁 취지 발언.\n"
  "확인되지 않은 것: 세부 운영 규정·회의 주기·예산·인력, 민간기업 신고 후 공동 대응 절차, 개별 사건 수사·단속 실적, 해외 기관과의 구체적 공조 약정."
 ),
 action=(
  "① 조직은 침해사고 초기부터 관계기관 공유·공조가 이뤄지는 체계로 바뀌는 만큼, 신고 전이라도 디지털 증거(로그·디스크 이미지)를 보전하고 KISA·경찰·금융보안원 등 신고·공조 창구를 미리 확인해 둔다. "
  "② 침해사고 조사·복구 계약에 수사기관·해외 공조를 위한 증거 보전·제출 요건을 반영한다. "
  "③ 12/18 종합대책(해킹 범죄 법정형 상향·협의체)의 후속 운영 규정 공개 여부를 계속 확인한다."
 ),
 links=[
  {"label":"데일리시큐 — 국가안보실, 범정부 '해커 무력화 협의체' 출범…해커 추적·검거부터 범죄수익 동결까지 (2026-12-22 15:17)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210438"},
  {"label":"개인정보보호위원회 — AI 시대에 맞춰 국가 사이버보안·개인정보 보호체계를 상시 예방, 능동 방어 중심으로 전환 (2026-12-17 배포 12-18)","url":"https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=&nttId=12740"},
 ],
)

# 32 [NVD·GHSA] Hitachi Replication Manager 9건 (크리티컬 8건)
add(
 id="2026-12-22-hitachi-replication-manager-9-cve-2026-140449-140457-critical",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 15:19 KST·히타치 권고 hitachi-sec-2026-1151·GHSA 15:31 KST · Hitachi Replication Manager Software(Windows) 9.0.2-00 이하(07-31/A~) · CVE-2026-140449~140457 9건 중 크리티컬 8건(CVSS 3.1 9.1~9.8) · 경로 순회(140450)·OS 명령 주입(140454)·스택·힙 오버플로(140455·140456)·인증 누락(140457)·외부 파일명 제어(140451~140453) · 수정 9.0.3-00 · 공개 PoC·악용 미확인",
 pocStatus="none",
 pocLabel="NVD 2026-12-22 06:19~06:24 UTC(15:19 KST) 등재 · Hitachi Software Vulnerability Information hitachi-sec-2026-1151(2026-12-22) · CVSS 3.1 9.8×5·9.4·9.1·7.5(140449) · GHSA 8건(12/22 06:31 UTC) · 공개 PoC·실제 악용·CISA KEV 등재 확인 안 됨",
 title="[NVD·GHSA] Hitachi Replication Manager 크리티컬 8건(CVSS 9.1~9.8)…경로 순회·OS 명령 주입·버퍼 오버플로, 9.0.3-00 패치",
 summary=(
  "12월 22일 15:19(한국시간) NVD에 **히타치(Hitachi)** 의 스토리지 복제 관리 소프트웨어 **Replication Manager Software(Windows)** 취약점 9건(CVE-2026-140449~140457)이 등재됐다. 이 중 **8건이 CVSS 3.1 9.1~9.8 크리티컬**이고, 나머지 1건(CVE-2026-140449)은 7.5 높음이다. 같은 날 히타치가 권고(hitachi-sec-2026-1151)를 공개하고 **9.0.3-00**을 수정 버전으로 안내했다.\n\n"
  "**취약점 구성** — 경로 순회(CVE-2026-140450, 9.8), OS 명령 주입(CVE-2026-140454, 9.8), 스택 기반 버퍼 오버플로(140455, 9.8), 힙 기반 버퍼 오버플로(140456, 9.8), 중요 기능 인증 누락(140457, 9.8), 외부 파일명 제어 3건(140451 9.1·140452 9.4·140453 9.8), 경로 순회 1건(140449, 7.5). 8건 모두 **네트워크 원격·인증 불필요(PR:N)·사용자 상호작용 없음(UI:N)** 조건으로 평가됐다.\n\n"
  "**영향 범위** — Windows용 Replication Manager Software의 **07-31/A~9.0.2-00** 계열 다수 버전(08-xx·9.0.0/9.0.1/9.0.2 포함)이 영향 목록에 올랐다. 수정 버전은 **9.0.3-00**이며, 세부 패치는 히타치 지원 창구를 통해 안내된다.\n\n"
  "**현재 상태** — 공개 PoC, 실제 악용, CISA KEV 등재는 확인되지 않았다. 스토리지 복제·백업 관리 계층에 걸린 결함이라 내부망 노출 여부 확인과 신속한 버전 상향이 필요하다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 06:19~06:24 UTC(15:19 KST) 등재(CVE-2026-140449~140457), Hitachi Software Vulnerability Information hitachi-sec-2026-1151(2026-12-22), 영향 Hitachi Replication Manager Software(Windows) 07-31/A~9.0.2-00 계열, 수정 9.0.3-00, CVSS 3.1 140449 7.5·140450 9.8(경로 순회)·140451 9.1·140452 9.4·140453 9.8(외부 파일명 제어)·140454 9.8(OS 명령 주입)·140455 9.8(스택 버퍼 오버플로)·140456 9.8(힙 버퍼 오버플로)·140457 9.8(중요 기능 인증 누락), GHSA 8건(6jgx-jq62-rmgq·q29v-hrww-6gwh·h3gx-7rc4-r43m·hjqr-x3xr-27pr·86wm-f45q-8mqh·96gc-jg77-2rp5·rhqp-6p2p-ffv5·fh87-78gr-f98g, 12/22 06:31 UTC).\n"
  "확인되지 않은 것: 공개 PoC·실제 악용 사례·CISA KEV 등재, 국내 사용 기관·노출 대수, 취약점별 세부 공격 성립 조건, 지원 종료 버전별 패치 제공 여부."
 ),
 action=(
  "① Replication Manager Software(Windows) 9.0.2-00 이하를 쓰는 기관은 9.0.3-00 이상으로 업그레이드하고, 적용 전 히타치 지원 창구의 세부 안내를 확인한다. "
  "② 관리 서버·콘솔·API가 인터넷이나 신뢰되지 않은 내부망에 노출되지 않도록 접근 통제를 점검한다. "
  "③ 업그레이드 전후로 관리 서버의 비정상 프로세스·명령 실행·파일 접근 로그를 확인하고, 지원이 끝난 07·08 계열은 상위 버전 전환을 검토한다."
 ),
 links=[
  {"label":"Hitachi — Multiple Vulnerabilities in Hitachi Replication Manager (hitachi-sec-2026-1151, 2026-12-22)","url":"https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1151/index.html"},
  {"label":"NVD — CVE-2026-140450 (경로 순회, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-140450"},
  {"label":"NVD — CVE-2026-140454 (OS 명령 주입, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-140454"},
  {"label":"NVD — CVE-2026-140457 (중요 기능 인증 누락, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-140457"},
  {"label":"NVD — CVE-2026-140449 (경로 순회, CVSS 7.5)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-140449"},
  {"label":"GitHub Security Advisory — GHSA-86wm-f45q-8mqh (CVE-2026-140454)","url":"https://github.com/advisories/GHSA-86wm-f45q-8mqh"},
  {"label":"GitHub Security Advisory — GHSA-fh87-78gr-f98g (CVE-2026-140457)","url":"https://github.com/advisories/GHSA-fh87-78gr-f98g"},
  {"label":"GitHub Security Advisory — GHSA-6jgx-jq62-rmgq (CVE-2026-140450)","url":"https://github.com/advisories/GHSA-6jgx-jq62-rmgq"},
  {"label":"GitHub Security Advisory — GHSA-96gc-jg77-2rp5 (CVE-2026-140455)","url":"https://github.com/advisories/GHSA-96gc-jg77-2rp5"},
 ],
)

# 33 [NVD·GHSA] WordPress Bricksforge CVE-2026-147724
add(
 id="2026-12-22-wordpress-bricksforge-cve-2026-147724-unauth-file-upload-rce-9-8",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 14:20 KST·Wordfence 12/21 공개·GHSA 15:31 KST · WordPress Bricksforge 플러그인 4.1.0 이하 무인증 임의 파일 업로드→원격 코드 실행(CVE-2026-147724, CVSS 3.1 9.8) · 3D Model 'add_attachment' 훅이 .glb 포함 ZIP 전체를 웹 경로에 압축 해제 · Pro Forms 업로드 경로는 wp_rest nonce만 검사 · 수정 4.1.1 · Wordfence 24시간 내 공격 33건 차단",
 pocStatus="none",
 pocLabel="NVD 2026-12-22 05:20 UTC(14:20 KST) 등재 · Wordfence Threat Intelligence(Publicly Published 2026-12-21, Last Updated 2026-12-22, 연구자 nh4tvd) · CVSS 3.1 9.8 AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H · 영향 <=4.1.0, 수정 4.1.1 · GHSA-hmgr-qxf6-vpmx(12/22 06:31 UTC) · 독립 공개 PoC 미확인, Wordfence 공격 시도 33건 차단",
 title="[NVD·GHSA] WordPress Bricksforge ≤4.1.0 무인증 파일 업로드 RCE(CVE-2026-147724, CVSS 9.8)…4.1.1 패치, 공격 시도 33건 차단",
 summary=(
  "WordPress용 **Bricksforge** 플러그인 **4.1.0 이하**에서 무인증 임의 파일 업로드로 원격 코드 실행이 가능한 취약점 **CVE-2026-147724(CVSS 3.1 9.8)** 가 공개됐다(Wordfence 12/21, NVD 12/22 14:20 KST). 수정 버전은 **4.1.1**이다.\n\n"
  "**원리** — 3D Model 요소가 `add_attachment` 훅을 등록해, 새 첨부파일명이 `.zip`으로 끝나면 `ZipArchive::extractTo()`로 `wp-content/uploads/bricksforge/models/{attachment_id}/`에 압축을 풀어 웹에서 접근 가능한 경로에 둔다(`.htaccess`·`index.php` 보호 없음). 플러그인은 압축 항목 중 하나의 이름에 `.glb`/`.gltf`가 있는지만 확인하고 **모든 항목(임의 `.php` 포함)** 을 해제한다. 별도로 Pro Forms 업로드 경로 `/wp-json/bricksforge/v1/form_file_upload`·`/form_submit`은 **무인증 방문자에게도 노출되는 `wp_rest` nonce**만 검사한다.\n\n"
  "**공격 체인** — 무인증 공격자가 `zip` 형식을 허용하는 공개 Pro Form으로 더미 `.glb`와 PHP 웹셸을 담은 ZIP을 제출하면, 미디어 라이브러리에 첨부→`add_attachment` 훅→`unzip_model()` 압축 해제→공개 경로의 웹셸 요청으로 웹 서버 권한의 코드 실행에 이른다.\n\n"
  "**관측** — Wordfence는 지난 24시간 동안 이 취약점을 겨냥한 공격 시도 33건을 차단했다고 밝혔다. 실제 침해 성공 여부는 공개되지 않았다. Bricksforge는 Bricks 빌더용 애드온으로, Pro Forms와 3D Model 요소를 함께 쓰는 사이트는 즉시 점검이 필요하다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 05:20 UTC(14:20 KST) 등재(CVE-2026-147724, CVSS 3.1 9.8 AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H, CWE-434), Wordfence Threat Intelligence 공개(Publicly Published 2026-12-21, Last Updated 2026-12-22, 연구자 nh4tvd), 영향 Bricksforge <=4.1.0, 수정 4.1.1, 3D Model add_attachment 훅·ZipArchive::extractTo() 경로(wp-content/uploads/bricksforge/models/{attachment_id}/), Pro Forms 경로 /wp-json/bricksforge/v1/form_file_upload·/form_submit의 wp_rest nonce, Wordfence '24시간 내 공격 33건 차단', GHSA-hmgr-qxf6-vpmx(12/22 06:31 UTC).\n"
  "확인되지 않은 것: 독립적 공개 PoC(익스플로잇 코드) 공개 여부, 실제 침해 사례·피해 사이트 수, 국내 사용 사이트 수."
 ),
 action=(
  "① Bricksforge를 4.1.1 이상으로 즉시 업데이트한다. "
  "② 당장 업데이트가 어려우면 3D Model 요소·Pro Forms 파일 업로드(특히 zip 허용)를 비활성화하거나 `/wp-json/bricksforge/v1/form_file_upload` 경로를 차단한다. "
  "③ `wp-content/uploads/bricksforge/models/` 안의 `.php` 파일과 최근 첨부·업로드 로그를 점검하고, 웹셸 흔적이 있으면 해당 계정·키를 교체한다."
 ),
 links=[
  {"label":"Wordfence — Bricksforge <= 4.1.0 Unauthenticated Arbitrary File Upload to RCE (CVE-2026-147724)","url":"https://www.wordfence.com/threat-intel/vulnerabilities/id/5bd39b84-0798-4b15-93fa-701bcaa99dac?source=cve"},
  {"label":"NVD — CVE-2026-147724 (WordPress Bricksforge 무인증 파일 업로드 RCE, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-147724"},
  {"label":"GitHub Security Advisory — GHSA-hmgr-qxf6-vpmx (CVE-2026-147724)","url":"https://github.com/advisories/GHSA-hmgr-qxf6-vpmx"},
 ],
)

# 34 [NVD·GHSA] TOTOLINK X6000R / A3700R 추가 2건 (CVSS 10.0, 공개 PoC)
add(
 id="2026-12-22-totolink-x6000r-a3700r-cve-2026-156603-156605-public-poc-10-0",
 category="vuln", severity="critical",
 severityLabel="NVD 12/22 13:18 KST VulDB CNA 배치 · TOTOLINK X6000R(9.4.0cu.1360_B20241207) /usr/sbin/cloudupdate_check 업데이트 응답 명령 주입(CVE-2026-156603, 10.0) · TOTOLINK A3700R(9.1.2u.6322_20220609) cstecgi.cgi action=telnet 숨겨진 기능·평문 TelnetKey(CVE-2026-156605, 10.0) · 2건 공개 PoC(HackMD, QEMU 재현) · 수정 펌웨어 없음",
 pocStatus="poc",
 pocLabel="NVD 2026-12-22 04:18 UTC(13:18 KST) VulDB CNA 배치 · CVSS 3.1 10.0/10.0 (CVSS4 9.3/9.3) · 공개 PoC HackMD 2건(연구자 분석, QEMU 재현)·VulDB 462561·462563 · GHSA-3vjf-x6xv-c8h4·GHSA-xm8c-p38r-6fg4 · NVD '공개 익스플로잇 사용 가능'",
 title="[NVD·GHSA] TOTOLINK X6000R·A3700R 추가 2건(CVSS 10.0)…업데이트 응답 명령 주입·숨겨진 telnet 활성화, 공개 PoC",
 summary=(
  "12월 22일 13:18(한국시간) NVD에 **TOTOLINK** 공유기 2모델의 **CVSS 3.1 10.0 크리티컬 2건**이 공개 PoC와 함께 등재됐다(VulDB CNA). 오늘 이 제품군에서 나온 여러 크리티컬 가운데, CVE와 영향 펌웨어가 기존 항목과 다른 별건이다.\n\n"
  "**① CVE-2026-156603 (CVSS 3.1 10.0, CVSS4 9.3) — X6000R(9.4.0cu.1360_B20241207) OS 명령 주입(CWE-77·78)** — `/usr/sbin/cloudupdate_check`가 평문 HTTP 업데이트 서버(`http://update.totolink.cn/device/upgrade/check`) 응답 JSON의 `url` 값을 검증·인용 없이 `wget -O /tmp/update.sh %s -q` 명령으로 만들어 `system()`에 넘긴다. 연구자는 공격자가 업데이트 응답을 제어할 수 있어야 한다며 자체 CVSS를 8.0(AV:A/UI:R)으로 매겼고, QEMU 격리 환경에서 재현했다(HackMD). 12월 18일 수록한 X6000R 취약점(CVE-2026-155294·155295, 펌웨어 1640)과는 다른 빌드·CVE다.\n\n"
  "**② CVE-2026-156605 (10.0, 9.3) — A3700R(9.1.2u.6322_20220609) 숨겨진 기능·하드코딩 키(CWE-912·798)** — `/www/cgi-bin/cstecgi.cgi`의 **`action=telnet` 분기**가 정상 JSON 디스패치·세션 토큰 검사보다 먼저 실행된다. 입력 비밀번호를 NVRAM `telnet_key_custom`과 비교하고 날짜 기반 `MMDDYYYY` 코드를 확인한 뒤 `telnetd`를 켠다. 펌웨어 `/etc_ro/custom.conf`에 **평문 `TelnetKey`(`KL@UHeZ0`)** 가 들어 있다. 연구자는 QEMU에서 세션 없이 두 단계를 실행해 TCP/23 리스닝 소켓이 열리는 것을 확인했다(로그인·권한 상승은 미검증). 오늘 A3700R에 등재된 CVE-2026-156581·156583·156584·156586과도 별개다.\n\n"
  "**대응** — 두 모델 모두 제조사 수정 펌웨어는 확인되지 않았다. NVD는 공개 익스플로잇이 사용될 수 있다고 표기했다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 04:18 UTC(13:18 KST) VulDB CNA 배치 — CVE-2026-156603(TOTOLINK X6000R 9.4.0cu.1360_B20241207, /usr/sbin/cloudupdate_check update response parsing OS 명령 주입, CVSS 3.1 10.0·CVSS4 9.3, CWE-77·78, PoC HackMD QLNWEETwQWun-jwpAey-4A·VulDB 462561·GHSA-3vjf-x6xv-c8h4), CVE-2026-156605(TOTOLINK A3700R 9.1.2u.6322_20220609, /www/cgi-bin/cstecgi.cgi action=telnet hidden functionality, /etc_ro/custom.conf 평문 TelnetKey KL@UHeZ0, CVSS 3.1 10.0·CVSS4 9.3, CWE-912·798, PoC HackMD 3KIqxxewQSeF9JNKjOlxRg·VulDB 462563·GHSA-xm8c-p38r-6fg4), 두 PoC 모두 QEMU 루프백 격리 재현·연구자 자체 CVSS는 X6000R 8.0(AV:A/UI:R)·A3700R 8.1(AV:N/AC:H).\n"
  "확인되지 않은 것: 제조사 수정 펌웨어·권고, 실제 악용 사례, CISA KEV 등재, 국내 노출 대수, A3700R telnet 로그인 자격증명·권한 상승 검증."
 ),
 action=(
  "① TOTOLINK X6000R·A3700R은 인터넷에서 관리 화면을 노출하지 말고(원격관리·포트포워딩 차단) 기본 비밀번호를 바꾸며, 제조사 펌웨어 업데이트를 확인한다. "
  "② 수정 펌웨어가 없으므로 노후 장비는 교체를 검토하고, 유지 시 신뢰된 망 안으로 격리하고 WAN→LAN 23/telnet 접근을 차단한다. "
  "③ 평문 HTTP 업데이트 확인 경로와 telnet(23) 연결·비정상 아웃바운드 로그가 있는지 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-156603 (TOTOLINK X6000R cloudupdate_check 명령 주입, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156603"},
  {"label":"NVD — CVE-2026-156605 (TOTOLINK A3700R action=telnet 숨겨진 기능, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156605"},
  {"label":"HackMD — TOTOLINK X6000R cloudupdate_check Command Injection (공개 분석·PoC)","url":"https://hackmd.io/QLNWEETwQWun-jwpAey-4A"},
  {"label":"HackMD — TOTOLINK A3700R action=telnet Hidden Functionality (공개 분석·PoC)","url":"https://hackmd.io/3KIqxxewQSeF9JNKjOlxRg"},
  {"label":"GitHub Security Advisory — GHSA-3vjf-x6xv-c8h4 (CVE-2026-156603)","url":"https://github.com/advisories/GHSA-3vjf-x6xv-c8h4"},
  {"label":"GitHub Security Advisory — GHSA-xm8c-p38r-6fg4 (CVE-2026-156605)","url":"https://github.com/advisories/GHSA-xm8c-p38r-6fg4"},
 ],
)

# 35 [보완] REALITY (일본 아바타 라이브 스트리밍 앱) — 사용자 ID 최대 700만 개
add(
 id="2026-12-22-reality-avatar-livestream-app-unauthorized-access-7m-user-ids-backfill",
 category="global", severity="medium",
 severityLabel="[보완] ITmedia 12/22 12:53 KST·REALITY 공지 12/22 · 日 아바타 라이브 스트리밍 앱 'REALITY' 12/21 14~19시 서버 침해→차단, 23:30~22일 00:30 '새로운 수법'으로 재침해 · 사용자 ID 최대 700만 788개·단말 식별정보 13만 6,517·구매 코인 수 4만 4,818·앱 내 사용자명 1만 1,155개 노출 가능 · 이름·주소·전화·계좌·카드 유출 흔적 없음 · 긴급 점검 2~3일",
 pocStatus="na",
 pocLabel="REALITY 공지(2026-12-22, reality.inc/news/000596/) · ITmedia 2026-12-22 12:53 KST · TechnoEdge 14:52 KST · MediaDogs 12:16 KST · 누적 다운로드 2,000만 이상 · 12/23~25 크리스마스 이벤트 앞 중단",
 title="[보완] 日 아바타 라이브 앱 'REALITY' 이틀 연속 침해…사용자 ID 최대 700만 개 노출, 긴급 중단",
 summary=(
  "일본 아바타 라이브 스트리밍 앱 **REALITY**(그리 홀딩스 자회사)가 12월 21~22일 **이틀에 걸쳐 두 번** 외부 침해를 받아 **사용자 ID 최대 7,000,788개** 등이 열람되거나 유출됐다고 12월 22일 밝혔다(ITmedia 12/22 12:53 KST, REALITY 공지). 현재 긴급 점검으로 서비스가 중단돼 있으며 복구까지 2~3일이 걸릴 것으로 예상된다.\n\n"
  "**경위** — 1차 침해는 **12월 21일 14~19시(일본시간)** 서버 무단 접근으로, 회사가 차단했다. 같은 날 **23:30분경~22일 00:30분경** '새로운 수법'으로 인프라에 다시 침입했고, 대응 후 조사에서 추가 유출이 확인됐다.\n\n"
  "**확인된 노출 항목(항목별 중복 제거 최대 계정 수)** — 사용자 ID **7,000,788**, 단말 식별정보 136,517, 구매한 코인 수 44,818, 앱 내 사용자명 11,155. 회사는 **이름·주소·전화번호·계좌·신용카드 정보가 열람된 흔적은 없다**고 밝혔다. 비밀번호·이메일 주소는 유출·안전 어느 쪽으로도 언급되지 않았고 비밀번호 변경 안내도 없다.\n\n"
  "**영향·맥락** — REALITY는 누적 다운로드 2,000만 건 이상의 VTuber·아바타 스트리밍 앱이다. 12월 23~25일 공식 크리스마스 이벤트를 앞두고 서비스가 멈췄다. 침입 경로·행위자·두 침해의 동일 주체 여부는 공개되지 않았다."
 ),
 pocDetail=(
  "확인된 것: REALITY 공지(2026-12-22, reality.inc/news/000596/), ITmedia 2026-12-22 12:53 KST·TechnoEdge 14:52 KST·MediaDogs 12:16 KST, 12/21 14~19시 1차 서버 무단 접근·차단, 12/21 23:30~22일 00:30 2차 '새로운 수법' 침해, 노출 항목 최대치(사용자 ID 7,000,788·단말 식별정보 136,517·구매 코인 수 44,818·앱 내 사용자명 11,155), 이름·주소·전화번호·계좌·신용카드 열람 흔적 없음, 긴급 점검 2~3일 예정·12/23~25 크리스마스 이벤트 앞 중단, 누적 다운로드 2,000만 이상.\n"
  "확인되지 않은 것: 침입 경로·취약점, 행위자·동일 주체 여부, 비밀번호·이메일 주소 노출 여부, 국가별 피해 규모, 이용자별 대상 확인 방법."
 ),
 action=(
  "① REALITY를 쓰고 있다면 REALITY를 사칭한 메일·메시지의 링크를 누르지 말고 ID·비밀번호를 입력하지 않는다. "
  "② 사용자 ID·앱 내 사용자명이 노출됐을 수 있으니 다른 서비스에서 같은 닉네임·ID를 쓰고 있다면 추가 확인을 요구하는 연락·비밀번호 재설정 요청을 주의한다. "
  "③ 서비스 재개 시점과 후속 공지는 공식 X·홈페이지에서 확인한다."
 ),
 links=[
  {"label":"REALITY — 【重要】緊急メンテナンスの実施および不正アクセスによる情報流出に関するお知らせ (2026-12-22)","url":"https://reality.inc/news/000596/"},
  {"label":"ITmedia NEWS — 「REALITY」に不正アクセス、ユーザーID最大700万件など閲覧・流出 (2026-12-22 12:53)","url":"https://www.itmedia.co.jp/news/article/2612/22/2000004282/"},
  {"label":"テクノエッジ — REALITYに不正アクセス、ユーザーID最大700万788件が流出 (2026-12-22 14:52)","url":"https://www.techno-edge.net/article/2026/12/22/6104.html"},
 ],
)

# 36 호주 건강보험 nib — 약 6만 명 (ASX 공시, 15:48 KST)
add(
 id="2026-12-22-nib-australia-health-insurer-60000-policyholders-data-breach",
 category="global", severity="medium",
 severityLabel="ASX 공시 12/22 · 호주 건강보험 nib 내부 문서저장소 무단 접근, 2020~2021년 회원 약 6만 명 이름·생년월일·고객번호·연락처 노출 가능 · 별개 기술 공급사 지원 티켓 시스템서 GU Health 회원 50명 미만 이름·생년월일·연락처, 일부는 청구·은행 정보 가능 · 2건 모두 봉쇄·무관, 피해자 우선 통지",
 pocStatus="na",
 pocLabel="nib ASX 공시(2026-12-22) · CyberSIXT 2026-12-22 06:48 UTC(15:48 KST) 보도 · FY2026 계약자 1,133,808명·피보장 1,952,948명 · 전주 World Nomads 침해 확인",
 title="호주 건강보험 nib, 내부 문서저장소 침해…회원 약 6만 명 이름·생년월일·연락처 노출",
 summary=(
  "호주 건강보험사 **nib** 이 내부 문서저장소에 무단 접근이 있었다고 12월 22일 호주증권거래소(ASX)에 공시했다. **2020~2021년** 회원 약 **6만 명**의 이름·생년월일·고객번호·연락처가 포함된 자료가 영향을 받았을 수 있다.\n\n"
  "**두 번째 사고** — 같은 공시에서 nib는 기술 공급사 중 한 곳의 **지원 티켓 시스템** 침해로 GU Health(기업 건강보험) 회원 **50명 미만**의 기록이 노출될 수 있다고 밝혔다. 2017~2022년 데이터로, 일부는 **청구 정보나 은행 정보**가 포함될 수 있다. nib는 두 사고가 **서로 무관하며 이미 통제됐다**고 설명했다.\n\n"
  "**맥락** — nib는 2026 회계연도 기준 보험계약자 113만 3,808명, 피보장 인원 195만 2,948명을 둔 호주 대형 건강보험사다. 지난주 9월 매각한 여행자보험 자회사 월드 노매즈(World Nomads) 침해를 확인한 지 일주일 만이다. nib는 영향 회원에게 우선 통지하고 외부 사이버 전문가를 투입했다고 밝혔다."
 ),
 pocDetail=(
  "확인된 것: nib ASX 공시(2026-12-22), CyberSIXT 2026-12-22 06:48 UTC(15:48 KST) 보도, 내부 문서저장소 무단 접근(2020~2021년 회원 약 6만 명 이름·생년월일·고객번호·연락처, 일부 기업 nib 기록), 기술 공급사 지원 티켓 시스템의 GU Health 회원 50명 미만(2017~2022년, 일부 청구·은행 정보 가능), 두 사고 무관·통제 완료, 핵심 운영 시스템·NDIS 사업 영향 없음, 우선 통지·외부 전문가 투입, 2026 회계연도 계약자 1,133,808명·피보장 1,952,948명, 전주 World Nomads 침해 확인.\n"
  "확인되지 않은 것: 침입 경로·행위자, 전체 영향 인원(가족·동반 피보장자 포함 여부), 공급사 이름, 국내 연관 여부."
 ),
 action=(
  "① nib 또는 GU Health 가입자라면 가입 시 제공한 이름·생년월일·연락처를 언급하는 보험금 청구·환급·보험료 조정 사칭 연락에 주의하고 공식 앱·번호로 확인한다. "
  "② 호주 건강보험·의료 데이터를 다루는 기업은 문서저장소와 레거시 지원 티켓 시스템의 접근 권한을 재점검하고 불필요한 개인정보 보관을 줄인다."
 ),
 links=[
  {"label":"CyberSIXT — nib data breach: 60,000 policyholders' details accessed (2026-12-22)","url":"https://cybersixt.com/originals/nib-data-breach"},
  {"label":"nib — ASX 공시 (2026-12-22)","url":"https://cdn-api.markitdigital.com/apiman-gateway/ASX/asx-research/1.0/file/2924-03177817-2A1718478"},
 ],
)

# 37 [보완] Movable Type 긴급 패치 4건 — CVE-2026-144980 실제 공격, CVE-2026-139968 무인증 RCE 9.8
add(
 id="2026-12-22-movable-type-cve-2026-144980-exploited-cve-2026-139968-unauth-rce-9-8-backfill",
 category="vuln", severity="critical",
 severityLabel="[보완] Six Apart 공지 12/22 11:00 KST·JVN JVN87281170 · Movable Type 9.3.3·9.0.13·8.8.9(Premium 9.3.3·9.0.13·2.21) 긴급 패치 4건 · CVE-2026-144980(Data API 목록 요청으로 숨김 정보 열람, CVSS 7.5) 실제 공격 관측 · CVE-2026-139968(Listing Framework 무인증 Perl 코드 실행, CVSS 9.8) · 9.3.2·9.0.12·8.8.8 이하(5.1까지) 영향, 8.0 계열 EOL로 미패치",
 pocStatus="exploited",
 pocLabel="Six Apart 일본 공지 2026-12-22 11:00 JST · movabletype.org MT 9.3.3 릴리스 · JVN JVN87281170 · CVE-2026-144980 공격 관측(CVSS 7.5)·CVE-2026-139968(CVSS 9.8)·CVE-2026-150519(5.3)·CVE-2026-154040(7.3) · mt-data-api.cgi 접근 로그 점검 권고 · CyberSIXT 12/22 03:49 UTC",
 title="[보완] Six Apart, Movable Type 긴급 패치 4건…CVE-2026-144980 실제 공격 확인·무인증 Perl RCE(9.8) 포함",
 summary=(
  "**Six Apart** 가 12월 22일 Movable Type 긴급 보안 업데이트를 냈다. 4개 결함 가운데 **CVE-2026-144980은 이미 실제 공격에 악용된 것이 관측됐고**, **CVE-2026-139968은 로그인 없이 서버에서 Perl 코드를 실행(무인증 RCE)** 할 수 있어 **CVSS 3.1 9.8** 로 평가됐다.\n\n"
  "**영향·수정** — Movable Type **9.3.2·9.0.12·8.8.8 이하**(지원 종료 버전은 5.1까지 영향), Movable Type Premium **9.3.2·9.0.12·2.20 이하**가 영향을 받는다. 수정판은 **9.3.3·9.0.13·8.8.9**, Premium **9.3.3·9.0.13·2.21**다. **8.0 계열은 11월 5일 지원 종료로 수정판이 없다**. 12월 1일 다른 취약점(CVE-2026-125615 등)으로 업데이트한 사이트도 이번 영향 목록에 포함돼 다시 올려야 한다. Movable Type Cloud는 이미 일괄 패치됐고 MovableType.net은 영향이 없다.\n\n"
  "**4개 결함** — CVE-2026-144980(CVSS 7.5) Data API 목록 요청이 숨김 정보를 반환해 공격 관측, CVE-2026-139968(9.8) Listing Framework 무인증 Perl 코드 실행, CVE-2026-150519(5.3) 비밀번호 재설정 메일 문구 삽입, CVE-2026-154040(7.3) Listing Framework SQL 주입.\n\n"
  "**점검** — Six Apart는 자체 운영 고객에게 웹 접근 로그에서 `mt-data-api.cgi`에 대한 의심스러운 요청을 확인하라고 권고했다. 공격 시작 시점·요청 패턴·피해 사이트 수는 비공개다."
 ),
 pocDetail=(
  "확인된 것: Six Apart 일본 공지(2026-12-22 11:00 JST), movabletype.org MT 9.3.3 릴리스 노트, JVN JVN87281170, 영향 Movable Type 9.3.2·9.0.12·8.8.8 이하(5.1까지)·Premium 9.3.2·9.0.12·2.20 이하, 수정 9.3.3·9.0.13·8.8.9·Premium 9.3.3·9.0.13·2.21, 8.0 계열 11/5 지원 종료로 미패치, CVE-2026-144980(Data API 숨김 정보 노출, CVSS 7.5, 실제 공격 관측)·CVE-2026-139968(Listing Framework 무인증 Perl 코드 실행, CVSS 9.8)·CVE-2026-150519(5.3)·CVE-2026-154040(7.3), Movable Type Cloud 일괄 패치·MovableType.net 미영향, mt-data-api.cgi 접근 로그 점검 권고, CyberSIXT 2026-12-22 03:49 UTC(12:49 KST) 보도.\n"
  "확인되지 않은 것: 공격 시작 시점·요청 패턴·피해 사이트 수, 공개 PoC(익스플로잇 코드), 국내 사용 기관."
 ),
 action=(
  "① Movable Type 9.3.2·9.0.12·8.8.8 이하 또는 Premium 9.3.2·9.0.12·2.20 이하를 쓰면 9.3.3·9.0.13·8.8.9(Premium 9.3.3·9.0.13·2.21)로 즉시 업데이트한다. "
  "② 8.0 계열(지원 종료)은 8.8.9 이상으로 이전하거나 Data API를 비활성화한다. "
  "③ 웹 접근 로그에서 `mt-data-api.cgi`에 대한 비정상 목록 요청·대량 조회를 확인하고, 노출됐을 수 있는 내부 정보의 접근 권한을 재점검한다."
 ),
 links=[
  {"label":"Six Apart (일본) — Movable Type 緊急アップデートのお知らせ (2026-12-22 11:00)","url":"https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html"},
  {"label":"JVN — JVN#87281170 Movable Type の複数の脆弱性","url":"https://jvn.jp/en/jp/JVN87281170/index.html"},
  {"label":"Movable Type — Movable Type 9.3.3 released (2026-12-22)","url":"https://movabletype.org/news/2026/12/mt-933-released.html"},
 ],
)

# 38 [보완] 손해보험재팬(i-entry) — 최대 2,757만 건 유출 가능
add(
 id="2026-12-22-sompo-japan-scala-i-entry-27-57-million-records-breach-backfill",
 category="global", severity="high",
 severityLabel="[보완] 손해보험재팬 12/21 제2보·ITmedia 12/21 19:30 KST · 위탁처 스칼라커뮤니케이션즈 설문시스템 'i-entry' 12/4 03:28~18:11 JST 침해(8개사) · 계약자명·연락처·생년월일·증권번호 등 분류별 최대치 합산 최대 2,757만 건(중복·인원 수 아님) · 은행계좌·신용카드·마이넘버 유출 미확인 · 10월 'i-ask' 침해에 이어 같은 업체 두 번째 사고",
 pocStatus="na",
 pocLabel="손해보험재팬 제2보 공지(2026-12-21, 20261221_1.pdf) · ITmedia 2026-12-21 19:30 JST · eSecurityPlanet 12/21 · 스칼라커뮤니케이션즈 i-entry 공지(12/8) · 12/4 03:28~18:11 JST 침입, 8개 이용 기업 공용 DB 유출",
 title="[보완] 日 손해보험재팬, 위탁 설문시스템 침해로 최대 2,757만 건 유출 가능…같은 업체 두 번째 사고",
 summary=(
  "일본 **손해보험재팬(Sompo Japan)** 이 위탁처 **스칼라커뮤니케이션즈**의 설문·폼 시스템 **'i-entry'** 침해로 고객 정보가 유출됐을 가능성을 12월 21일 제2보로 공개했다(ITmedia 12/21 19:30 KST). 회사가 밝힌 분류별 최대치를 단순 합산하면 **약 2,757만 건**이지만, **중복이 포함돼 있어 사람 수는 아니다**.\n\n"
  "**경위** — 스칼라커뮤니케이션즈는 **12월 4일 03:28~18:11(일본시간)** 제3자가 i-entry 웹서버에 악성 프로그램을 설치해 공용 DB 서버에서 데이터를 빼갔다고 밝혔다(8개 이용 기업 환경). 손해보험재팬은 12월 7일 1보를 낸 뒤 조사 결과를 이번에 공개했다.\n\n"
  "**유출 가능 내역(최대)** — 계약자명·연락처·생년월일·증권번호 **1,162만 건**, 계약자명·연락처·증권번호 239만 건, 피보험자명·연락처·증권번호 228만 건, 자유기술 설문 답변 포함 96만 건(건강 관련 정보 포함 가능), 증권번호 불명 62만 건, 증권번호만 또는 생년월일 포함 970만 건 등. **현·퇴직 임직원**의 사내 설문 답변·사번·이름·이메일도 포함될 수 있다. 은행계좌·신용카드·마이넘버 유출은 확인되지 않았고, 자사 시스템 침입이나 정보 공개·악용 정황도 없다.\n\n"
  "**맥락** — 같은 업체의 FAQ 시스템 'i-ask'가 10월에 침해돼 손해보험재팬 고객 약 6만 건이 유출됐었다. 회사는 재발 방지를 요구했지만 두 번째 사고를 막지 못했다. 대상 고객은 개별 통지하며, 증권번호를 아는 사칭 전화·메일에 주의하라고 당부했다."
 ),
 pocDetail=(
  "확인된 것: 손해보험재팬 제2보 공지(2026-12-21, 20261221_1.pdf), ITmedia 2026-12-21 19:30 JST·eSecurityPlanet 12/21, 스칼라커뮤니케이션즈 i-entry 침해(12/4 03:28~18:11 JST, 웹서버 악성 프로그램·공용 DB 유출, 8개 이용 기업, 12/8 공지), 손해보험재팬 12/7 1보·12/21 제2보, 분류별 최대치 합산 약 27,573,000건(사람 수·중복 미제거), 10월 i-ask 침해(약 6만 건)에 이어 두 번째, 은행계좌·신용카드·마이넘버 유출 미확인, 자사 시스템 침입·공개·악용 미확인, 대상 고객 개별 통지 방침.\n"
  "확인되지 않은 것: 실제 유출 건수·고유 인원, 침입 경로·행위자, 공개·거래 유통 여부, 국내 연관 여부."
 ),
 action=(
  "① 손해보험재팬·손보 계열 보험에 가입했다면 증권번호·이름·생년월일을 언급하는 전화·메일이라도 곧바로 응하지 말고 공식 사고 안내 페이지의 전용 창구로 확인한다. "
  "② 청구·설문·보험료 환급을 사칭한 링크·파일을 열지 않는다. "
  "③ 기업은 설문·폼 등 위탁 서비스에 고객 정보를 최소로 넘기고, 위탁처의 재침해 여부와 보관 범위를 점검한다."
 ),
 links=[
  {"label":"損害保険ジャパン — 外部委託先システムへの不正アクセスによるお客さま情報の漏えいについて（第２報）(2026-12-21)","url":"https://www.sompo-japan.co.jp/-/media/SJNK/files/news/2026/20261221_1.pdf"},
  {"label":"ITmedia NEWS — 損保ジャパン、顧客情報など最大2757万件漏えいか (2026-12-21 19:30)","url":"https://www.itmedia.co.jp/news/article/2612/21/2000004258/"},
  {"label":"eSecurityPlanet — Sompo Japan Vendor Breach: Up to 27.57M Records at Risk (2026-12-21)","url":"https://www.esecurityplanet.com/threats/news-sompo-japan-vendor-breach-apac-japan/"},
 ],
)

# 39 [보완] 日 마이나포털 전자신청 시스템 무단 접근·신청 중단
add(
 id="2026-12-22-japan-digital-agency-myna-portal-electronic-applications-suspended-backfill",
 category="global", severity="medium",
 severityLabel="[보완] 日 디지털청 12/22 후루카와 디지털대신 공표(ANN·교도)·CyberSIXT 12/22 11:50 KST · 12/19 전자신청 시스템 무단 접근 탐지→당일 신청 중단 · 이사·각종 수속·전자신청·공금 계좌 등록/변경, 여권·연금·전자호적·운전면허 본적지 변경 중단(12/20 01:00~12/23 12:00 UTC 예정) · 원인·영향·개인정보 유출 여부 조사 중",
 pocStatus="na",
 pocLabel="일본 디지털청 후루카와 도시하루 디지털대신 2026-12-22 기자회견(ANN·교도 보도) · 마이나포털 공지·상태페이지(중단 12/20 01:00~12/23 12:00 UTC 예정) · 니가타시·가라쓰시 공지 · CyberSIXT 2026-12-22 02:50 UTC(11:50 KST) 보도",
 title="[보완] 日 마이나포털 전자신청 시스템 무단 접근…이사·여권·연금 등 온라인 신청 사흘째 중단",
 summary=(
  "일본 디지털청이 **마이나포털(마이넘버카드 이용자용 정부 온라인 창구)** 의 **전자신청 시스템**에 무단 접근이 있었다고 12월 22일 공개했다. 후루카와 도시하루 디지털상이 기자회견에서 밝혔으며, 침입은 **12월 19일** 탐지돼 당일 서비스가 중단됐다(ANN·교도, CyberSIXT 12/22 11:50 KST).\n\n"
  "**중단 서비스** — 이사·각종 수속·전자신청과 공금 수령 계좌 등록·변경, 여권·연금 신청, 전자호적 증명서, 운전면허 본적지 변경 등이 12월 20일 01:00 UTC부터 12월 23일 12:00 UTC까지(예정) 이용할 수 없다. 니가타시 등 지자체에도 관련 신청 접수 중단·오류가 공지됐다.\n\n"
  "**현황** — 디지털청은 원인과 영향 범위를 조사 중이며 **개인정보 유출 여부도 아직 확인되지 않았다**. 침입 경로, 접근 지속 기간, 행위자, 이미 제출된 신청 정보의 열람·복사 여부는 발표되지 않았다. 19일 침해를 탐지하고 사흘 뒤에야 공식 확인됐다.\n\n"
  "**맥락** — 마이넘버카드 기반 행정 서비스의 핵심 창구가 멈춘 사안으로, 지자체 대면 창구 이용이 일시 늘고 있다."
 ),
 pocDetail=(
  "확인된 것: 디지털청 후루카와 디지털대신 2026-12-22 기자회견(ANN·교도 보도), 마이나포털 공지·상태페이지(서비스 중단 12/20 01:00 UTC~12/23 12:00 UTC 예정), 12/19 전자신청 시스템 무단 접근 탐지·당일 중단, 중단 대상(이사·각종 수속·전자신청·공금 수령 계좌 등록/변경, 여권·연금·전자호적·운전면허 본적지 변경), 니가타시·가라쓰시 등 지자체 공지, CyberSIXT 2026-12-22 02:50 UTC(11:50 KST) 보도.\n"
  "확인되지 않은 것: 개인정보 유출 여부·범위, 침입 경로·접근 기간, 행위자, 제출된 신청 데이터 열람·유출 여부, 서비스 정상 재개 시점."
 ),
 action=(
  "① 일본 마이나포털에서 이사·여권·연금 등 신청이 막혀 있으니 급한 절차는 지자체 대면 창구나 공식 안내를 통해 대체 경로를 확인한다. "
  "② 마이나포털·마이넘버카드를 사칭해 조사·확인을 이유로 링크나 인증번호를 요구하는 연락에 속지 않는다. "
  "③ 정부 클라우드·전자신청 시스템을 운영하는 기관은 접근 통제·로그 감시와 침해 탐지 이후 공표 체계를 점검한다."
 ),
 links=[
  {"label":"CyberSIXT — Myna Portal hack: Japan halts online government applications (2026-12-22)","url":"https://cybersixt.com/originals/myna-portal-hack"},
  {"label":"マイナポータル — お知らせ (myna.go.jp)","url":"https://myna.go.jp/html/info/index.html"},
  {"label":"デジタル庁 マイナポータル — 緊急メンテナンス等のお知らせ","url":"https://services.digital.go.jp/mynaportal/news/96fc338401379bd9d93d0/"},
 ],
)

# 40 [보완] 리드앤톡에듀 서버 침해 (데일리시큐 08:47)
add(
 id="2026-12-22-leadandtalk-edu-server-breach-member-info-backfill",
 category="incident", severity="low",
 severityLabel="[보완] 데일리시큐 12/22 08:47 KST · 리드앤톡에듀 11/25 외부 불법 접근→12/17 확인(22일 만) · 유출 관련 항목 아이디·회원 등급·이름·이메일·휴대전화·암호화된 비밀번호 6개 · 피해 인원·반출 여부·침입 경로 미공개 · 12/24 23:59까지 비밀번호 변경, 미변경 계정 접속 제한",
 pocStatus="na",
 pocLabel="데일리시큐 2026-12-22 08:47(김민권) · 리드앤톡 안내문 · 내외경제TV 보도(학습 사이트 회원 정보 파일 저장) · 12/24 23:59 비밀번호 변경 요청",
 title="[보완] 영어교육 플랫폼 리드앤톡 서버 침해…회원 6개 항목 유출 우려, 24일까지 비밀번호 변경",
 summary=(
  "영어교육·학습 프로그램 업체 **리드앤톡(Read&Talk)** 이 **11월 25일** 외부의 불법 접근으로 서버 침해사고가 발생했고 **12월 17일**(22일 뒤) 이를 확인해 회원에게 사과·안내했다(데일리시큐 12/22 08:47 KST).\n\n"
  "**유출 관련 항목(6개)** — 아이디, 회원 등급, 이름, 이메일, 휴대전화 번호, **암호화된 비밀번호**. 회원에 따라 항목이 다를 수 있다. 전체 피해 회원 수, 실제 외부 반출 여부, 구체적 침입 경로, 비밀번호 암호화 방식은 공개되지 않았다.\n\n"
  "**조치** — 회사는 **12월 24일 23:59**까지 비밀번호를 변경하라고 요청했고, 기한 안에 바꾸지 않은 계정은 이후 학습 프로그램 접속을 제한한다. 새 비밀번호는 8~20자 영문·숫자·특수문자를 모두 포함해야 하며 기존 비밀번호·아이디·휴대전화 번호는 쓸 수 없다.\n\n"
  "**맥락** — 학생과 교육센터 원장·강사가 함께 쓰는 학습 서비스라 미성년자 정보 포함 여부도 확인이 필요한 사안이다. 내외경제TV는 회사 안내를 인용해 외부 공격자가 학습 사이트 회원 정보를 파일로 저장한 사실을 확인했다고 보도했다."
 ),
 pocDetail=(
  "확인된 것: 데일리시큐 2026-12-22 08:47(김민권) 보도, 리드앤톡 안내문, 11/25 외부 불법 접근·12/17 확인, 유출 관련 항목 6개(아이디·회원 등급·이름·이메일·휴대전화·암호화된 비밀번호), 12/24 23:59 비밀번호 변경 요청·미변경 계정 접속 제한, 내외경제TV 보도(학습 사이트 회원 정보 파일 저장, 홈페이지 회원 관련 여부 확인 중).\n"
  "확인되지 않은 것: 전체 피해 회원 수, 실제 외부 반출 여부, 침입 경로·취약점, 비밀번호 암호화 방식, 미성년자 정보 포함 여부, KISA·개보위 신고 여부."
 ),
 action=(
  "① 리드앤톡 계정이 있다면 12월 24일 23:59까지 비밀번호를 바꾸고, 같은 비밀번호를 쓴 다른 사이트도 함께 변경한다. "
  "② 리드앤톡을 사칭한 문자·전화·메일의 링크를 누르지 않는다. "
  "③ 자녀 등 학생 계정을 함께 관리하는 학부모는 계정 비밀번호와 로그인 기록을 확인한다."
 ),
 links=[
  {"label":"데일리시큐 — 영어교육 플랫폼 리드앤톡 해킹 사고…회원 개인정보 노출 우려 (2026-12-22 08:47)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210416"},
 ],
)

# 41 [보완] VShell 백도어 캠페인 (Fortinet 12/17, 데일리시큐 12/22 02:39)
add(
 id="2026-12-22-vshell-backdoor-dcn-dcme-720-tenda-ac18-campaign-backfill",
 category="global", severity="medium",
 severityLabel="[보완] FortiGuard Labs 12/17 보고서·데일리시큐 12/22 02:39 KST · CVE-2025-9387(DCN DCME-720)·CVE-2023-30135(Tenda AC18) 명령 주입 악용→Go 기반 RAT VShell 설치 · 10월부터 베트남·브라질·인도·남아공·인도네시아 5개국 정부·제조·건설·의료·MSSP 등 표적 · canary.sh가 아키텍처별 VShell/m12-agent 설치, /etc/rc.local TFTP 재설치로 부팅 지속 · 제조사 패치·감염 대수·행위자 미확인",
 pocStatus="exploited",
 pocLabel="FortiGuard Labs 2026-12-17 보고서(Vincent Li) · 데일리시큐 2026-12-22 02:39 보도 · CVE-2025-9387(DCN DCME-720 9.1.5.11)·CVE-2023-30135(Tenda AC18 v15.03.05.19) · 실제 공격 캠페인 관측 · IOC 도메인·IP·해시 5개 공개",
 title="[보완] VShell 백도어 캠페인…DCN 게이트웨이·Tenda 공유기 취약점 악용, 5개국 기업·기관 표적",
 summary=(
  "포티넷 **FortiGuard Labs** 가 12월 17일 공개한 보고서에서, 인터넷에 노출된 **DCN DCME-720 게이트웨이**와 **Tenda AC18 공유기**의 명령 주입 취약점을 악용해 Go로 작성된 원격접근 트로이목마 **VShell** 을 심는 캠페인을 분석했다(데일리시큐 12/22 02:39 KST).\n\n"
  "**대상·기간** — 10월부터 **베트남·브라질·인도·남아프리카공화국·인도네시아** 5개국을 겨냥했고, 기술·제조·건설·정부·MSSP·의료·물류·농업 분야가 표적에 포함됐다. 먼저 **CVE-2025-9387**(DCN DCME-720 9.1.5.11)을 익스플로잇하다가 **CVE-2023-30135**(Tenda AC18 v15.03.05.19, setUsbUnload의 deviceName 인자)로 전환했다. 이 Tenda 결함은 CVE-2018-14558 등 7개 CVE ID로도 추적되는 널리 퍼진 결함이다.\n\n"
  "**동작** — TFTP 서버(5[.]161[.]217[.]124)에서 받은 `canary.sh`가 CPU 아키텍처를 판별해 i386·x86_64·ARM·ARM64용 VShell(은닉 파일 `.m12`) 또는 MIPS용 `m12-agent`를 내려받아 실행하고, `/etc/rc.local`에 재설치 명령을 추가해 **부팅 때마다 재감염**되게 한다. 통신은 `snowgirl[.]zki[.]lol`·`ingest[.]zki[.]lol:8802`로 TLS를 사용한다. 바이너리는 Garble로 난독화됐고 AES-128 CBC 설정을 포함하며, **27개 명령**(파일 조작, 명령 실행, 스크린샷, 지속성, 메모리 내 플러그인, 데이터 유출, 타임스톰핑, 자기 삭제)과 내부망 HTTP/TCP/UDP 릴레이를 지원한다.\n\n"
  "**미확인** — 감염 기기 수, 행위자, 캠페인 지속 여부, 제조사 패치 여부는 공개되지 않았다."
 ),
 pocDetail=(
  "확인된 것: FortiGuard Labs 보고서(2026-12-17, Vincent Li), 데일리시큐 2026-12-22 02:39(KST) 보도, CVE-2025-9387(DCN DCME-720 9.1.5.11)·CVE-2023-30135(Tenda AC18 v15.03.05.19(6318_)_cn, setUsbUnload deviceName), 5개국 표적(베트남·브라질·인도·남아공·인도네시아), canary.sh→아키텍처별 VShell(.m12)/MIPS m12-agent, /etc/rc.local TFTP 재설치, C2 snowgirl[.]zki[.]lol·ingest[.]zki[.]lol:8802·5[.]161[.]217[.]124, Garble 난독화·AES-128 CBC 설정, 27개 명령, IOC 해시 5개.\n"
  "확인되지 않은 것: 감염 기기 수, 행위자·국가, 제조사 수정 펌웨어, 국내 피해 여부, 캠페인 지속 여부."
 ),
 action=(
  "① 인터넷에 관리 화면이 노출된 DCN DCME-720·Tenda AC18(및 Tenda AC 시리즈)은 관리 포트를 차단하고 펌웨어를 갱신하거나 장비를 교체한다. "
  "② 해당 기기의 `/etc/rc.local`에 TFTP로 `canary.sh`를 받는 항목이 있는지 확인하고, 있으면 격리·재설치한다. "
  "③ IOC 도메인·IP(`snowgirl[.]zki[.]lol`·`ingest[.]zki[.]lol`·`5[.]161[.]217[.]124`)와 VShell 파일 해시를 방화벽·EDR·NDR 차단 목록에 반영한다."
 ),
 links=[
  {"label":"FortiGuard Labs — From Edge Device to Backdoor: Inside a Multi-Architecture VShell Campaign (2026-12-17)","url":"https://www.fortinet.com/blog/threat-research/from-edge-device-to-backdoor-inside-multi-architecture-vshell-campaign"},
  {"label":"데일리시큐 — 공유기·네트워크 장비 취약점 악용하는 'VShell' 백도어 공격…5개국 기업·기관 표적 (2026-12-22 02:39)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210414"},
 ],
)

# 42 [보완] LastPass LimoLane 피싱 (마스터 비밀번호·OTP 실시간 중계)
add(
 id="2026-12-22-lastpass-limolane-phishing-master-password-otp-relay-backfill",
 category="global", severity="medium",
 severityLabel="[보완] BleepingComputer 12/22 01:01 KST·LastPass 12월 공지 · 'LimoLane' 피싱 캠페인(12/16 시작) · 탈취된 실제 메일함에서 비밀번호 변경·계정 복구·MFA 해제 등 가짜 보안 알림 발송 · 가짜 Cloudflare 확인 화면→my[.]lastpass[.]co[.]com 피싱 페이지, 마스터 비밀번호·OTP를 실제 LastPass 서비스로 실시간 중계 · DontCallMeBaby 키트 후속(중간 신뢰도), 계정 피해 여부 미확인",
 pocStatus="na",
 pocLabel="BleepingComputer 2026-12-21 11:01 ET(12/22 01:01 KST) · LastPass 공지 'limolane-phishing-campaign' · TIME 팀 분석 · 12/16 시작 · 탈취 메일 계정 발송 · 가짜 Cloudflare 확인 화면 · my[.]lastpass[.]co[.]com",
 title="[보완] LastPass 'LimoLane' 피싱…마스터 비밀번호·인증 코드를 실시간 중계",
 summary=(
  "**LastPass** 가 **'LimoLane'** 로 추적하는 새 피싱 캠페인을 경고했다(BleepingComputer 12/22 01:01 KST, LastPass 12월 공지). 마스터 비밀번호와 일회용 인증(MFA) 코드를 노린다.\n\n"
  "**수법** — 12월 16일쯤 시작된 이 캠페인은 LastPass의 정식 보안 알림처럼 보이는 메일을 보내는데, **탈취된 실제 이메일 계정**에서 발송돼 스팸 필터를 통과하기 쉽다. 비밀번호 변경·계정 복구·MFA 비활성화·긴급 접근 요청·무단 보관함 접근 등 가짜 알림을 흉내 낸다. 링크는 오래된 사업자 도메인 하위도메인을 거쳐 **가짜 Cloudflare 확인 화면**(브라우저 지문으로 분석 도구 차단)을 보여준 뒤, `my[.]lastpass[.]co[.]com`의 LastPass 로그인 화면처럼 꾸민 페이지로 이끈다. 이 페이지는 입력된 **마스터 비밀번호와 인증 코드를 실제 LastPass 서비스로 실시간 중계**한다.\n\n"
  "**맥락** — LastPass는 이 키트를 연초 차단한 'DontCallMeBaby' 키트의 후속으로 보며 같은 운영자로 **중간 신뢰도**로 귀속했다. 개인화된 1회용 링크, 클릭 추적, 동시 다중 로그인 시도를 지원한다. 실제 계정 피해 여부는 확인되지 않았다."
 ),
 pocDetail=(
  "확인된 것: BleepingComputer 2026-12-21 11:01 ET(12/22 01:01 KST) 보도, LastPass 공지 'limolane-phishing-campaign', 12/16 시작, 탈취된 실제 메일 계정에서 발송·가짜 보안 알림(비밀번호 변경·계정 복구·MFA 비활성화·긴급 접근·무단 보관함 접근), 오래된 차량임대·디지털 인쇄 사업자 도메인 하위도메인, 가짜 Cloudflare 확인 화면, my[.]lastpass[.]co[.]com 피싱 페이지, 마스터 비밀번호·OTP 실시간 중계, DontCallMeBaby 후속(중간 신뢰도), 1회용 링크·클릭 추적·동시 로그인 시도.\n"
  "확인되지 않은 것: 실제 피해 계정 수·침해 성공 여부, 행위자 신원, 국내 이용자 피해."
 ),
 action=(
  "① LastPass 보안 알림을 받으면 메일 속 링크를 누르지 말고 직접 lastpass.com에 접속해 확인한다. "
  "② 가능하면 FIDO2 보안 키·패스키 같은 피싱 내성 MFA로 바꾼다. "
  "③ 마스터 비밀번호나 인증 코드를 의심스러운 페이지에 입력했다면 다른 기기에서 비밀번호를 바꾸고 모든 활성 세션을 종료한 뒤 MFA 설정을 점검한다."
 ),
 links=[
  {"label":"BleepingComputer — LastPass warns of new phishing attacks targeting master passwords (2026-12-21)","url":"https://www.bleepingcomputer.com/news/security/lastpass-warns-of-new-phishing-attacks-targeting-master-passwords/"},
  {"label":"LastPass Blog — LimoLane phishing campaign","url":"https://blog.lastpass.com/posts/limolane-phishing-campaign"},
 ],
)

# 43 [후속] SC제일은행 236명 계좌정보 확보·출금 시도 + 개보위 우리은행 조사 착수
add(
 id="2026-12-22-sc-first-bank-236-accounts-withdrawal-attempt-pipc-woribank-probe-followup",
 category="incident", severity="medium",
 severityLabel="[후속] 뉴스1 12/22 11:35 KST(파이낸셜뉴스)·김형연 의원실 금융당국 제출자료 · 해커가 기존 유출 주민등록번호로 인터넷뱅킹 부가서비스 '출금계좌정보조회' 조회→고객 236명 인터넷뱅킹 ID·출금계좌 정보 확보 · 출금 거래 시도했으나 은행 주전산 검증에 차단 · 금감원 점검 예정 · 개보위, 12/18 신고 우리은행에 12/21 조사 착수(유출 1만 4,175건)",
 pocStatus="na",
 pocLabel="뉴스1(파이낸셜뉴스 2026-12-22 11:35) · 김형연 의원실 금융당국 제출자료 · SC제일은행 '자금이체 기능 없는 서비스·시험 시도 추정' · 우리은행 12/15 사고·12/18 신고·유출 1만 4,175건(직원 1만 3,437건·제휴 신청인 738건) · 개인정보위 12/21 조사 착수",
 title="[후속] SC제일은행 해커, 유출 주민번호로 236명 계좌정보 확보·출금 시도…주전산 검증에 차단",
 summary=(
  "**SC제일은행** 해킹 사고의 외부 공격자가 이미 유출된 주민등록번호를 이용해 인터넷뱅킹 정보 조회를 시도해 **고객 236명의 인터넷뱅킹 ID와 출금계좌 정보를 확보하고 출금까지 시도**한 것으로 확인됐다(뉴스1 12/22 11:35, 김형연 조국혁신당 의원실이 금융당국에서 제출받은 자료).\n\n"
  "**경위** — 해커는 영업점 방문 없이 기본계좌를 재설정할 수 있는 인터넷뱅킹 부가서비스 **'출금계좌정보조회'** 에 별도 본인인증이 없다는 점을 노렸다. 확보한 정보로 출금 거래까지 시도했으나 **은행 주전산시스템 검증 단계에서 차단**돼 실제 이체로 이어지지 않았다. 은행은 해당 서비스가 자금이체 기능은 없다며 시험 삼아 시도한 것으로 추정한다고 설명했고, 금감원도 점검에 나선다.\n\n"
  "**우리은행·개보위** — 우리은행 사고(12/15 발생, 12/18 신고, 총 1만 4,175건 중 직원 1만 3,437건·제휴서비스 신청인 738건)에 대해서는 **개인정보보호위원회가 신고 사흘 만인 12월 21일 조사에 착수**했다. 우리은행은 제휴사 API 포털 취약점을 이용해 계정 권한을 탈취당했고, 해당 서비스를 중단하고 원인·범위를 조사 중이다. 정진완 행장은 임직원에게 사과문을 보냈으며 피해신고센터 운영·금융안심보험 가입을 추진한다.\n\n"
  "**맥락** — 12월 21일 동아일보 단독으로 드러난 SC제일은행 사고 경위(12/13 18:03~23:40, 로그인 없는 관리자 서비스·메인프레임 확인 절차 부재)의 후속이다. 이번 자료로 정보 유출이 금융자산 탈취 시도까지 이어졌다는 점이 확인됐다."
 ),
 pocDetail=(
  "확인된 것: 뉴스1(파이낸셜뉴스 2026-12-22 11:35) 보도, 김형연 의원실 금융당국 제출자료, SC제일은행 공격자가 기존 유출 주민등록번호로 인터넷뱅킹 부가서비스 '출금계좌정보조회' 조회, 고객 236명 인터넷뱅킹 ID·출금계좌 정보 확보, 출금 거래 시도·주전산 검증 차단, SC제일은행 '자금이체 기능 없는 서비스·시험 시도 추정', 금감원 점검 예정, 개인정보위 12/21 우리은행 조사 착수(12/18 신고 사흘 만), 우리은행 12/15 발생·유출 1만 4,175건(직원 1만 3,437건·제휴 신청인 738건)·API 온라인 포털 취약점·정진완 행장 사과·피해신고센터·금융안심보험 추진, 12/21 동아일보 보도(12/13 18:03~23:40 침해) 후속.\n"
  "확인되지 않은 것: 출금 시도 금액·횟수, 악용되거나 유출된 추가 정보, 금감원·개보위 조사 결과, SC제일은행의 추가 침해 여부."
 ),
 action=(
  "① SC제일은행·우리은행 고객은 인터넷뱅킹 비밀번호를 변경하고 최근 로그인·부가서비스 조회 내역을 확인한다. "
  "② 은행을 사칭해 출금계좌 확인·안전계좌 이체 또는 앱 설치를 요구하는 전화·문자를 경계하고, 의심스러우면 은행 공식 번호로 확인한다. "
  "③ 금융사는 비대면 부가서비스에도 본인인증·요청자 확인 절차를 적용하고, 메인프레임 호출 권한을 재점검한다."
 ),
 links=[
  {"label":"파이낸셜뉴스(뉴스1) — [단독] SC제일은행 해커, 유출 주민번호로 계좌정보 빼내…출금까지 시도 (2026-12-22 11:35)","url":"https://www.fnnews.com/news/202612221135476286"},
 ],
)

items.extend(new_items)
with open(out, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(items), "items (+%d)" % len(new_items))
