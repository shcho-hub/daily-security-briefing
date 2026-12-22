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

# 44 명품 시계 롤렉스 — 한국로렉스 고객 개인정보 유출
add(
 id="2026-12-22-rolex-korea-customer-info-leak-swiss-hq-it-system",
 category="incident", severity="medium",
 severityLabel="보안뉴스 12/22 17:52 KST·연합뉴스 18:24·디지털데일리 16:36·피플워치 16:15 · 한국로렉스 12/22 '정보 침해사고 안내문', 이달 초 스위스 본사(Rolex SA)가 운영하는 일부 IT 시스템 무단 접근 · 유출 가능 항목 성명·생년월일·전화번호·주소·이메일 5개 · 비밀번호·은행·결제 정보 접근은 없음 · 개인정보보호위원회 신고·시스템 격리·인증정보 교체 · 피해 규모 미공개",
 pocStatus="na",
 pocLabel="보안뉴스 2026-12-22 17:52(KST)·연합뉴스 2026-12-22 18:24·디지털데일리 2026-12-22 16:36·피플워치 2026-12-22 16:15 · 한국로렉스 고객 안내문(12/22) · 개인정보보호위원회 접수 · 글로벌 롤렉스 침해는 12/18~19 Coronet·Blick·Le Temps·WatchPro 보도",
 title="명품 시계 롤렉스, 국내 고객 개인정보 유출…스위스 본사 운영 IT 시스템 무단 접근",
 summary=(
  "**스위스 시계 브랜드 롤렉스**의 한국법인 **한국로렉스**가 고객들에게 개인정보 유출 안내문을 보냈다(보안뉴스 12/22 17:52, 연합뉴스 12/22 18:24 KST). 이달 초 한국로렉스의 위탁을 받아 **스위스 본사(Rolex SA)** 가 운영하는 일부 IT 시스템에 신원 미상의 제3자가 무단 접근해 정보를 외부로 빼낸 사실이 확인됐다.\n\n"
  "**유출 범위** — 성명, 생년월일, 전화번호, 주소, 이메일 주소 등 5개 항목이 유출 가능 항목으로 안내됐다. 고객에 따라 실제영향을 받은 항목은 일부일 수 있다. 한국로렉스는 비밀번호와 은행·결제 정보에는 접근이 이뤄지지 않았다고 밝혔다. 국내 피해 고객 수, 구체적 유출 시점, 침입 경로, 감독기관 신고 시점은 공개되지 않았다.\n\n"
  "**글로벌 맥락** — 롤렉스의 사이버 침해는 12월 18~19일 해외 매체(Coronet·Blick·Le Temps·WatchPro) 보도를 통해 먼저 알려졌다. 영국 법인 안내문에는 이름·연락처 외에 SNS 프로필과 행사 운영 정보도 유출 가능 항목에 포함돼 국가별 안내 내용이 달랐다.\n\n"
  "**조치·주의** — 한국로렉스는 개인정보보호위원회 등 감독기관에 신고하고 시스템 격리, 인증 정보 교체, 외부 보안업체 협력 등 조치를 진행 중이다. 아직 정보 악용 징후는 확인되지 않았지만 롤렉스·한국로렉스를 사칭한 피싱·신원 도용·사기 가능성이 있어, 회사는 비밀번호·은행계좌·결제 정보를 절대 요구하지 않는다고 강조했다."
 ),
 pocDetail=(
  "확인된 것: 보안뉴스 2026-12-22 17:52(KST), 연합뉴스 2026-12-22 18:24, 디지털데일리 2026-12-22 16:36, 피플워치 2026-12-22 16:15, 한국로렉스 '정보 침해사고 안내문'(12/22), 이달 초 Rolex SA 운영 일부 IT 시스템 무단 접근, 유출 가능 항목 5개(성명·생년월일·전화번호·주소·이메일), 비밀번호·은행·결제 정보 미접근, 개인정보보호위원회 신고, 시스템 격리·자격 증명 교체·외부 보안업체 협력, 해외 보도(Coronet 12/18·Blick 12/19·Le Temps 12/19·WatchPro 12/19) 및 영국 법인 안내(SNS 프로필·행사 운영 정보 추가).\n"
  "확인되지 않은 것: 국내 피해 고객 수, 유출 시점·경로·행위자, 감독기관 신고 시점, 공격받은 시스템의 세부 용도, 국내 고객 구매 이력·보유 모델 노출 여부."
 ),
 action=(
  "① 롤렉스·한국로렉스를 사칭한 예상치 못한 이메일·전화·문자는 링크를 누르지 말고, 공식 홈페이지에서 확인한 번호로 진위를 확인한다. "
  "② '인기 모델 구매 기회·행사 초청·유출 보상'을 빙자한 연락에 주의하고, 비밀번호·계좌·결제 정보를 요구하면 응대하지 않는다. "
  "③ 피해가 발생하면 개인정보보호법에 따라 손해배상을 청구하거나 개인정보분쟁조정위원회에 분쟁조정을 신청할 수 있다."
 ),
 links=[
  {"label":"보안뉴스 — 명품 시계 롤렉스, 국내 고객 개인정보 유출... 본사 시스템 무단 접근 (2026-12-22 17:52)","url":"https://www.boannews.com/news/articleView.html?idxno=148181"},
  {"label":"연합뉴스 — 한국로렉스, 고객 개인정보 유출…본사 위탁 IT시스템 무단 접근 (2026-12-22 18:24)","url":"https://www.yna.co.kr/view/AKR20261222172200030"},
  {"label":"디지털데일리 — 명품시계 롤렉스, 해킹에 털렸다…한국 고객도 피해 대상 (2026-12-22 16:36)","url":"https://www.ddaily.co.kr/page/view/2026122216315575616"},
  {"label":"피플워치 — 명품 시계 롤렉스 해킹, 한국 고객도 영향권…생년월일·주소까지 유출 우려 (2026-12-22 16:15)","url":"https://www.peoplewatch.co.kr/article/view/ppw202612220016"},
 ],
)

# 45 [보완] 스마트카라 A/S 고객 개인정보 유출
add(
 id="2026-12-22-smartcara-as-customer-info-leak-official-notice-backfill",
 category="incident", severity="medium",
 severityLabel="[보완] 스마트카라 공지사항 12/21 17:57 게시(대표이사 이은지)·KPI뉴스 12/22 18:02 KST · 12/18 A/S 접수 관리 시스템 접속 정보 외부 노출→비인가 접근, 당일 유출 확인 · 대상 2022-01-01~2026-09-11 A/S 신청 고객 · 성함·휴대전화번호·우편번호·주소·A/S 문의 내용·처리 상태·신청일 유출 · 주민등록번호·결제정보는 미수집 · 피해 규모 미공개 · 개보위·KISA 신고, 기존 시스템 종료",
 pocStatus="na",
 pocLabel="스마트카라 공지사항(2026-12-21 17:57 게시, '개인정보 유출 사고에 대해 진심으로 사과드립니다') · KPI뉴스 2026-12-22 18:02(KST, 유태영) 보도 · 개인정보보호위원회·KISA 신고 완료 · 기존 A/S 접수 시스템 종료·DB 운영 중지",
 title="[보완] 스마트카라 A/S 고객 개인정보 유출…접속 정보 노출로 외부 접근, 2022년 이후 신청자 대상",
 summary=(
  "음식물처리기 업체 **스마트카라**가 12월 21일 홈페이지 공지사항에 **'[안내] 개인정보 유출 사고에 대해 진심으로 사과드립니다'** 를 게시하고, A/S 접수 관리 시스템에 외부의 비정상적인 접근이 발생해 일부 고객의 개인정보가 유출됐다고 밝혔다(KPI뉴스 12/22 18:02 KST 보도).\n\n"
  "**경위** — 회사는 12월 18일 **A/S 접수 관리 시스템의 접속 정보가 외부에 노출**되어 비인가 접근이 시작됐고, 같은 날 고객 정보가 외부로 유출된 사실을 확인했다고 설명했다. 즉시 노출된 접속 정보를 사용 중지·폐기하고 A/S 접수 시스템 운영을 중단했으며 외부 접속 차단, 고객 정보 DB 운영 중지로 추가 유출 가능성을 막았다.\n\n"
  "**유출 대상·항목** — **2022년 1월 1일부터 2026년 9월 11일까지** 스마트카라 A/S를 신청한 고객이 대상이다. 유출 항목은 성함, 휴대전화번호, 우편번호 및 주소, A/S 문의 내용, A/S 처리 상태, 신청일이다. 주민등록번호와 결제 정보(카드·계좌)는 A/S 접수 시 수집하지 않아 유출되지 않았고, 첨부 사진·영상도 현재까지 유출 정보에 포함되지 않았다. 다만 A/S 문의 내용란에 고객이 직접 적은 정보가 있으면 함께 유출됐을 수 있다. **피해 고객 수는 공개되지 않았다.**\n\n"
  "**조치** — 개인정보보호위원회와 KISA에 신고를 마쳤고, 기존 A/S 접수 시스템은 재운영하지 않고 종료하며 관련 고객 정보는 법령에 따라 파기할 예정이다. 회사는 스마트카라를 사칭한 문자·전화·택배·A/S 안내에 주의하고, 출처가 불분명한 링크나 앱 설치 요청에 응하지 말 것을 당부했다."
 ),
 pocDetail=(
  "확인된 것: 스마트카라 공지사항(2026-12-21 17:57 게시, 대표이사 이은지), KPI뉴스 2026-12-22 18:02(KST) 보도, 2026-12-18 접속 정보 외부 노출·비인가 접근 시작 및 유출 확인, 유출 대상 2022-01-01~2026-09-11 A/S 신청 고객, 유출 항목(성함·휴대전화번호·우편번호·주소·A/S 문의 내용·처리 상태·신청일), 주민등록번호·결제 정보 미수집, 첨부 사진·영상 미포함(현재까지), 개인정보보호위원회·KISA 신고 완료, 시스템 종료·DB 중지·증거 보존.\n"
  "확인되지 않은 것: 실제 피해 고객 수, 유출된 접속 정보의 출처·유출 경로, 문의 내용에 포함된 민감 정보 범위, 외부 반출 확인 여부."
 ),
 action=(
  "① 2022년 1월~2026년 9월 스마트카라 A/S를 신청했다면 스마트카라를 사칭한 문자·전화·택배·A/S 안내 사기에 주의한다. "
  "② 문의 내용란에 계좌·비밀번호 등 민감한 정보를 직접 적었다면 해당 정보의 노출 가능성을 점검하고 필요하면 변경한다. "
  "③ 유출 여부 조회·문의는 공지에 안내된 공식 창구와 고객센터(1800-9113)로만 확인한다."
 ),
 links=[
  {"label":"스마트카라 공지사항 — [안내] 개인정보 유출 사고에 대해 진심으로 사과드립니다 (2026-12-21 17:57)","url":"https://smartcara.com/board/free/read.html?no=77890&board_no=1"},
  {"label":"KPI뉴스 — 코웨이 이어 '스마트카라'도 개인정보 유출…이번엔 AS 고객 정보 (2026-12-22 18:02)","url":"https://kpinews.kr/newsView/1065596528887228"},
 ],
)

# 46 [NVD·GHSA] OpenWrt uhttpd ubus list 힙 손상 → root RCE (GHSA-788h-w5m4-j5xv, CVSS 9.8)
add(
 id="2026-12-22-openwrt-uhttpd-ubus-list-heap-corruption-ghsa-788h-w5m4-j5xv-root-rce-9-8",
 category="vuln", severity="critical",
 severityLabel="[NVD·GHSA] The Hacker News 12/22 17:51 KST·OpenWrt GHSA-788h-w5m4-j5xv(12/13, CVSS 3.1 9.8) · uhttpd 무인증 /ubus list 요청 힙 손상→root 명령 실행 · 2013년 이후 uhttpd-mod-ubus 포함 전 릴리스 영향 · 수정 uhttpd 2026.11.05~93b05e0b·OpenWrt 25.12.7 · 연구자가 25.12.6(armsr/armv8)서 root 실행 시연 · CVE 미부여, 공개 익스플로잇·실제 악용·KEV 없음",
 pocStatus="none",
 pocLabel="The Hacker News 2026-12-22 08:51 UTC(17:51 KST) · OpenWrt GHSA-788h-w5m4-j5xv(2026-12-13, CVSS 3.1 9.8 AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H, CWE-252·787) · OpenWrt 25.12.7 서비스 릴리스(12/20) · 보고자 jro-calif, OpenWrt 25.12.6 armsr/armv8에서 root 명령 실행 시연 · 독립 공개 익스플로잇·악용 보고·CISA KEV 없음·CVE 미할당",
 title="[NVD·GHSA] OpenWrt uhttpd 무인증 힙 손상→root RCE(GHSA-788h-w5m4-j5xv, CVSS 9.8)…2013년부터 영향, 25.12.7 패치",
 summary=(
  "**OpenWrt** 가 12월 20일 공개한 서비스 릴리스 **25.12.7** 에서 기본 웹 서버 **uhttpd** 의 크리티컬 취약점을 수정했다. 12월 22일 17:51(한국시간) The Hacker News가 보도했다.\n\n"
  "**취약점** — LuCI가 사용하는 ubus JSON-RPC 엔드포인트(`/ubus`, `uhttpd-mod-ubus` 제공)의 `list` 메서드는 인증 없이 응답한다. 같은 객체 경로를 여러 번 지정한 `list` 요청으로 응답이 libubox blob 버퍼 상한(16MiB)까지 커지게 하면, uhttpd가 중첩 테이블 추가 실패를 확인하지 않고 닫으면서 버퍼 밖에 쓰기가 발생해 **힙이 손상**된다. **GHSA-788h-w5m4-j5xv, CVSS 3.1 9.8**(AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H). uhttpd HTTP/HTTPS 리스너에 닿을 수 있는 누구나 자격증명 없이 트리거할 수 있고 최소한 uhttpd가 크래시한다. 보고자(jro-calif)는 **OpenWrt 25.12.6(armsr/armv8)** 에서 **root 권한 명령 실행**을 시연했다. 어드바이저리는 해당 익스플로잇이 그 빌드의 힙 레이아웃에 의존하지만 다른 빌드·아키텍처도 취약할 수 있다고 본다.\n\n"
  "**범위·패치** — 영향 코드는 2013년까지 거슬러 올라가 **uhttpd-mod-ubus를 포함한 모든 OpenWrt 릴리스**가 영향을 받는다. 수정은 uhttpd 커밋 `93b05e0`(패키지 버전 **2026.11.05~93b05e0b**), **OpenWrt 25.12.7 이후**와 11월 6일 이후 스냅샷 빌드다. 같은 릴리스에서 DoS(GHSA-p2hf-3hpj-hfpc, 7.5)와 힙 오버리드(GHSA-8m22-f4hp-hpp4, 3.7)도 수정됐다. **CVE 번호는 아직 부여되지 않았고**, 독립 공개 익스플로잇·실제 악용 보고·CISA KEV 등재는 없다.\n\n"
  "**우회·주의** — 기본 방화벽은 WAN에서 uhttpd 접근을 막으므로, 기본 설정에서는 LAN이나 웹 인터페이스에 접근 가능한 네트워크에서만 공격이 가능하다. 관리자 비밀번호 변경은 우회책이 되지 않는다(로그인 전에 도달). OpenWrt 24.10은 9월 지원 종료로 고유 수정 버전이 없어 25.12 전환이 필요하다."
 ),
 pocDetail=(
  "확인된 것: The Hacker News 2026-12-22 08:51 UTC(17:51 KST), OpenWrt GHSA-788h-w5m4-j5xv(2026-12-13, CVSS 3.1 9.8, CWE-252·CWE-787), OpenWrt 25.12.7 서비스 릴리스(2026-12-20), uhttpd 커밋 93b05e0·패키지 2026.11.05~93b05e0b, 영향 < 2026.11.05~93b05e0b(2013년 이후 모든 uhttpd-mod-ubus 포함 릴리스), /ubus list 응답 16MiB 상한 초과 시 힙 OOB 쓰기, 보고자 jro-calif의 25.12.6 armsr/armv8 root 명령 실행 시연, 우회책(방화벽·바인딩 제한·uhttpd 중지·ubus_prefix 제거), 같은 릴리스의 GHSA-p2hf-3hpj-hfpc(7.5)·GHSA-8m22-f4hp-hpp4(3.7), CVE 미할당, 악용·KEV 없음.\n"
  "확인되지 않은 것: 다른 아키텍처·빌드에서의 실전 익스플로잇 코드, 실제 공격 사례, 국내 OpenWrt 사용·노출 규모, CVE 번호(할당 대기)."
 ),
 action=(
  "① OpenWrt 라우터를 25.12.7 이상(또는 uhttpd 패키지 2026.11.05~93b05e0b 이상)으로 업데이트한다. "
  "② 즉시 업데이트가 어려우면 웹 인터페이스(LuCI)를 신뢰할 수 있는 호스트·네트워크에서만 접근하도록 방화벽·바인딩을 제한하거나, 불필요하면 `service uhttpd stop; service uhttpd disable`로 중지하고 SSH로 관리한다. "
  "③ 24.10 등 지원 종료 버전은 25.12로 업그레이드하고, WAN·외부에 관리 인터페이스가 노출된 장비를 점검한다."
 ),
 links=[
  {"label":"The Hacker News — OpenWrt Patches 13-Year-Old Router Web Interface Flaw That Can Give Attackers Root Access (2026-12-22)","url":"https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html"},
  {"label":"GitHub Advisory — uhttpd: unauthenticated heap corruption in the ubus list method allows remote code execution as root (GHSA-788h-w5m4-j5xv)","url":"https://github.com/openwrt/uhttpd/security/advisories/GHSA-788h-w5m4-j5xv"},
  {"label":"OpenWrt announce — OpenWrt 25.12.7 - Service Release (2026-12-20)","url":"https://lists.openwrt.org/pipermail/openwrt-announce/2026-December/000092.html"},
  {"label":"OpenWrt — 25.12.7 changelog","url":"https://openwrt.org/releases/25.12/changelog-25.12.7"},
  {"label":"openwrt/uhttpd — fix commit 93b05e0 (ubus: keep ubus list response encoding within encodable bounds)","url":"https://github.com/openwrt/uhttpd/commit/93b05e0b65d91c23c5aa8fdde378df1f174ec71d"},
 ],
)

# 47 Kaspersky — Coruna·DarkSword iPhone 익스플로잇 키트 캠페인
add(
 id="2026-12-22-kaspersky-coruna-darksword-iphone-exploit-kits-crypto-theft-instagram-telegram-hijack",
 category="global", severity="high",
 severityLabel="Kaspersky GReAT 12/21·Help Net Security 12/22 18:38 KST · Coruna(iOS 13~17)+DarkSword(iOS 18) 익스플로잇 키트로 아이폰 제로클릭 감염 · 6개 가상자산 지갑(Coinbase·MetaMask·imToken·TokenPocket·TronLink·Trust Wallet) 표적·인스타그램·텔레그램 계정 탈취 확인 · 키체인·오디오·스크린샷·사진·클립보드 지속 수집 · 재부팅 전까지 동작, 현재 iOS는 패치됨",
 pocStatus="exploited",
 pocLabel="Kaspersky GReAT 보도자료·Securelist(2026-12-21) · Help Net Security 2026-12-22 09:38 UTC(18:38 KST) · 실제 캠페인에서 인스타그램·텔레그램 계정 탈취 확인 · Coruna는 Operation Triangulation 커널 익스플로잇 프레임워크의 후속 변종 · Apple 최신 iOS에서 패치 완료",
 title="카스퍼스키, 아이폰 'Coruna·DarkSword' 익스플로잇 키트로 가상자산·인스타·텔레그램 탈취 캠페인 확인",
 summary=(
  "**카스퍼스키 GReAT** 가 12월 21일, 12월 초부터 아이폰 사용자를 겨냥한 악성 캠페인을 발견했다고 발표했다(Help Net Security 12/22 18:38 KST). 과거 사이버 첩보용으로 쓰이던 익스플로잇 키트 **Coruna**(iOS 13~17)와 **DarkSword**(iOS 18)를 결합해 금전 탈취에 재활용한 사례다.\n\n"
  "**감염 방식** — 취약한 아이폰에서 악성 웹 콘텐츠가 로드되기만 하면 사용자가 링크를 누르지 않아도 감염된다(제로클릭). 카스퍼스키는 **인스타그램 앱 내부**에서 익스플로잇이 실행되는 것을 관찰했고, 소셜미디어 광고·공유 링크를 통해 유포됐을 가능성을 제시했지만 정확한 전달 경로는 미확인이다.\n\n"
  "**목표와 기능** — 주요 목표는 **Coinbase Wallet·MetaMask·imToken·TokenPocket·TronLink·Trust Wallet** 지갑의 비밀·자금 탈취이며 휴면 상태의 Tonkeeper 코드도 발견됐다. 카스퍼스키는 인스타그램과 텔레그램 계정이 실제로 탈취된 사례를 확인했다. 두 키트 모두 브라우저 익스플로잇 이후 **재부팅 전까지** 지속적으로 데이터를 수집하는 태스크 클라이언트를 심어 키체인·오디오·스크린샷·사진·클립보드·파일·기기·앱 메타데이터를 수집한다. DarkSword는 iOS 18에서 GPU 프로세스·미디어 재생 데몬을 거쳐 커널 권한을 얻고, 서버가 지정한 키체인 레코드를 복호화해 유출한다. 일부 버전은 미완성 상태로 디버그 로그·평문 지갑 기록을 남기기도 한다.\n\n"
  "**대응** — Coruna는 2023년 Operation Triangulation에 쓰인 커널 익스플로잇 프레임워크의 최신 변종이다. 애플은 최신 iOS 업데이트에서 관련 취약점을 패치했으므로 최신 버전 기기는 보호된다. 카스퍼스키는 **재부팅 후 iOS 업데이트 즉시 설치**, 고위험군 **Lockdown Mode** 활성화, 의심 기기에서 새 지갑 생성·자산 이전, 텔레그램·인스타그램 활성 세션 점검·종료를 권고한다."
 ),
 pocDetail=(
  "확인된 것: Kaspersky GReAT 보도자료·Securelist(2026-12-21), Help Net Security 2026-12-22 09:38 UTC(18:38 KST), Coruna(iOS 13~17)·DarkSword(iOS 18), 12월 초 발견, 악성 웹 콘텐츠 로드만으로 감염(제로클릭), 인스타그램 앱 내부 실행 관찰, 대상 지갑 6종+Tonkeeper 휴면 코드, 인스타그램·텔레그램 계정 탈취 확인, 키체인·오디오·스크린샷·사진·클립보드·파일 수집, 재부팅까지 지속, Coruna=Operation Triangulation 커널 프레임워크 후속 변종, Apple 최신 iOS 패치 적용.\n"
  "확인되지 않은 것: 피해 기기 수·피해액, 정확한 유포 경로, 행위자 신원, 국내 피해 여부, 패치 전 iOS 버전별 영향 범위."
 ),
 action=(
  "① 아이폰을 최신 iOS로 업데이트하고, 업데이트 전 기기는 재부팅해 메모리 내 악성코드를 끊는다. "
  "② 소셜미디어 앱 안의 낯선 링크·광고성 페이지를 열지 않는다. "
  "③ 오래된 iOS를 쓰다 최근 업데이트한 기기가 의심되면 새 기기에서 새 지갑을 만들어 자산을 옮기고, 텔레그램·인스타그램 보안 설정에서 활성 세션을 확인·종료한다. "
  "④ 고위험군은 Lockdown Mode를 켠다."
 ),
 links=[
  {"label":"Kaspersky — Kaspersky uncovers iPhone attacks using Coruna and DarkSword to steal cryptocurrency and hijack Instagram and Telegram accounts (2026-12-21)","url":"https://www.kaspersky.com/about/press-releases/kaspersky-uncovers-iphone-attacks-using-coruna-and-darksword-to-steal-cryptocurrency-and-hijack-instagram-and-telegram-accounts"},
  {"label":"Securelist — Coruna: updated Operation Triangulation exploit framework (2026-12-21)","url":"https://securelist.com/coruna-framework-updated-operation-triangulation-exploit/119228/"},
  {"label":"Help Net Security — Hackers use espionage-grade iPhone exploit kits to steal crypto, hijack social media accounts (2026-12-22 09:38 UTC)","url":"https://www.helpnetsecurity.com/2026/12/22/iphone-exploit-kits-coruna-darksword-crypto-theft/"},
  {"label":"Kaspersky Blog — Coruna and DarkSword hijack Instagram and Telegram accounts (2026-12-21)","url":"https://me-en.kaspersky.com/blog/coruna-darksword-iphone-social-media-hijacking/26899/"},
 ],
)

# 48 [개보위] CPO 정책 소통 간담회 — 5개 분야 20개 우선조치 긴급 점검
add(
 id="2026-12-22-pipc-cpo-private-public-policy-meeting-20-priority-actions-penalty-mitigation",
 category="global", severity="medium",
 severityLabel="[개보위] 개인정보위 보도자료 #1381·보안뉴스 17:37·뉴시스 16:33·ZDNet 16:30 KST · 40여 개 기업·공공기관 CPO 정책 소통 간담회(더그랜드롯데 서울) · 올해 1~11월 유출 신고 1,508건(민간 1,153·공공 355)으로 전년의 3.4배 · 5개 분야 20개 우선조치(구버전 API 삭제·미사용 계정 회수 등) 긴급 점검 · CEO 책임 아래 2027~2028년 이행계획, 예방투자는 과징금 감경(최대 40%) 고려",
 pocStatus="na",
 pocLabel="개인정보보호위원회 보도자료 #1381(2026-12-22, 자율보호정책과) · 보안뉴스 2026-12-22 17:37(KST)·뉴시스 16:33·ZDNet 16:30·아시아경제 16:35·이데일리 17:25 · 간담회 12/22 16:00 더그랜드롯데 서울",
 title="[개보위] '구버전 API 삭제·미사용 계정 회수' 20개 우선조치 긴급 점검…네카오 등 40개 기관 CPO 소통",
 summary=(
  "**개인정보보호위원회** 가 12월 22일 오후 4시 서울 중구 더그랜드롯데 서울에서 **40여 개 기업·공공기관 개인정보 보호책임자(CPO) 정책 소통 간담회**를 열고 유출 대응체계 강화 방안을 논의했다(보도자료 #1381). 민간 27곳(카카오·네이버·우아한형제들·메타코리아·삼성카드·토스페이먼츠·KT·LG유플러스·SK브로드밴드·GS리테일·이마트·롯데카드·삼성화재 등)과 공공 13곳(한국전력공사·서울대학교병원·한국사회보장정보원·인천국제공항공사·KISA 등) CPO가 참석했다.\n\n"
  "**현황** — 올해 1~11월 개인정보 유출 신고는 **1,508건**(민간 1,153건·공공 355건)으로 지난해 전체(447건)의 약 **3.4배**다. 민간 신고 1,153건 중 **970건(84%)이 해킹**으로 분류됐다. 개인정보위는 8월 이후 AI를 활용한 공격 징후가 금융기관 등에서 확인되고 있다고 설명했다.\n\n"
  "**요청 사항** — 이달부터 가동한 '유출 긴급 대응 및 점검지원 체계'를 통해 최근 사고 원인을 분석해 만든 **5개 분야 20개 우선조치**를 제시했다. ▲인터넷 노출 시스템 점검 ▲계정 및 접근권한 관리 ▲수탁사·상용 소프트웨어 관리 ▲정보자산 관리·정비 ▲개인정보 취급자 관리가 분야이며, **웹 취약점 점검, 구버전 API 삭제, 장기 미사용 계정·권한 회수** 등을 우선 시행하도록 당부했다. 송경희 위원장은 사고가 난 뒤가 아니라 **사고 나기 전에 경영진에 보고**하고, 퇴사자 관리자 계정과 수탁사 과도한 접근권한을 확인하며, AI 서비스는 기획·설계 단계부터 최소 수집을 따져야 한다고 강조했다.\n\n"
  "**거버넌스·인센티브** — 기관장(CEO) 책임 아래 CPO·정보보호최고책임자(CISO)·정보화책임자(CIO)가 협력해 CEO 보고와 이사회 의결을 거쳐 전사적 조치계획을 세우고 **2027~2028년 연차별로 이행**하도록 요청했다. 선제적 보호체계 운영과 개인정보 보호 투자는 향후 유출 사고 시 **과징금 감경**(개정 시행령상 기준금액의 최대 40% 범위) 고려 요소에 반영된다. 내년에는 AI 기반 취약점 점검 지원, 중소·영세사업자 긴급 지원, 중대사고 초동조사 공조 예산을 늘린다."
 ),
 pocDetail=(
  "확인된 것: 개인정보보호위원회 보도자료 #1381(2026-12-22), 보안뉴스 17:37·뉴시스 16:33·ZDNet 16:30·아시아경제 16:35·이데일리 17:25(KST), 12/22 16:00 더그랜드롯데 서울 간담회, 민간 27곳·공공 13곳 CPO 참석(참석 기관 명단), 1~11월 유출 신고 1,508건(민간 1,153·공공 355), 민간 해킹 970건(84%), 5개 분야 20개 우선조치(인터넷 노출 시스템·계정·권한·수탁사·SW·정보자산·취급자), CEO 보고·이사회 의결·2027~2028년 연차 이행, 과징금 감경 고려(최대 40%), 송경희 위원장 발언.\n"
  "확인되지 않은 것: 20개 우선조치의 항목별 세부 기준, 기업별 이행 점검 방식·시기, 과징금 감경의 구체적 산식, 간담회에서 논의된 개별 기업 현황."
 ),
 action=(
  "① 기업·기관 보안 담당자는 5개 분야 20개 우선조치(인터넷 노출 시스템 점검, 구버전 API 삭제, 미사용 계정·권한 회수, 수탁사·공급망 관리)를 긴급 점검한다. "
  "② 퇴사자·장기 미사용 관리자 계정과 수탁사·협력업체의 과도한 접근권한을 정리하고, AI 서비스는 기획·설계 단계부터 최소 수집 여부를 검토한다. "
  "③ CEO 보고·이사회 의결을 거친 전사 조치계획을 2027~2028년 연차별로 수립해 두면 향후 과징금 감경 심사에서 예방 노력으로 인정받을 수 있다."
 ),
 links=[
  {"label":"개인정보보호위원회 — 개인정보위, 공공·민간 CPO와 함께 개인정보 유출 대응체계 강화 나선다 (보도자료 #1381, 2026-12-22)","url":"https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=C020010000&nttId=12749"},
  {"label":"보안뉴스 — “선제적 보호체계 갖추면 과징금 감경하겠다”... 개인정보위, 네카오 등 CPO들 만나 (2026-12-22 17:37)","url":"https://www.boannews.com/news/articleView.html?idxno=148179"},
  {"label":"뉴시스 — 송경희 개인정보위원장 \"사고 나기 전 경영진에 보고…보안은 투자\" (2026-12-22 16:33)","url":"https://www.newsis.com/view/NISX20261222_0003919813"},
  {"label":"ZDNet Korea — \"올 개인정보 유출 신고 1508건\"...개보위, 기업·공공기관 CPO 40명과 간담회 (2026-12-22 16:30)","url":"https://zdnet.co.kr/view/?no=20261222153226"},
 ],
)

# 49 [보완] 도쿄과학대 — 약 16만 명 개인정보 유출 우려
add(
 id="2026-12-22-science-tokyo-isct-unauthorized-access-160000-personal-info-backfill",
 category="global", severity="medium",
 severityLabel="[보완] 도쿄과학대(東京科学大学) 12/18 제2보·교도통신 12/22 15:13 KST·산케이 15:48·테크노에지 16:53 · 정보 기반 무단 접근, 약 16만 명분 개인정보 유출 우려 · 현 재학생·교직원 3.7만 명 인증정보·패스워드 복원 가능 정보, 旧도쿄공대 1975~2023 명부 11.8만 명(일부 주소·전화·재류카드 번호), 의치학계 교직원 2.8만 명 · 현재 재학생·교직원 전원 비밀번호 변경 완료 · 외부 유출·2차 피해 미확인",
 pocStatus="na",
 pocLabel="도쿄과학대 공식 공표 2026-12-18(제2보, 2026-12-18 영문판) · 교도통신(도쿄신문) 2026-12-22 15:13 KST·산케이 15:48·테크노에지 16:53·CNET Japan 12/21 18:34 · CyberSIXT Briefing 12/22 09:00 UTC · 9/7 제1보",
 title="[보완] 도쿄과학대 무단 접근…약 16만 명 개인정보 유출 우려, 패스워드 복원 가능 정보 포함",
 summary=(
  "일본 **도쿄과학대(東京科学大学, Science Tokyo)** 가 12월 18일 제2보를 공개하고, 정보 기반에 대한 제3자 무단 접근으로 학생·졸업생·교직원 등 **약 16만 명분**의 개인정보가 유출됐을 우려가 있다고 밝혔다(교도통신 12/22 15:13, 산케이 15:48, 테크노에지 16:53 KST 보도).\n\n"
  "**유출 우려 정보(중복 제거 후 추산 약 16만 명)** — ① 대학 통합 이후 재학·재직자의 인증 관련 정보(성명·로그인 ID·이메일·직종 등)와 **현 재학생·교직원의 패스워드 관련 정보(패스워드를 복원할 수 있는 형식) 약 3만 7천 명분** ② 옛 도쿄공업대 명부 정보(**1975~2023년** 등록, 성명·소속·생년월일·이메일·성별, 일부는 주소·전화번호·재류카드 번호 포함) **약 11만 8천 명분** ③ 의치학계 교직원의 인증·인사급여·교무 시스템 정보(신분증 ID·성명·생년월일·성별·소속) **약 2만 8천 명분**. 의치학계 교무 시스템에는 학생·보호자의 일부 정보(번지 제외 주소·전화번호)도 있어 외부 전문기업이 추가 조사 중이다.\n\n"
  "**확인되지 않은 피해** — 입시 정보, 부속고 정보, 성적·이수 정보, 대학병원 환자의 개인·진료 정보, 공동연구를 포함한 연구 정보는 유출이 확인되지 않았다. 2단계 인증을 우회한 로그인이나 연계 시스템의 부정 로그인·조작도 확인되지 않았고, 정보의 외부 공개·유통이나 구체적 2차 피해도 아직 확인되지 않았다.\n\n"
  "**경위·조치** — 7월 24일 웹 호스팅 무단 접근을 시작으로 8월 3일 재발, 8월 25~27일 인증 관련 네트워크로 확대됐고 8월 28일 대책본부를 설치했다. 9월 7일 제1보 공개 후 10월 1일부터 인증 관련 업무를 단계적으로 재개했으며, **현 재학생·교직원 전원의 비밀번호 변경은 완료**됐다. 이전 대학 비밀번호와 같거나 비슷한 비밀번호를 다른 서비스에서 쓴 사람에게 변경을 당부했다."
 ),
 pocDetail=(
  "확인된 것: 도쿄과학대 공식 제2보(2026-12-18, 국문·영문), 교도통신(도쿄신문) 2026-12-22 15:13 KST·산케이 15:48·테크노에지 16:53·CNET Japan 12/21 18:34, 약 16만 명분, 세부 규모(3.7만·11.8만·2.8만), 패스워드 복원 가능 형식, 옛 도쿄공업대 1975~2023 명부(일부 주소·전화번호·재류카드 번호), 7/24 최초 무단 접근·8/25~27 확대·8/28 대책본부·9/7 제1보·10/1 업무 재개·12/18 제2보, 전 재학생·교직원 비밀번호 변경 완료, 유출·유통·2차 피해 미확인.\n"
  "확인되지 않은 것: 정확한 실인원, 침입 경로·행위자, 패스워드 복원 정보의 실제 악용 여부, 의치학계 학생·보호자 정보의 침해 여부(추가 조사 중)."
 ),
 action=(
  "① 도쿄과학대(옛 도쿄공업대·도쿄의치대 포함) 재학·졸업·재직 경험이 있고 이전 학교 비밀번호를 다른 서비스에 재사용했다면 즉시 변경한다. "
  "② 학교·관계기관을 사칭한 이메일·전화에 주의하고, 의심스러우면 공식 창구로 확인한다. "
  "③ 일본 대학·연구기관과 거래하는 국내 기관은 유사 계정 재사용 여부와 외부 노출 자산을 점검한다."
 ),
 links=[
  {"label":"東京科学大学 — 情報基盤への不正アクセスによる個人情報漏えいのおそれについて（第二報）(2026-12-18)","url":"https://www.isct.ac.jp/ja/news/u8lv8kdbskbk"},
  {"label":"Science Tokyo — Suspected personal information leak due to unauthorized access to Science Tokyo’s information infrastructure (Second notification, 2026-12-18)","url":"https://www.isct.ac.jp/en/news/7to0ibhxkobd"},
  {"label":"東京新聞(共同通信) — 東京科学大に不正アクセス　約16万人分の情報漏えいか (2026-12-22 15:13)","url":"https://www.tokyo-np.co.jp/article/536554"},
  {"label":"産経ニュース — 東京科学大に不正アクセス　16万人分情報漏洩か (2026-12-22 15:48)","url":"https://www.sankei.com/article/20261222-RYKJ2FGXJNLUHMMTNJ3HZW4AWQ/"},
  {"label":"TechnoEdge — 東京科学大学、不正アクセスで約16万人分の個人情報が漏えいのおそれ (2026-12-22 16:53)","url":"https://www.techno-edge.net/article/2026/12/22/6106.html"},
 ],
)

# 50 [보완] 英 왕립외과의사대학 ISCP 사이버 공격
add(
 id="2026-12-22-uk-rcs-england-iscp-cyberattack-website-offline-until-jan-6-backfill",
 category="global", severity="medium",
 severityLabel="[보완] The Register 12/21 23:28 KST·RCS England 12/15 공지·12/18 업데이트·JCST 12/18 · 영국 왕립외과의사대학(RCS England) 사이버 공격, 외과 전공의 포트폴리오 ISCP 내년 1월 6일까지 오프라인 · JCST 'Microsoft가 식별한 취약점 관련 긴급 보안 유지보수' · NemesIIS(CVE-2026-142748) 대규모 악용 시기와 겹치나 연관성 미확인 · ARCP 평가·채용 일정 차질, 데이터 유출 여부 미공개",
 pocStatus="na",
 pocLabel="The Register 2026-12-21 14:28 UTC(23:28 KST, Carly Page) · RCS England 공지 12/15·업데이트 12/18 · JCST 업데이트 12/18 · 독립 보안업체 조사 중 · 피해 규모·데이터 유출·몸값 요구 여부 미공개",
 title="[보완] 英 왕립외과의사대학 사이버 공격…전공의 교육 포털 ISCP 내년 1월 6일까지 중단",
 summary=(
  "**영국 왕립외과의사대학(RCS England)** 이 사이버 공격으로 외과 전공의 교육·평가 포털 **ISCP(Intercollegiate Surgical Curriculum Programme)** 를 내년 **1월 6일**까지 오프라인 상태로 유지한다고 밝혔다(The Register 12/21 23:28 KST, RCS England·JCST 12/18 공지).\n\n"
  "**경위** — RCS England는 12월 15일 ISCP 웹사이트와 온라인 박물관·기록관 카탈로그를 예방 조치로 내렸다고 처음 공개했다. 외과 전공의 훈련 합동위원회(JCST)는 이 사이트가 **'Microsoft가 식별한 취약점'에 따른 긴급 보안 유지보수** 중이라고 설명했지만 어떤 취약점인지, 실제 악용됐는지는 밝히지 않았다. 이는 Microsoft .NET Framework 크리티컬 취약점 **NemesIIS(CVE-2026-142748)** 의 광범위한 악용과 시기가 겹치며 영국 NCSC도 즉시 조치를 촉구한 상황이지만, **공격과의 연관성은 확인되지 않았다**.\n\n"
  "**영향** — ISCP는 외과 전공의가 임상 경험·평가를 기록하고 훈련 단계 진행 요건을 증명하는 전자 포트폴리오로, 슈퍼바이저의 평가에도 쓰인다. JCST는 연례 역량 진전 검토(ARCP) 일정을 연기하고 의료인력 채용 관계자와 증빙 자료 대체 방안을 협의 중이다. RCS England는 12월 24일~1월 3일 연말 휴무여서 대응이 늦어질 수 있다.\n\n"
  "**미공개 사항** — RCS England는 독립 보안 전문업체와 조사·복구 중이며 현재 이용자에게 별도 보안 조치를 요구하지 않았다. 피해 의사 수, 데이터 접근·유출 여부, 랜섬웨어 여부, 환자 진료 영향은 공개되지 않았다."
 ),
 pocDetail=(
  "확인된 것: The Register 2026-12-21 14:28 UTC(23:28 KST), RCS England 공지(12/15·12/18 업데이트: ISCP 1월 6일까지 이용 불가 예상), JCST 업데이트(12/18), JCST 'Microsoft가 식별한 취약점 관련 긴급 보안 유지보수'(12/16 업데이트 인용), ISCP·온라인 박물관·카탈로그 오프라인, ARCP·MCR·National Selection·WBA·인증 차질 및 일정 조정 논의, RCS England 12/24~1/3 휴무, NemesIIS(CVE-2026-142748) 악용·NCSC 권고 맥락(연관성 미확인).\n"
  "확인되지 않은 것: 악용된 취약점의 정체, NemesIIS와의 연관성, 데이터 접근·유출 여부, 피해자 수, 랜섬웨어·몸값 요구 여부, 환자 진료 영향, 복구 완료 시점."
 ),
 action=(
  "① 영국 RCS·ISCP와 학술·시험·연수 협력이 있는 국내 기관은 계정 재사용 여부와 메일·문서 내 민감정보를 점검한다. "
  "② Microsoft .NET Framework·ASP.NET 서버(NemesIIS, CVE-2026-142748)는 12월 8일 패치와 함께 서버 재부팅까지 완료했는지 확인한다. "
  "③ 외과 전공의·평가는 ISCP 복구(1월 6일 예정) 전까지 JCST 공지에 따라 ARCP·채용 증빙 대체 절차를 확인한다."
 ),
 links=[
  {"label":"The Register — Royal College of Surgeons scrubs IT systems after cyberattack (2026-12-21 14:28 UTC)","url":"https://www.theregister.com/cyber-crime/2026/12/21/royal-college-of-surgeons-scrubs-it-systems-after-cyberattack/5317923"},
  {"label":"RCS England — Update on ISCP website following cyber attack and advice for users (2026-12-18)","url":"https://rcseng.ac.uk/news-and-events/news/archive/update-on-iscp-website/"},
  {"label":"JCST — ISCP website update (2026-12-18)","url":"https://www.jcst.org/jcst-news/2026/12/18/news-item/"},
 ],
)

# 51 [보완] 리비아 국영 통신사 LTT 공격
add(
 id="2026-12-22-libya-ltt-state-telecom-cyberattack-government-websites-disrupted-backfill",
 category="global", severity="medium",
 severityLabel="[보완] The Record 12/21 15:00 UTC(12/22 00:00 KST) · 리비아 통신·사이버보안 당국 합동 성명, 주말 국영 통신사 LTT(Libya Telecom and Technology) 서버 공격 · 정부 웹사이트 여러 곳 접속 장애 · LY-CERT·기술진 대응 중, 원인·범위·데이터 유출·행위자 미공개 · 민간인 등록부 데이터 조작 수사와 연관성 미확인",
 pocStatus="na",
 pocLabel="The Record 2026-12-21(Daryna Antoniuk) · 리비아 통신·사이버보안 당국 합동 성명(12/20 일요일) · LY-CERT 대응 · 리비아 의회 안보위원회 성명 · 두 사건 연관성 공개 확인 없음",
 title="[보완] 리비아 국영 통신사 LTT 해킹…정부 웹사이트 접속 장애",
 summary=(
  "**리비아** 통신·사이버보안 당국이 주말 사이 국영 통신사 **LTT(Libya Telecom and Technology)** 서버를 겨냥한 사이버 공격을 탐지해 정부 웹사이트 여러 곳의 접속이 끊겼다고 밝혔다(The Record 12/21, 현지 12/20 일요일 합동 성명).\n\n"
  "**내용** — LTT는 리비아의 주요 인터넷·웹호스팅 제공업체로, 트리폴리에 본사를 두고 전국에 서비스를 제공한다. 리비아 국가 CERT(LY-CERT)와 회사 기술진이 공격을 봉쇄하고 원인과 출처를 확인한 뒤 서비스를 완전히 복구하기 위해 작업 중이다. 당국은 영향을 받은 정부 웹사이트가 어디인지, 장애 범위가 어디까지인지, 정부 데이터가 유출됐는지는 밝히지 않았고 공개적으로 지목된 행위자도 없다.\n\n"
  "**맥락** — 이달 초 리비아 검찰은 정부 데이터베이스 무단 접근과 시민 신원 기록 조작 혐의로 민간인 등록부 직원들을 구금했다고 발표했으며, 외국인이 리비아 신분증을 부정 발급받게 한 정황이 보도됐다. 리비아 의회 안보위원회는 두 사건이 연관된다면 국가안보를 위협하는 심각한 사안이 될 수 있다고 경고했지만 **공개적으로 확인된 연관성은 없다**. 위원회는 국가 사이버보안위원회 설치를 촉구했다."
 ),
 pocDetail=(
  "확인된 것: The Record 2026-12-21 기사(Daryna Antoniuk), 리비아 통신·사이버보안 당국 합동 성명(12/20), 주말 LTT 서버 대상 공격, 정부 웹사이트 여러 곳 접속 장애, LY-CERT·LTT 기술진 대응, 트리폴리 본사·전국 인터넷·호스팅 서비스, 리비아 의회 안보위원회 성명, 이달 초 민간인 등록부 데이터베이스 무단 접근 수사와의 잠재적 연관성 논의(미확인).\n"
  "확인되지 않은 것: 피해 정부 웹사이트 목록, 장애 범위·복구 시점, 정부 데이터 유출 여부, 행위자·침입 경로, 민간인 등록부 사건과의 연관성."
 ),
 action=(
  "① 리비아와 인터넷·호스팅·정부 서비스 연계 사업을 하는 국내 기관은 현지 파트너와 접속 경로 상태를 확인하고, 가능하면 독립 경로로 우회한다. "
  "② 리비아 정부·통신사를 사칭한 피싱·요청에 주의하고, 계정 재사용 여부와 다중 인증 적용 상황을 점검한다. "
  "③ 국가 단위 통신·호스팅 의존도가 높은 지역의 공급망 리스크를 점검한다."
 ),
 links=[
  {"label":"The Record — Hackers target Libyan state-owned telecom provider, disrupting government services (2026-12-21)","url":"https://therecord.media/libya-telecommunications-ltt-cyberattack-websites-disrupted"},
 ],
)

# 52 [보완] Casa 비트코인 자기보관 업체 구독관리 시스템 침해
add(
 id="2026-12-22-casa-bitcoin-self-custody-customer-email-subscription-data-breach-backfill",
 category="global", severity="low",
 severityLabel="[보완] Casa 공식 공지 12/21·CoinTelegraph 12/22 09:25 KST·Unchained 17:45 KST · 비트코인 자기보관 업체 Casa 구독관리 시스템 무단 접근(12/13) · 일부 고객의 이메일·구독 등급·계정 생성일·구독 만료일, 자가 입력 이름 유출 · 지갑 잔고·키·거래내역, 법적 이름·전화·주소·신분증 제외 · 피해 고객 수 미공개, 대상자 전원 이메일 통지",
 pocStatus="na",
 pocLabel="Casa 공식 블로그(2026-12-21, CEO Nick Neuman) · CoinTelegraph 2026-12-22 00:25 UTC(09:25 KST)·Unchained 2026-12-22 03:45 ET(17:45 KST)·crypto.news · 침해 2026-12-13 · 피해 고객 수·침입 경로·행위자 미공개 · 지갑 데이터 미노출",
 title="[보완] 비트코인 자기보관 업체 Casa, 구독관리 시스템 침해…고객 이메일·구독 등급 유출",
 summary=(
  "비트코인 자기보관(self-custody) 서비스 업체 **Casa** 가 12월 21일, 같은 달 13일 **구독관리 시스템**에 제3자의 무단 접근이 있어 일부 고객의 정보가 유출됐다고 공개했다(CoinTelegraph 12/22 09:25 KST, Unchained 12/22 17:45 KST).\n\n"
  "**유출 정보** — 일부 구독 고객의 **이메일 주소, 구독 등급(subscription tier), 계정 생성일, 구독 만료일**이며 일부는 오래전에 폐지된 선택 입력란에 고객이 직접 적은 **이름**도 포함됐다. 지갑·보관함 정보(잔고, 키, 거래 내역)와 법적 이름, 주소, 청구 주소, 전화번호, 정부 신분증은 유출되지 않았다. Casa는 고객 전화번호를 수집하지 않는다.\n\n"
  "**위험·조치** — CEO 닉 뉴먼은 직접적인 키 유출은 없지만 구독 등급이 노출된 만큼 이를 이용한 **표적 사회공학·피싱**을 예상하라고 경고했다. Casa는 전화를 걸지 않으며 시드 구절·비밀번호·새 비트코인 주소로의 송금을 절대 요청하지 않는다고 밝혔다. Casa 상담 직원인지는 앱의 Verification Codes 기능으로 확인하도록 권고했다. 피해 고객 전원에게 이메일로 통지했지만 **피해 고객 수, 침입 경로, 행위자**는 공개하지 않았다."
 ),
 pocDetail=(
  "확인된 것: Casa 공식 블로그(2026-12-21, Nick Neuman), CoinTelegraph 2026-12-22 00:25 UTC·Unchained 12/22 03:45 ET·crypto.news, 12/13 무단 접근, 유출 항목(이메일·구독 등급·계정 생성일·구독 만료일·일부 자가 입력 이름), 지갑 잔고·키·거래내역 및 법적 이름·주소·전화·신분증 미노출, 전원 이메일 통지, 사회공학·피싱 경고, Verification Codes 기능 안내.\n"
  "확인되지 않은 것: 피해 고객 수, 침입 경로·취약점, 행위자, 구독관리 소프트웨어·벤더, 국내 이용자 피해, 실제 피싱 피해 사례."
 ),
 action=(
  "① Casa 고객은 Casa를 사칭한 전화·메일에 응답하지 말고, 시드 구절·비밀번호·송금 요청은 절대 따르지 않는다. "
  "② 상담 직원 확인은 Casa 앱의 Verification Codes 기능으로 하고, 이메일·모든 금융 계정에 다중 인증을 켠다. "
  "③ 모르는 번호의 전화는 받지 않고, 부재중 알림은 음성사서함으로 확인한다."
 ),
 links=[
  {"label":"Casa Blog — Details of data breach affecting a subset of Casa customer emails (2026-12-21)","url":"https://blog.casa.io/december-2026-data-incident/"},
  {"label":"Cointelegraph — Bitcoin Wallet Casa Warns Phishing Attacks After Customer Data Leak (2026-12-22 00:25 UTC)","url":"https://cointelegraph.com/news/bitcoin-wallet-provider-casa-warns-of-phishing-after-customer-data-breach"},
  {"label":"Unchained — Casa Says an Intruder Accessed Some Customers' Emails and Subscription Details (2026-12-22)","url":"https://unchainedcrypto.com/casa-says-an-intruder-accessed-some-customers-emails-and-subscription-details/"},
 ],
)

items.extend(new_items)
with open(out, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(items), "items (+%d)" % len(new_items))
