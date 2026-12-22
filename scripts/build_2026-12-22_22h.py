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

# 53 [후속] 섹타나인 PG 고객 개인정보 추가 유출
add(
 id="2026-12-22-secta9ine-pg-additional-leak-resident-number-account-card-followup",
 category="incident", severity="high",
 severityLabel="연합뉴스 12/22 19:34 KST·데일리시큐 20:06·YTN 19:45 · SPC 상미당홀딩스 계열 PG사 섹타나인, 11/6 가맹점 관리자 계정 침해 사고 조사 중 12/20 추가 유출 확인·12/21 공지 · 추가 유출 14개 항목: 주민등록번호·고유식별정보·이름·계좌번호·생년월일·카드번호·마스킹 카드번호·휴대전화 번호·이메일·유선·인터넷 전화번호·IP 주소·주소·가맹점 계정 비밀번호·카드 유효기간 · 카드 비밀번호·CVC 유출은 미확인 · 피해 규모·항목별 유출 규모 미공개",
 pocStatus="na",
 pocLabel="섹타나인 공지사항 #20 '개인정보 추가 유출 안내'(2026-12-21 게시, #19는 12/17) · 연합뉴스 2026-12-22 19:34 KST·데일리시큐 20:06·YTN 19:45·파이낸셜뉴스 19:35 · 원사고 2026-11-06 10시경 가맹점 관리자 계정 침해(11/8·11/11·11/12 안내) · 12/20 추가 유출 확인 · 피해 규모·추가 유출 경로·가맹점 비밀번호 암호화 여부 미공개",
 title="[후속] SPC 섹타나인, PG 고객 개인정보 추가 유출 확인…주민등록번호·계좌번호·카드정보까지",
 summary=(
  "SPC그룹의 IT·디지털 솔루션 계열사이자 해피포인트 운영사인 **섹타나인**이 지난 11월 6일 발생한 가맹점 관리자 계정 침해 사고를 조사하던 중 추가로 개인정보가 유출된 사실을 확인했다고 12월 21일 공지했다. 12월 22일 19시 34분 연합뉴스 보도를 시작으로 데일리시큐(20:06), YTN(19:45) 등이 보도했다.\n\n"
  "**추가 유출 항목** — 회사가 공지한 항목은 총 14개다. **주민등록번호, 고유식별정보, 이름, 계좌번호, 생년월일, 카드번호, 마스킹된 카드번호, 휴대전화 번호, 이메일, 유선·인터넷 전화번호, IP 주소, 주소, 가맹점 계정 비밀번호, 카드 유효기간**이다. 앞서 11월에는 구매자명, 마스킹된 카드번호, 카드사 정보 등이 유출된 것으로 안내됐었다.\n\n"
  "**규모·인증정보** — 섹타나인은 마스킹된 카드번호는 유출됐지만 카드 비밀번호와 CVC 등 카드 결제 인증정보 유출은 확인되지 않았다고 밝혔다. 다만 데일리시큐는 카드번호와 마스킹된 카드번호가 별도로 명시된 만큼 전체 카드번호 유출 여부와 규모를 확인해야 한다고 지적했다. 추가 유출 피해 고객 수, 항목별 유출 규모, 가맹점 계정 비밀번호의 암호화 여부, 실제 금융 피해 여부는 공개되지 않았다.\n\n"
  "**대응·주의** — 섹타나인은 관계기관 조사에 협조하며 원인과 추가 피해 여부를 확인하고 보안 취약점 점검과 개인정보 보호 조치를 강화하고 있다고 밝혔다. 정산금 지급, 계좌 확인, 환불 등을 사칭한 문자·이메일의 출처 불분명한 링크를 누르지 말고, 계좌 비밀번호·OTP·인증번호를 요구하는 연락에 응하지 말라고 당부했다."
 ),
 pocDetail=(
  "확인된 것: 섹타나인 공지사항 #20 '개인정보 추가 유출 안내'(2026-12-21), 연합뉴스 2026-12-22 19:34 KST, 데일리시큐 20:06, YTN 19:45, 파이낸셜뉴스 19:35, 2026-11-06 가맹점 관리자 계정 침해 사고와 조사 중 2026-12-20 추가 유출 확인, 추가 유출 14개 항목(주민등록번호·고유식별정보·이름·계좌번호·생년월일·카드번호·마스킹 카드번호·휴대전화·이메일·유선·인터넷 전화번호·IP 주소·주소·가맹점 계정 비밀번호·카드 유효기간), 카드 비밀번호·CVC 미유출, 관계기관 조사 협조, 고객 주의 당부.\n"
  "확인되지 않은 것: 추가 유출 피해 고객 수, 항목별 유출 규모, 가맹점 계정 비밀번호 암호화 여부, 추가 유출 경로·취약점, 실제 금융 피해 사례, 마스킹되지 않은 카드번호의 유출 여부."
 ),
 action=(
  "① 섹타나인·해피포인트·가맹점을 사칭한 정산금 지급·계좌 변경·환불 문자·이메일의 링크를 누르지 말고 공식 고객센터(02-2040-1004)로 확인한다. "
  "② 주민등록번호·계좌번호·카드 정보가 결합된 만큼 금융기관 사칭 보이스피싱·명의도용을 경계하고 계좌·카드 이용 내역을 수시로 확인한다. "
  "③ 가맹점 운영자는 가맹점 계정 비밀번호를 변경하고 다중 인증·IP 제한을 적용하며, 정산 계좌 변경 요청은 별도 채널로 재확인한다."
 ),
 links=[
  {"label":"연합뉴스 — 섹타나인, 개인정보 유출 확인…주민번호·카드번호 등 포함 (2026-12-22 19:34)","url":"https://www.yna.co.kr/view/AKR20261222179000030"},
  {"label":"데일리시큐 — SPC 계열 섹타나인, 개인정보 추가 유출 확인…주민등록번호·계좌번호·카드정보까지 (2026-12-22 20:06)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210444"},
  {"label":"YTN — 섹타나인, 개인정보 추가 유출 확인…주민번호·카드번호 포함 (2026-12-22 19:45)","url":"https://www.yonhapnewstv.co.kr/news/AKR20261222194519ezT"},
  {"label":"섹타나인 — 공지사항 (개인정보 추가 유출 안내, 2026-12-21)","url":"https://www.secta9ine.co.kr/notice/list.html"},
 ],
)

# 54 국립국제교육원 한국유학종합시스템 해킹
add(
 id="2026-12-22-niied-study-in-korea-homepage-breach-member-info-leak",
 category="incident", severity="medium",
 severityLabel="데일리시큐 12/22 19:20 KST · 교육부 국립국제교육원 운영 한국유학종합시스템(Study in Korea), 12/18 홈페이지 비정상 외부 공격으로 회원 개인정보 유출 확인 · 12/22 13시부터 개인별 유출 항목 조회 서비스·회원 비밀번호 초기화 예정 · 접근 경로 차단·취약점 보완·전체 보안 점검 · 피해 회원 수·유출 항목·취약점 미공개",
 pocStatus="na",
 pocLabel="국립국제교육원 한국유학지원팀 개인정보 유출 통지문 · 데일리시큐 2026-12-22 19:20 KST(길민권) · 사고 2026-12-18 · 12/22 13시 유출 항목 조회 서비스 개시 · 피해 규모·유출 항목·최초 침입 시점·취약점 미공개",
 title="국립국제교육원 '한국유학종합시스템' 해킹…회원 개인정보 유출, 22일부터 유출 항목 조회",
 summary=(
  "교육부 소속 **국립국제교육원**이 운영하는 한국유학종합시스템(Study in Korea)이 외부 공격을 받아 회원 개인정보가 유출됐다. 데일리시큐가 12월 22일 19시 20분 보도했다.\n\n"
  "**사고 경위** — 국립국제교육원 한국유학지원팀은 개인정보 유출 통지문에서 12월 18일 한국유학종합시스템 홈페이지가 비정상적인 외부 공격을 받아 회원들의 개인정보가 유출된 사실을 확인했다고 밝혔다. 한국유학종합시스템은 외국인 유학생에게 국내 대학·교육기관 유학 정보, 입학 지원, 정부초청 외국인 장학사업 등을 제공하는 플랫폼이다.\n\n"
  "**조치·유출 확인** — 12월 22일 오후 1시부터 회원별 개인정보 유출 항목 조회 서비스를 운영 중이며, 가입 이메일로 인증번호를 받아 확인할 수 있다. 국립국제교육원은 사고 인지 직후 서버 관리기관과 함께 공격에 이용된 접근 경로를 차단하고 동일 유형 취약점을 보완해 홈페이지 전체 보안 점검을 실시했으며, 회원 비밀번호도 초기화해 별도 이메일로 안내할 예정이다. 유출 정보의 불법 유통 방지를 위해 관계 기관과 모니터링을 강화한다.\n\n"
  "**미공개·주의** — 전체 피해 회원 수, 구체적 유출 항목, 최초 침입 시점, 악용된 취약점은 공개되지 않았다. 유학 지원 과정에서는 여권·신원 정보, 학력·경력, 장학금 신청 정보 등 민감 정보가 수집될 수 있어, 정부기관·대학·장학 담당자를 사칭한 피싱과 금전 요구에 주의해야 한다."
 ),
 pocDetail=(
  "확인된 것: 국립국제교육원 한국유학지원팀 유출 통지문, 데일리시큐 2026-12-22 19:20 KST, 12/18 홈페이지 비정상 외부 공격, 회원 개인정보 유출 확인, 12/22 13시 개인별 유출 항목 조회 서비스, 이메일 인증번호 방식, 접근 경로 차단·동일 유형 취약점 보완·전체 보안 점검, 회원 비밀번호 초기화 예정, 관계 기관 협력 모니터링.\n"
  "확인되지 않은 것: 전체 피해 회원 수, 구체적 유출 항목(여권·학력·장학 정보 포함 여부), 최초 침입 시점, 악용 취약점·침입 경로, 행위자, 피해 신고 시점."
 ),
 action=(
  "① 한국유학종합시스템 회원은 22일 제공된 조회 서비스로 본인 유출 항목을 확인하고 비밀번호를 즉시 변경한다. "
  "② 정부기관·대학·장학사업 담당자를 사칭한 이메일·첨부파일·금전 요구에 주의하고, 출처가 분명하지 않은 링크는 열지 않는다. "
  "③ 같은 비밀번호를 쓰는 다른 계정이 있으면 함께 변경하고 다중 인증을 켠다."
 ),
 links=[
  {"label":"데일리시큐 — 국립국제교육원 해킹…한국유학종합시스템 회원 개인정보 유출 (2026-12-22 19:20)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210440"},
 ],
)

# 55 [보완] 캐치테이블 매장 관리자 계정 무차별 대입 → 고객 명단 유출
add(
 id="2026-12-22-catchtable-store-admin-account-brute-force-customer-list-leak-backfill",
 category="incident", severity="medium",
 severityLabel="[보완] 전자신문 12/22 17:27 KST · 예약 플랫폼 캐치테이블(운영사 와드), 12/19 밤 매장 관리자 계정에 무작위 비밀번호 대입 로그인→마케팅 메시지 고객 명단 다운로드 · 유출 항목 이름·전화번호·매장 방문 횟수·고객 등급 · 비밀번호·결제 정보 유출은 미확인 · 접근 경로 차단·계정 비밀번호 변경·로그인 시도 횟수 제한·관계기관 신고 · 피해 규모 미공개",
 pocStatus="na",
 pocLabel="전자신문 2026-12-22 17:27 KST(윤희석) · 캐치테이블(와드) 12/22 고객 유출 안내 메시지 · 사고 2026-12-19 밤 · 피해 규모·유출 고객 수 미공개 · 공식 게시 공지·수사기관 확인은 미확인",
 title="[보완] 캐치테이블 매장 관리자 계정 뚫려 고객 명단 유출…이름·전화번호·방문 횟수까지",
 summary=(
  "예약 플랫폼 **캐치테이블**(운영사 와드)이 12월 22일 고객들에게 개인정보 유출 안내 메시지를 보냈다. 전자신문이 12월 22일 17시 27분 보도했다.\n\n"
  "**사고 경위** — 사고는 12월 19일 밤 발생했다. 외부 공격자가 매장 관리자 계정에 **비밀번호를 무작위로 대입**하는 방식으로 로그인한 뒤, 캐치테이블 마케팅 메시지 서비스에 등록된 고객 명단을 다운로드했다.\n\n"
  "**유출 정보** — 이름, 전화번호, 매장 방문 횟수, 고객 등급이 포함됐다. 현재까지 비밀번호와 결제 정보 유출은 확인되지 않았다. 피해 규모·유출 고객 수는 공개되지 않았다.\n\n"
  "**조치·주의** — 캐치테이블은 비정상 접근을 확인한 직후 관련 접근 경로를 차단하고 도용된 매장 계정의 비밀번호를 변경했으며, 로그인 시도 횟수 제한 등 보안 조치를 완료해 관계기관에도 신고했다. 고객에게 캐치테이블이나 제휴 매장을 사칭한 문자·전화·메신저에 주의하라고 당부했으며, 회사는 문자·전화로 비밀번호·인증번호·금융정보를 요구하지 않는다고 안내했다."
 ),
 pocDetail=(
  "확인된 것: 전자신문 2026-12-22 17:27 KST(윤희석), 캐치테이블 12/22 고객 안내 메시지, 사고 2026-12-19 밤, 매장 관리자 계정 무작위 비밀번호 대입 로그인, 마케팅 메시지 서비스 고객 명단 다운로드, 유출 항목(이름·전화번호·매장 방문 횟수·고객 등급), 비밀번호·결제 정보 미유출(현재까지), 접근 경로 차단·계정 비밀번호 변경·로그인 시도 횟수 제한·관계기관 신고·모니터링 강화.\n"
  "확인되지 않은 것: 유출 고객 수·매장 수, 침해 계정 수, 계정 잠금·다중 인증 적용 여부, 공격자·추가 피해, 공식 공지·수사기관 확인."
 ),
 action=(
  "① 캐치테이블·제휴 매장을 사칭한 예약 변경·환불·리뷰 요청 문자·전화의 링크를 누르지 말고 앱에서 직접 확인한다. "
  "② 이름·전화번호·방문 이력이 노출된 만큼 스미싱·보이스피싱에 주의한다. "
  "③ 캐치테이블과 같은 비밀번호를 쓰는 다른 계정이 있으면 변경하고 다중 인증을 켠다."
 ),
 links=[
  {"label":"전자신문 — 캐치테이블도 당했다…'고객 개인정보' 유출 (2026-12-22 17:27)","url":"https://www.etnews.com/20261222000434"},
 ],
)

# 56 [보완] 아디안 CRM 침해, 한국 정보주체 영향 가능성
add(
 id="2026-12-22-ardian-crm-breach-korean-data-subjects-whitearmor-claim-backfill",
 category="global", severity="medium",
 severityLabel="[보완] 아디안 공식 한국어 안내·연합뉴스 12/22 16:46 KST·Korea Herald 20:07·데일리시큐 19:38 · 프랑스 사모운용사 Ardian(운용·자문자산 약 2,000억 달러), 12/17 08:50(파리) CRM 시스템 무단 접근 인지 · 한국 소재 정보주체도 영향 가능성 명시 · 유출 가능 항목 성명·직급·업무상 연락처(이메일)·이메일 서신 · WhiteArmor 581GB 탈취·1,000만 달러 요구 주장(미검증) · 실제 유출 범위 조사 중",
 pocStatus="na",
 pocLabel="Ardian 공식 공지(한국어) '개인정보 유출 가능성을 안내드립니다' · 연합뉴스 2026-12-22 16:46 KST(16:50 갱신)·Korea Herald 20:07 KST·데일리시큐 19:38·HackRead 12/21·FrenchBreaches 12/16~18 · 12/17 08:50 파리 CRM 무단 접근 인지·접근 제한·외부 보안업체 조사 · WhiteArmor 581GB·1,000만 달러 비트코인·2027-01-05 공개 예고 주장은 미검증",
 title="[보완] 글로벌 사모운용사 아디안(Ardian) CRM 침해…\"한국 소재 정보주체도 영향 가능성\"",
 summary=(
  "프랑스의 글로벌 사모투자 운용사 **아디안(Ardian)** 이 12월 17일 오전 8시 50분(파리 현지 시각) 권한 없는 제3자가 자사의 고객관계관리(CRM) 시스템에 무단으로 접근한 사실을 인지하고, 홈페이지에 한국어 안내문을 게시하며 **한국에 소재한 정보주체도 영향을 받았을 가능성**이 있다고 밝혔다(연합뉴스 12/22 16:46 KST, Korea Herald 12/22 20:07 KST).\n\n"
  "**유출 가능 항목** — 성명, 직급, 업무상 연락처 정보(이메일 주소 등), 이메일 서신이다. 아디안은 현재 본 사고 조사가 진행 중이며 어떤 개인정보가 실제로 영향을 받았는지 아직 확인할 수 없는 상황이라고 밝혔다.\n\n"
  "**대응** — 사고 인지 후 CRM 접근을 제한하고 외부 사이버 보안 전문가를 통해 조사를 진행 중이며, 보안조치를 강화하고 있다. 아디안을 사칭한 이메일·전화·메시지에 주의하고 예상치 못한 링크·첨부파일을 열지 말며, 의심스러운 연락은 기재된 연락처가 아닌 기존에 알고 있던 담당자에게 직접 확인하라고 권고했다. 문의처는 clientsolutions@ardian.com이다.\n\n"
  "**맥락** — HackRead(12/21)는 랜섬웨어 협박 조직 WhiteArmor가 Microsoft Dynamics 365 CRM에서 581GB(투자자 연락처 13만5,934건, 이메일 23만2,518통, KYC 자료 등)를 탈취하고 1,000만 달러를 요구하며 2027년 1월 5일 공개를 예고했다고 주장한다고 전했으나, 이는 미검증 주장이다. 프랑스 검찰도 해킹·조직적 갈취 혐의로 수사에 착수했다는 보도가 나왔다(AFP, 12/18)."
 ),
 pocDetail=(
  "확인된 것: Ardian 공식 한국어 공지(2026-12-17 08:50 파리 CRM 무단 접근 인지, 한국 소재 정보주체 영향 가능성, 유출 가능 항목 성명·직급·업무상 연락처·이메일 서신, CRM 접근 제한, 외부 보안업체 조사, 사칭 주의), 연합뉴스 2026-12-22 16:46 KST, Korea Herald 20:07 KST, 데일리시큐 19:38, HackRead 12/21, FrenchBreaches 12/16~18, AFP 12/18 프랑스 검찰 수사 개시 보도.\n"
  "확인되지 않은 것: 실제 유출 개인정보 항목·규모, 국내 영향 정보주체 수·소속, 침입 경로·취약점, WhiteArmor의 581GB·1,000만 달러·공개 예고 주장의 진위, 행위자 귀속."
 ),
 action=(
  "① 아디안과 거래·접촉이 있는 금융기관·기관투자자는 아디안·운용사 담당자를 사칭한 이메일·전화에 주의하고 기존에 알고 있던 담당자에게 직접 확인한다. "
  "② 예상치 못한 링크·첨부파일을 열지 말고 자격증명·계좌정보를 제공하지 않는다. "
  "③ 해외 사모운용사와의 이메일·투자 관련 커뮤니케이션에 다중 인증과 발신 도메인 검증(DMARC·SPF)을 점검한다."
 ),
 links=[
  {"label":"Ardian — 개인정보 유출 가능성을 안내드립니다 (공식 한국어 공지)","url":"https://www.ardian.com/gaeinjeongbo-yuchul-ganeungseongeul-annaedeulibnida"},
  {"label":"연합뉴스 — 글로벌 사모운용사 아디안 해킹…\"韓소재 정보주체도 영향 가능성\" (2026-12-22 16:46)","url":"https://www.yna.co.kr/view/AKR20261222158300008"},
  {"label":"Korea Herald — French global investment firm Ardian suffers cyberattack, Korean individuals may be affected (2026-12-22 20:07)","url":"https://www.koreaherald.com/article/10977698"},
  {"label":"데일리시큐 — 글로벌 사모펀드 운용사 아디안 해킹…한국 고객 개인정보 유출 가능성 (2026-12-22 19:38)","url":"https://www.dailysecu.com/news/articleView.html?idxno=210442"},
  {"label":"HackRead — Ardian Confirms CRM Breach as WhiteArmor Hackers Claim 500GB Data Theft (2026-12-21)","url":"https://hackread.com/ardian-crm-breach-whitearmor-hackers-data-theft/"},
 ],
)

# 57 Hunt.io — AI 에이전트 Hermes·ARTEX 항공우주·방산 표적
add(
 id="2026-12-22-hunt-io-ai-agents-hermes-artex-aerospace-defense-130-suppliers",
 category="global", severity="high",
 severityLabel="Hunt.io 보고서 12/21·The Record 12/22 21:21 KST · 4개 노출 서버에서 AI 에이전트가 공격 루프 자동화(Hermes·ARTEX, DeepSeek·Grok 기반) · 미·유럽 항공우주·방산 130여 공급사 표적, 일부 침해 확인 · JFrog Artifactory 약 320대 스캔 중 138대 관리자 접근·유럽 항공우주 제조사 1대 명령 실행 · 美 국립연구소 3곳 AI 배포 자료·방산 대기업 내부 AI 비서 로그인 화면 확보 · 행위자·국가 귀속 미확인",
 pocStatus="exploited",
 pocLabel="Hunt.io 'AI Agents Targeted 130+ US and European Aerospace & Defense Suppliers'(2026-12-21) · The Record 2026-12-22 12:21 UTC(21:21 KST) · AttackCapture가 10월 중순~11월 말 인터넷 노출 4개 서버에서 약 3만 파일 확인 · 일부 침해·Artifactory 138대 관리자 접근 확인, 행위자 귀속은 하지 않음 · 간체 중국어 자료 포함",
 title="AI 에이전트 'Hermes·ARTEX'가 미·유럽 항공우주·방산 130여 곳 표적…Artifactory 138대 관리자 접근",
 summary=(
  "보안업체 **Hunt.io** 가 12월 21일 공개한 보고서에서 미국·유럽 항공우주·방산 공급망을 겨냥한 것으로 의심되는 캠페인 인프라 4개 서버를 발견했다고 밝혔다. The Record가 12월 22일 21시 21분(한국시간) 보도했다.\n\n"
  "**AI 에이전트 공격 루프** — 표적 식별, 취약점 공격, 결과 평가, 다음 단계 결정을 사람 개입 없이 AI 에이전트가 대부분 자동화했다. 사람은 초기 표적 목록과 범위를 지정했고, 한 사례에서는 AI 모델의 공격 거부를 운영자가 덮어썼다.\n\n"
  "**인프라·프레임워크** — 10월 중순~11월 말 인터넷에 노출된 4개 서버에서 약 3만 개 파일(해킹 도구, 정찰 기록, 표적 정보, 개발 중인 맞춤형 공격 프레임워크 2종 백업)이 확인됐다. 공격에는 **Hermes**(DeepSeek·xAI Grok 모델 기반)와 **ARTEX**(DeepSeek 기반) 두 AI 공격 프레임워크가 쓰였으며, 한 프레임워크는 신규 공개 취약점 정보를 자동 모니터링했다. 자료에는 중국어 간체 문서·스크립트가 포함됐지만 Hunt.io는 특정 행위자·국가로 귀속하지 않았다.\n\n"
  "**표적·침해** — 한 노드에 미·유럽 방산·항공우주 공급사 130곳 목록이 있었고, 다른 노드에는 미 방산 대기업 내부 AI 비서의 로그인 화면 녹화와 미 국립연구소 3곳의 AI 배포 관련 자료가 있었다. JFrog Artifactory 서버 약 320대를 일괄 스캔해 138대에 관리자 접근했고 유럽 항공우주 제조사 1대에서 명령을 실행했다. NASA와 위성통신 업체의 노출 엔드포인트 기록도 발견됐다. 130곳 중 26곳에서 발견 사항이 있었으며 일부는 확인된 침해다(Hunt.io는 침해·데이터 노출 기관 이름은 비공개)."
 ),
 pocDetail=(
  "확인된 것: Hunt.io 보고서(2026-12-21), The Record 2026-12-22 12:21 UTC(21:21 KST), AttackCapture가 10월 중순~11월 말 인터넷 노출 4개 서버(홍콩 AS9312·로스앤젤레스 AS36352·토론토 AS154177·댈러스 AS399629)에서 약 3만 파일 확인, Hermes(DeepSeek·Grok 기반)·ARTEX(DeepSeek 기반) 프레임워크, 미·유럽 항공우주·방산 공급사 130곳 이상 표적, 26곳에서 발견 사항, JFrog Artifactory 약 320대 스캔·138대 관리자 접근·유럽 항공우주 제조사 1대 명령 실행, 미 국립연구소 3곳 AI 배포 자료·방산 대기업 내부 AI 비서 로그인 화면 녹화(인증 전 화면, 대화 내용 접근 증거 없음), 간체 중국어 자료, CISA·각국 CERT 사전 공유.\n"
  "확인되지 않은 것: 행위자·국가 귀속, 침해 기관 이름, 전체 6,225건 공격 원장 중 확정 침해 범위, 국내 방산·항공우주 기관 영향 여부."
 ),
 action=(
  "① 인터넷에 노출된 Artifactory·AI 플랫폼(Open WebUI 등)·내부 AI 비서를 점검해 관리자·익명 접근과 기본 자격증명을 차단한다. "
  "② 방산·항공우주·연구기관 공급망을 대상으로 자격증명 유출·비정상 로그인 모니터링을 강화하고 다중 인증을 적용한다. "
  "③ 신규 CVE 공개 직후 자산 노출 여부를 자동 점검·패치하는 체계를 운영하고, AI 에이전트에 부여된 권한·도구 접근을 최소화한다."
 ),
 links=[
  {"label":"The Record — AI agents used in hacking campaign targeting US, European defense industries (2026-12-22)","url":"https://therecord.media/ai-agents-in-hacking-campaign-targeting-defense-companies"},
  {"label":"Hunt.io — AI Agents Targeted 130+ US and European Aerospace & Defense Suppliers (2026-12-21)","url":"https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers"},
 ],
)

# 58 [보완] AdvancedMD 의료 플랫폼 사이버 공격·오프라인
add(
 id="2026-12-22-advancedmd-healthcare-platform-outage-65000-practitioners-backfill",
 category="global", severity="medium",
 severityLabel="[보완] SecurityWeek 12/22 21:18 KST·TechCrunch 12/18 · 美 의료 소프트웨어 AdvancedMD, 12/17 비정상 활동 확인 후 플랫폼 전체 오프라인 · 1만4천여 의료기관·6만5천여 의료인 EHR·전자처방·예약·원격진료·청구 차단 · 12/22(현지)까지 복구 지연, 전 사용자 비밀번호 변경 요구 · 고객·환자 PHI·PII 영향은 현재로선 없다고 발표 · 공격 유형·행위자 미공개",
 pocStatus="na",
 pocLabel="SecurityWeek 2026-12-22 12:18 UTC(21:18 KST)·TechCrunch 12/18·Physicians Practice 12/21 · AdvancedMD 상태·고객 안내 페이지(12/20 19:14 MST 갱신) · 12/17 플랫폼 오프라인, 12/21 부분 복구 예정이었다가 연기·12/22 종일 오프라인 예상 · 공격 유형·행위자·자격증명 침해 여부 미공개",
 title="[보완] 美 AdvancedMD 사이버 공격…전자건강기록 플랫폼 일주일째 중단, 6만5천 의료인 차질",
 summary=(
  "미국 의료 소프트웨어 업체 **AdvancedMD** 가 비정상 활동을 확인하고 12월 17일 플랫폼 전체를 내린 뒤 12월 22일(현지)까지 복구되지 않고 있다. SecurityWeek가 12월 22일 21시 18분(한국시간) 보도했다. 유타 기반 회사로, 1만4천여 의료기관의 6만5천여 의료인과 900여 의료 청구업체가 사용한다.\n\n"
  "**중단 범위** — 전자건강기록(EHR), 진료관리, 전자처방, 원격진료, 환자 포털, 예약·환자 문자, 청구(Change Healthcare·Availity·Waystar 연동) 등 플랫폼 전 기능이 멈췄다. 일부 고객 의료기관은 환자에게 종이 기록·영상·검사 결과를 지참해 달라고 안내했고, 데이터 연동 업체 Redox는 예방 조치로 AdvancedMD 연동을 끊었다.\n\n"
  "**경위·현황** — 회사는 12월 20일 고객 페이지에서 환경 내 비정상 활동을 확인해 예방 조치로 플랫폼을 내렸다고 밝혔다. 당초 12월 21일 부분 복구를 예상했지만 보안 작업이 예상보다 길어져 연기됐고, 12월 22일 종일 오프라인 상태로 이어졌다. 복구 시 전 사용자는 비밀번호를 새로 만들어야 한다. 회사는 조사 결과 현재까지 고객·환자의 보호받는 건강정보(PHI)나 개인식별정보(PII)가 관련됐다고 보지 않는다고 밝혔다.\n\n"
  "**미공개** — 공격 유형, 랜섬웨어 여부, 행위자, 자격증명 침해 여부, 완전 복구 시점은 공개되지 않았고, 책임을 주장한 사이버 범죄 조직도 확인되지 않았다."
 ),
 pocDetail=(
  "확인된 것: SecurityWeek 2026-12-22 12:18 UTC(21:18 KST), TechCrunch 12/18, Physicians Practice 12/21, AdvancedMD 상태·고객 안내 페이지, 12/17 플랫폼 오프라인, 12/20 환경 내 비정상 활동 확인·예방 조치 설명, 12/21 부분 복구 연기, 12/22 오프라인 지속, 1만4천여 의료기관·6만5천여 의료인·900여 청구업체, EHR·전자처방·원격진료·청구 등 중단, 전 사용자 비밀번호 변경 요구, PHI·PII 관련 없다고 현재 판단, Redox 연동 중단.\n"
  "확인되지 않은 것: 공격 유형·침입 경로·취약점, 랜섬웨어 여부, 행위자, 자격증명 침해 여부, 완전 복구 시점, 실제 데이터 접근 여부, 국내 이용 기관."
 ),
 action=(
  "① AdvancedMD 이용 의료기관은 복구 대비 대체 절차(종이 기록·외부 처방 도구·수동 청구)를 확인하고, 복구 직후 전 계정 비밀번호를 변경하고 다중 인증을 켠다. "
  "② 핵심 의료 SaaS 중단에 대비한 비상계획과 백업·대체 업무 흐름을 점검한다. "
  "③ AdvancedMD를 사칭한 계정 확인·비밀번호 재설정 안내 피싱에 주의한다."
 ),
 links=[
  {"label":"SecurityWeek — Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners (2026-12-22 21:18 KST)","url":"https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/"},
  {"label":"TechCrunch — AdvancedMD takes healthcare software used by 65,000 providers offline over a 'security concern' (2026-12-18)","url":"https://techcrunch.com/2026/12/18/advancedmd-takes-healthcare-software-used-by-65000-providers-offline-over-a-security-concern/"},
 ],
)

# 59 [후속] 英 HMRC 850만 명 유출 은폐 논란
add(
 id="2026-12-22-hmrc-8-5-million-breach-cover-up-row-followup",
 category="global", severity="medium",
 severityLabel="[후속] The Record 12/22 20:53 KST · 英 HMRC 850만 명 유출(2023, Oracle WebLogic CVE-2017-10271 미패치) 미통지 논란 확대 · Reform UK 로버트 저릭 재무장관 서한, 3개 정당 의원 비판·독립 조사 요구 · HMRC '은폐' 부인·저위험 판단·세금계좌 미접근 주장 · 노동당 의원 Cyber Essentials 14일 패치 위반 지적 · ICO 견책(12/18) 후속",
 pocStatus="na",
 pocLabel="The Record 2026-12-22 11:53 UTC(20:53 KST, Alexander Martin)·Telegraph·X @RobertJenrick · ICO 견책 2026-12-18 · 12-19 대시보드 HMRC 항목 후속 · 2023년 9월 침해·850만 명 콜센터 기록(이름·주소·문의 일시), 2024년 1월 NCSC 통보로 인지 · HMRC 미통지 방침 유지",
 title="[후속] 英 HMRC 850만 명 유출 '은폐' 논란…3개 정당 의원 비판·독립 조사 요구",
 summary=(
  "영국 세무당국 **HM Revenue & Customs(HMRC)** 가 2023년 침해로 850만 명의 기록이 유출됐는데도 2년 넘게 당사자들에게 알리지 않은 사실이 12월 18일 정보위원회(ICO) 견책으로 드러난 가운데, 12월 22일(현지) 정치권의 '은폐' 비판이 확산됐다. The Record가 12월 22일 20시 53분(한국시간) 보도했다.\n\n"
  "**비판** — 야당 Reform UK 경제대변인 로버트 저릭은 재무장관에게 서한을 보내 연속 정부가 사고를 은폐했다고 주장하며 독립 조사를 요구하고, 관련 장관 조언 문서 공개를 요청했다. 보수당 의원들도 통지 누락을 비판했고, 노동당 치 온와라 의원은 HMRC가 정부 최소 기준인 Cyber Essentials(중요 보안 업데이트 14일 내 적용)를 지키지 않았다고 지적했다.\n\n"
  "**HMRC·ICO 입장** — HMRC는 '은폐'를 부인하고 ICO에 신고했다고 밝혔다. 데이터가 저위험(이름·주소·콜센터 문의 일시)이고 세금 계좌 접근이나 사기·금전 피해 증거가 없어 개별 통지하지 않았으며, 견책 이후에도 추가 연락하지 않겠다고 했다. ICO는 통지하지 않은 결정을 데이터 민감도가 낮고 통지로 인한 당사자 우려를 고려할 때 합리적이라고 봤다.\n\n"
  "**배경** — 2023년 3월 제3자가 Oracle WebLogic 결함 **CVE-2017-10271** 을 지적했으나 곧 데이터센터를 이전할 예정이라며 위험을 수용해 패치하지 않았다. 이전 일정이 밀리며 2023년 9월 공격자가 침입해 최소 10월 25일까지 활동했고, 2024년 1월 국가사이버보안센터(NCSC)가 통보하고 나서야 HMRC가 인지했다. ICO는 UK GDPR 제5조(1)(f)·제32조(1) 위반으로 견책했다(벌금 대신)."
 ),
 pocDetail=(
  "확인된 것: The Record 2026-12-22 11:53 UTC(20:53 KST, Alexander Martin), Telegraph 보도, Robert Jenrick의 재무장관 서한·X 게시, 3개 정당(Reform UK·보수당·노동당) 의원 비판, HMRC의 은폐 부인·저위험 판단·개별 미통지 방침, ICO 12/18 견책(UK GDPR 5(1)(f)·32(1)), CVE-2017-10271 미패치 결정과 2023년 9월 침해, 2024년 1월 NCSC 통보, 850만 명 콜센터 기록.\n"
  "확인되지 않은 것: 공격자·귀속, NCSC의 인지 경로, 남은 레거시 데이터센터의 미패치 결함 여부, 실제 피해·오용 사례."
 ),
 action=(
  "① 공공기관·기업은 '곧 이전·폐기' 예정이라는 이유로 고위험 결함 패치를 미루지 말고, 일정이 밀릴 때 위험을 재평가하며 레거시 자산을 취약점 관리·모의침투 범위에 포함한다. "
  "② HMRC·세무당국을 사칭한 세금 환급·벌금 안내 피싱에 주의한다. "
  "③ 대규모 개인정보 유출 시 통지 의무와 예외 기준을 법무·개인정보 조직과 사전에 점검한다."
 ),
 links=[
  {"label":"The Record — British tax agency rejects hack 'cover-up' claims after 8.5 million people's data stolen (2026-12-22)","url":"https://therecord.media/hmrc-denies-cover-up-amid-breach-criticism"},
  {"label":"ICO — HM Revenue & Customs (reprimand, 2026-12-18)","url":"https://ico.org.uk/action-weve-taken/enforcement/2026/12/hm-revenue-customs/"},
 ],
)

# 60 [보완] AT&T FCC 동의명령
add(
 id="2026-12-22-att-fcc-consent-decree-109m-call-records-75m-investment-15m-treasury-backfill",
 category="global", severity="medium",
 severityLabel="[보완] 美 FCC 12/21 발표·로이터 12/22 01:53 KST·디지털타임스 08:11·보안뉴스 12/22 · AT&T 2024년 Snowflake 워크스페이스 침해로 1억900만 명 통화·문자 메타데이터 유출 · FCC 조사 합의(동의명령): 최소 7,500만 달러 보안 투자·美 재무부에 1,500만 달러 자발적 납부·준법계획 · MFA 미설정·IP 제한 오설정 노출 · NIST CSF·FedRAMP Moderate 기반 보안 프로그램 · 기존 4,500만 달러 투자",
 pocStatus="na",
 pocLabel="FCC 보도자료·동의명령(2026-12-21 발표, 12/18 채택) · 로이터 2026-12-21 11:53 ET(12/22 01:53 KST)·WSJ·디지털타임스 12/22 08:11·보안뉴스 12/22 저녁·Quartz 12/21 · 2024년 4월 침해·7월 공개, 약 1억900만 무선 고객 · 43개 주 법무장관 5,900만 달러 합의, 1억7,700만 달러 집단소송 합의(10월 최종 승인)",
 title="[보완] 美 FCC, AT&T 1억900만 명 통신기록 유출 조사 합의…7,500만 달러 보안 투자·1,500만 달러 납부",
 summary=(
  "미국 연방통신위원회(FCC)가 12월 21일(현지) AT&T의 2024년 대규모 데이터 유출(약 **1억900만 명** 무선 고객의 통화·문자 메타데이터) 관련 조사를 **동의명령(consent decree)** 으로 종결했다고 발표했다(로이터 12/22 01:53 KST, 디지털타임스 12/22 08:11 KST).\n\n"
  "**합의 내용** — AT&T는 개인정보·데이터 보안 강화에 최소 **7,500만 달러**를 추가 투자하고, 미국 재무부에 **1,500만 달러**를 자발적으로 납부한다. 180일 내 NIST 사이버보안 프레임워크와 NIST SP 800-53·800-207, FedRAMP Moderate Impact 기준을 고려한 정보보안 프로그램을 도입하고 FCC에 6개월 후부터 연례 준법 보고를 해야 한다(유효기간 3년). AT&T는 2025년 이미 4,500만 달러 이상을 관련 보안에 투자했다고 FCC에 보고했다.\n\n"
  "**사고** — 2024년 4월 범죄 조직이 외부 클라우드 Snowflake의 AT&T 워크스페이스에서 6개월 분 통화·문자 상호작용 기록(상대 전화번호, 통화 횟수, 통화 시간 등)을 탈취했다. 통화·문자 내용과 사회보장번호·생년월일은 포함되지 않았다. FCC에 따르면 AT&T는 사전 승인 IP로만 접근하도록 한 정책이 오설정으로 꺼져 있었고 워크스페이스에 다중 인증도 켜지 않았다. FCC는 미국 통신사 고객 통신 정보(CPNI) 유출 사상 최대 규모로 평가했다.\n\n"
  "**맥락** — AT&T는 12월 중순 43개 주 법무장관과 5,900만 달러 합의했고, 10월에는 1억7,700만 달러 집단소송 합의가 최종 승인됐다. Snowflake 고객 공격과 관련해 3명이 형사 기소됐다."
 ),
 pocDetail=(
  "확인된 것: FCC 보도자료·동의명령(2026-12-21 발표, 12/18 채택), 로이터 2026-12-21 11:53 ET(12/22 01:53 KST), WSJ, 디지털타임스 12/22 08:11, Quartz 12/21, 2024년 4월 침해·7월 공개, 약 1억900만 무선 고객 통화·문자 메타데이터, 7,500만 달러 추가 투자·1,500만 달러 자발적 납부·준법계획·NIST CSF·FedRAMP Moderate, 사전 승인 IP 제한 오설정·MFA 미설정, 4,500만 달러 기존 투자, 43개 주 5,900만 달러·1억7,700만 달러 집단소송 합의.\n"
  "확인되지 않은 것: 개별 고객 영향 범위, 통화 기록의 추가 악용 사례, 다른 클라우드 워크스페이스 노출 여부."
 ),
 action=(
  "① 고객 데이터를 외부 클라우드·SaaS(Snowflake 등)에 두는 기관은 IP 허용목록·다중 인증이 실제로 적용되는지 주기적으로 점검하고 자격증명 유출·이상 접근을 모니터링한다. "
  "② 규제기관 동의명령·합의는 장기간 보안 투자·준법보고 의무를 남기므로 보안 로드맵·컴플라이언스 일정에 반영한다. "
  "③ 통신·통화 메타데이터 등 민감 정보의 수집 범위·보존기간·마스킹을 점검한다."
 ),
 links=[
  {"label":"Reuters (Investing.com) — AT&T to invest $75 million in cybersecurity efforts to resolve US probe (2026-12-21)","url":"https://www.investing.com/news/stock-market-news/att-to-invest-75-million-in-cybersecurity-efforts-to-resolve-us-probe-5098661"},
  {"label":"디지털타임스 — AT&T, 대규모 고객정보 유출에 9000만달러 투입…美 FCC 조사 마무리 (2026-12-22 08:11)","url":"https://www.dt.co.kr/article/12101825"},
  {"label":"Benton — FCC Announces Consent Decree with AT&T for Data Breach Violations (2026-12-21)","url":"https://www.benton.org/headlines/fcc-announces-consent-decree-att-data-breach-violations"},
 ],
)

# 61 [KISA] VMware 제품 보안 업데이트 권고 (#2703)
add(
 id="2026-12-22-kisa-vmware-vmsa-2026-0012-advisory",
 category="vuln", severity="high",
 severityLabel="[KISA] 보호나라 보안공지 #2703(12/22) · VMware ESX·vCenter·Workstation·Fusion·Cloud Foundation·Remote Console 13건(VMSA-2026-0012, CVSS 4.4~9.3) · SVGA 힙 OOB(CVE-2026-149556, 9.3) 등 게스트→호스트 코드 실행 가능 · ESXi-9.1.2.0-25946735·9.0.2.0200-25953133·ESXi80U3m-25926933, vCenter 9.1.2.0100·9.0.2.0400·8.0 U3n, Workstation/Fusion 26H2, Remote Console 13.1.2 · 공개 PoC·실제 악용 확인 없음",
 pocStatus="none",
 pocLabel="KISA 보호나라·KrCERT/CC 보안공지 #2703(2026-12-22) · Broadcom VMSA-2026-0012(12/17 발행·12/18 갱신, 13 CVE, CVSS 4.4~9.3, Critical) · 실제 악용·공개 PoC 보도 없음 · 12-18 대시보드 VMware SVGA 항목에 KISA 국문 권고·해결 버전 추가",
 title="[KISA] VMware 제품 보안 업데이트 권고…ESX·vCenter·Workstation 13건, SVGA 게스트→호스트 코드 실행(CVE-2026-149556, 9.3)",
 summary=(
  "KISA 보호나라·KrCERT/CC가 12월 22일 보안공지 **#2703** 으로 **VMware 제품 보안 업데이트 권고**를 게시했다. Broadcom 권고 **VMSA-2026-0012**(12/17 발행, 12/18 갱신)의 취약점 13건을 다룬다.\n\n"
  "**주요 취약점** — **CVE-2026-149556** 은 ESX·Workstation·Fusion의 SVGA(가상 그래픽) 장치 힙 OOB 메모리 접근으로, 3D 그래픽 가속이 켜진 VM의 로컬 관리자가 호스트에서 코드를 실행할 수 있다(CVSS 9.3). CVE-2026-149557·149558은 Workstation/Fusion 힙 버퍼 오버플로·OOB 쓰기(9.3), CVE-2026-149559는 Link Following(8.1), CVE-2026-149560 권한 관리(7.8), CVE-2026-149561 검색 경로(7.8), CVE-2026-149562 경로 순회(7.3)다. vCenter는 SMB 명령 주입 **CVE-2026-149565**(8.8), sendmail 명령 주입 149566(7.2), SSRF 149567(7.2)이 있다. Remote Console OOB 쓰기 CVE-2026-149568은 8.8이다.\n\n"
  "**해결 버전** — ESXi **9.1.2.0-25946735**, **9.0.2.0200-25953133**, **ESXi80U3m-25926933** 이상, Workstation·Fusion **26H2**, Remote Console **13.1.2**, Cloud Foundation **5.2.5**, vCenter **9.1.2.0100·9.0.2.0400·8.0 U3n**. Telco Cloud Platform·Infrastructure는 벤더 KB(467817)를 참고한다.\n\n"
  "**악용 상태** — 공개 PoC와 실제 악용은 확인되지 않았다. 12월 18일 대시보드에 등재된 VMware SVGA 결함 항목을 KISA 국문 권고와 전체 해결 버전으로 보완한 것이다."
 ),
 pocDetail=(
  "확인된 것: KISA 보호나라·KrCERT/CC 보안공지 #2703(2026-12-22), Broadcom VMSA-2026-0012(2026-12-17 발행, 12/18 갱신, Advisory Severity Critical, CVSSv3 4.4~9.3), 13 CVE(CVE-2026-149556~149568), CVE-2026-149556 SVGA 힙 OOB 9.3, 해결 빌드(ESXi 9.1.2.0-25946735·9.0.2.0200-25953133·ESXi80U3m-25926933, vCenter 9.1.2.0100·9.0.2.0400·8.0 U3n, Workstation/Fusion 26H2, Remote Console 13.1.2, Cloud Foundation 5.2.5), 실제 악용·공개 PoC 보도 없음.\n"
  "확인되지 않은 것: 각 CVE별 공개 PoC·실제 악용 정황, 국내 ESXi·vCenter 버전 분포, Telco Cloud 고객별 해결 빌드."
 ),
 action=(
  "① ESXi·vCenter·Workstation·Fusion·Remote Console을 KISA 권고의 해결 버전으로 업데이트한다. "
  "② 즉시 어렵다면 3D 그래픽 가속이 필요 없는 VM의 SVGA 3D 가속을 해제(게스트 재부팅 필요)하고, vCenter 관리 인터페이스와 SMB 백업 저장소 접근을 신뢰망으로 제한한다. "
  "③ 패치 후 버전·빌드를 확인하고 가상화 호스트에 비정상 VM 생성·프로세스 변조 흔적이 없는지 점검한다."
 ),
 links=[
  {"label":"KISA 보호나라 — VMware 제품 보안 업데이트 권고 (2026-12-22, #2703)","url":"https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=73343"},
  {"label":"Broadcom — VMSA-2026-0012 (2026-12-17, 갱신 12-18)","url":"https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937"},
  {"label":"CVE.org — CVE-2026-149556 (CVSS 9.3)","url":"https://www.cve.org/CVERecord?id=CVE-2026-149556"},
 ],
)

# 62 [KISA] Keycloak 제품 보안 업데이트 권고 (#2702)
add(
 id="2026-12-22-kisa-keycloak-cve-2026-127227-114461-advisory",
 category="vuln", severity="critical",
 severityLabel="[KISA] 보호나라 보안공지 #2702(12/22) · Keycloak CVE-2026-127227(Improper Enforcement of Behavioral Workflow, CVSS 9.6·실제 악용 정황)과 CVE-2026-114461(Improper Authentication) · Keycloak 26.8.3 미만, Red Hat build 26.4.19·26.6.10 미만, RH-SSO 7.6.15 미만 영향 · 12-21 'Keycloak 악용 정황' 항목에 KISA 국문 권고·해결 버전 추가",
 pocStatus="exploited",
 pocLabel="KISA 보호나라·KrCERT/CC 보안공지 #2702(2026-12-22) · Keycloak 26.8.3 릴리스·Red Hat RHSA-2026:115616·115617·115628·115640 · CVE-2026-127227 CVSS 9.6, BleepingComputer 12/20~21 사고대응팀 초기 침입 경로 의심 보도 · 공개 PoC 여부는 미확인",
 title="[KISA] Keycloak 보안 업데이트 권고…CVE-2026-127227(악용 정황)·CVE-2026-114461, 26.8.3 패치",
 summary=(
  "KISA 보호나라·KrCERT/CC가 12월 22일 보안공지 **#2702** 로 **Keycloak 제품 보안 업데이트 권고**를 게시했다.\n\n"
  "**취약점** — **CVE-2026-127227** 'Improper Enforcement of Behavioral Workflow'는 외부 ID 공급자(Identity Brokering) 로그인 처리에서 인증 완료는 기록하지만 어떤 사용자가 인증됐는지 추적하지 않아, 공격자가 자기 계정으로 로그인한 뒤 다른 사용자(관리자 포함)로 로그인되는 취약점이다. CVSS 9.6이며 실제 악용 정황이 보도돼 사고대응팀이 초기 침입 경로로 의심하고 있다. **CVE-2026-114461** 은 'Improper Authentication' 취약점이다.\n\n"
  "**영향 버전** — Keycloak 26.8.3 미만, Red Hat build of Keycloak 26.4 이상 26.4.19 미만·26.6 이상 26.6.10 미만, Red Hat Single Sign-On 7.6 이상 7.6.15 미만.\n\n"
  "**해결 버전** — Keycloak **26.8.3** 이상, Red Hat build of Keycloak **26.4.19·26.6.10** 이상, Red Hat Single Sign-On **7.6.15** 이상."
 ),
 pocDetail=(
  "확인된 것: KISA 보호나라·KrCERT/CC 보안공지 #2702(2026-12-22), Keycloak 26.8.3 릴리스·Red Hat RHSA-2026:115616·115617·115628·115640, CVE-2026-127227·CVE-2026-114461, 영향·해결 버전 표, CVE-2026-127227 CVSS 9.6·실제 악용 정황 보도.\n"
  "확인되지 않은 것: 공개 PoC, 국내 Keycloak·RH-SSO 운영 조직의 침해 사례, CVE-2026-114461 세부 CVSS."
 ),
 action=(
  "① Keycloak·Red Hat build of Keycloak·RH-SSO를 해결 버전(26.8.3, 26.4.19, 26.6.10, 7.6.15 이상)으로 즉시 업그레이드한다. "
  "② 외부 ID 공급자 브로커링을 쓰는 배포는 최근 로그인·계정 탈취·관리자 권한 변경 흔적을 점검하고 의심 세션·토큰을 폐기하며 관리자 비밀번호를 변경한다. "
  "③ 업그레이드 전에는 외부 IDP 브로커링을 비활성화하거나 신뢰할 수 없는 IDP를 제거한다."
 ),
 links=[
  {"label":"KISA 보호나라 — Keycloak 제품 보안 업데이트 권고 (2026-12-22, #2702)","url":"https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=73342"},
  {"label":"Keycloak — Keycloak 26.8.3 released (2026-12)","url":"https://www.keycloak.org/2026/12/keycloak-2683-released"},
  {"label":"NVD — CVE-2026-127227 (Keycloak)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-127227"},
  {"label":"Red Hat — CVE-2026-127227","url":"https://access.redhat.com/security/cve/CVE-2026-127227"},
 ],
)

# 63 [NVD] 크리티컬 8건 — D-Link DIR-882 10.0 + npm 7건 9.8
add(
 id="2026-12-22-nvd-critical-8-dlink-dir-882-cve-2026-156833-10-0-npm-7-9-8",
 category="vuln", severity="critical",
 severityLabel="[NVD] 12/22 19:18~20:18 KST 등록 크리티컬 8건 · D-Link DIR-882 4.0.1 TR-069 CWMP 클라이언트 /sbin/tr069 stun_udp_conn_req_handle 스택 버퍼 오버플로(CVE-2026-156833, CVSS 3.1 10.0·4.0 9.3), 공개 PoC · npm 패키지 7건(CVSS 9.8): localeval(CVE-2017-20293)·require-node(CVE-2019-25787)·wiki-plugin-datalog(CVE-2019-25788)·node-wifi(CVE-2019-25789)·git-tags-remote(CVE-2020-37292)·vizion(CVE-2020-37293)·find-process(CVE-2021-48010) — 샌드박스 탈출·경로 순회·OS 명령 주입 RCE",
 pocStatus="poc",
 pocLabel="NVD 2026-12-22 10:18 UTC(CVE-2026-156833)·11:18 UTC(7건) 등록 · D-Link 공개 PoC: gist.github.com/wyxstarry/2f473e0146fdc5312197fe0a4713f79e(2026-12-09, VulDB 제출 12/9·승인 12/21) · TR-069 ACS 프로비저닝된 장비의 UDP 연결 요청 소켓 대상, tr069 root 실행 · npm 7건은 각 GHSA·VulnCheck 권고와 수정 커밋 공개(CVE 2017~2021 번호 신규 발행)",
 title="[NVD] 크리티컬 8건…D-Link DIR-882 TR-069 스택 오버플로(CVE-2026-156833, 10.0) 공개 PoC·npm 패키지 7건(9.8)",
 summary=(
  "NVD가 12월 22일 19시 18분~20시 18분(한국시간)에 CVSS 9.0 이상 크리티컬 8건을 등록했다.\n\n"
  "**D-Link DIR-882 (CVE-2026-156833, CVSS 3.1 10.0·CVSS 4.0 9.3)** — 펌웨어 4.0.1의 TR-069 CWMP 클라이언트 `/sbin/tr069` 의 `stun_udp_conn_req_handle` 가 UDP 연결 요청(TR-069 Annex G STUN)의 URI를 512바이트 스택 버퍼로 크기 검사 없이 복사해 원격 스택 버퍼 오버플로가 발생한다. `tr069` 는 root 권한으로 실행된다. 공개 PoC(gist)에 따르면 ACS(ManagementServer.URL)로 프로비저닝된 장비에서만 UDP 소켓이 열리며, ACS를 통제·가로채거나 관리자가 ACS를 공격자 호스트로 지정하면 인증 없이 도달해 프로그램 카운터를 장악(pc=ra=0x41414141)할 수 있다. 수정 펌웨어·벤더 권고는 확인되지 않았다(VulDB 12/21 공개).\n\n"
  "**npm 패키지 7건(각 CVSS 9.8, 수정 버전 존재)** — ① localeval <15.3.0 `vm.runInNewContext` 샌드박스 탈출→child_process 명령 실행(CVE-2017-20293) ② require-node 1.1.5~1.3.3·2.0.0~2.0.3 경로 순회로 임의 모듈 로드·RCE(CVE-2019-25787) ③ wiki-plugin-datalog <0.1.6 `/plugin/datalog/curl` OS 명령 주입(CVE-2019-25788) ④ node-wifi <2.0.12 ssid/password 인자 OS 명령 주입(CVE-2019-25789) ⑤ git-tags-remote <1.0.4 저장소 인자 명령 주입(CVE-2020-37292) ⑥ Keymetrics vizion <2.1.0 revertTo 인자 명령 주입(CVE-2020-37293) ⑦ find-process 1.0.1~1.4.4 pid 인자 명령 주입(CVE-2021-48010)."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 10:18 UTC(CVE-2026-156833)·11:18 UTC(7건), CVE-2026-156833 CVSS 3.1 10.0·4.0 9.3·CWE-121, D-Link DIR-882 4.0.1 /sbin/tr069 stun_udp_conn_req_handle 512바이트 스택 버퍼 오버플로, tr069 root 실행, gist 공개 PoC(2026-12-09)·VulDB 462785(12/21), ACS 프로비저닝 시 UDP 소켓 개방, npm 7건 GHSA·VulnCheck 권고·수정 커밋.\n"
  "확인되지 않은 것: D-Link 수정 펌웨어·지원 상태, 실제 악용 사례, npm 7건의 실제 공격 이용 여부."
 ),
 action=(
  "① D-Link DIR-882을 TR-069 ACS로 관리 중이면 펌웨어 교체·지원 상태를 확인하고, 불가하면 UDP 연결 요청 포트와 TR-069 접근을 신뢰망으로 제한하거나 장비를 교체한다. "
  "② npm 의존성에서 위 7개 패키지 사용 여부를 확인하고 각 수정 버전 이상으로 업데이트한다(localeval 15.3.0, require-node 1.3.4/2.0.4, wiki-plugin-datalog 0.1.6, node-wifi 2.0.12, git-tags-remote 1.0.4, vizion 2.1.0, find-process 1.4.5). "
  "③ 외부 입력이 명령·모듈 경로·샌드박스 평가에 전달되는 코드를 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-156833 (D-Link DIR-882, CVSS 10.0)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-156833"},
  {"label":"VulDB — CVE-2026-156833 D-Link DIR-882 TR-069 CWMP Client stack-based overflow","url":"https://vuldb.com/vuln/462785"},
  {"label":"GitHub Gist — D-Link DIR-882 4.0.1 tr069 UDP Connection Request stack buffer overflow (PoC)","url":"https://gist.github.com/wyxstarry/2f473e0146fdc5312197fe0a4713f79e"},
  {"label":"GitHub Advisory — localeval sandbox escape (GHSA-mmqv-m45h-q2hp)","url":"https://github.com/advisories/GHSA-mmqv-m45h-q2hp"},
  {"label":"NVD — CVE-2019-25787 (require-node path traversal RCE)","url":"https://nvd.nist.gov/vuln/detail/CVE-2019-25787"},
 ],
)

# 64 [NVD] 크리티컬 5건 — Red Hat 2건 9.9 + Hamlib 3건 9.8
add(
 id="2026-12-22-nvd-critical-5-redhat-trustyai-openshift-ai-hamlib-cve-2026-134857-11599-157251-157253",
 category="vuln", severity="critical",
 severityLabel="[NVD] 12/22 20:18~21:19 KST 등록 크리티컬 5건 · Red Hat trustyai-service-operator RBAC 과다·파드 검증 누락→cluster-admin 권한 상승(CVE-2026-134857, CVSS 9.9) · Red Hat OpenShift AI odh-model-controller URL 주석 검증 누락→SA 토큰 탈취·cluster-admin(CVE-2026-11599, 9.9) · Hamlib <4.7.0 rigctl·rotctl·ampctl 스택 버퍼 오버플로 3건(CVE-2026-157251·157252·157253, 9.8) — rigctld·rotctld·ampctld TCP 무인증",
 pocStatus="none",
 pocLabel="NVD 2026-12-22 11:18 UTC(CVE-2026-134857)·12:19 UTC(4건) 등록 · Red Hat Bugzilla 2581266·2486182, Hamlib PR #1984·4.7.0 릴리스 · 공개 PoC·실제 악용 보고 없음",
 title="[NVD] 크리티컬 5건…Red Hat trustyai·OpenShift AI 권한 상승(9.9)·Hamlib 3건(9.8), 4.7.0 패치",
 summary=(
  "NVD가 12월 22일 20시 18분~21시 19분(한국시간)에 크리티컬 5건을 등록했다.\n\n"
  "**Red Hat trustyai-service-operator (CVE-2026-134857, CVSS 9.9)** — 과도하게 허용된 RBAC 권한과 파드 스펙 검증 누락으로, 인증된 사용자가 임의 네임스페이스에 임의 볼륨 마운트·컨테이너를 지정한 평가 작업을 생성해 클러스터 시크릿·서명 키를 열람하고 **cluster-admin** 권한까지 상승할 수 있다.\n\n"
  "**Red Hat OpenShift AI odh-model-controller (CVE-2026-11599, CVSS 9.9)** — InferenceService 리소스의 URL 주석을 검증 없이 처리한다. 일반 편집 권한 사용자가 공격자 URL을 지정하면 컨트롤러가 **서비스 계정(SA) 베어러 토큰**을 공격자에게 보내 cluster-admin 권한 상승으로 이어진다.\n\n"
  "**Hamlib < 4.7.0 (CVE-2026-157251 rigctl_parse, 157252 rotctl_parse, 157253 ampctl_parse, 각 CVSS 9.8)** — rigctld·rotctld·ampctld TCP 포트에서 공백 없는 과도하게 긴 명령·인자를 보내 스택 버퍼를 덮어써 데몬을 중단시키거나 코드를 실행할 수 있다. 비밀번호 검사 전에 처리되며 인증이 필요 없다. 4.7.0에서 수정됐다."
 ),
 pocDetail=(
  "확인된 것: NVD 2026-12-22 11:18 UTC(CVE-2026-134857)·12:19 UTC(CVE-2026-11599·157251·157252·157253), CVSS 3.1 9.9/9.8, Red Hat Bugzilla 2581266·2486182, OpenShift AI odh-model-controller SA 토큰 유출, Hamlib 4.7.0 릴리스·PR #1984·수정 커밋, rigctld/rotctld/ampctld TCP 원격 무인증.\n"
  "확인되지 않은 것: 공개 PoC, 실제 악용 사례, Red Hat 제품별 해결 버전·국내 사용 조직 영향."
 ),
 action=(
  "① Red Hat OpenShift AI·trustyai-service-operator를 해결 버전으로 업데이트하고, 업데이트 전까지 평가 작업·InferenceService 주석 생성 권한과 네임스페이스 RBAC을 최소화한다. "
  "② Hamlib을 4.7.0 이상으로 올리고 rigctld·rotctld·ampctld 포트의 인터넷 노출을 차단해 신뢰망에서만 접근하도록 한다. "
  "③ OpenShift 클러스터의 SA 토큰·시크릿·서명 키 회전과 비정상 권한 변경 감사 로그를 점검한다."
 ),
 links=[
  {"label":"NVD — CVE-2026-134857 (Red Hat trustyai-service-operator, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-134857"},
  {"label":"NVD — CVE-2026-11599 (Red Hat OpenShift AI odh-model-controller, CVSS 9.9)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-11599"},
  {"label":"NVD — CVE-2026-157251 (Hamlib rigctl_parse stack buffer overflow, CVSS 9.8)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-157251"},
  {"label":"GitHub — Hamlib 4.7.0 release","url":"https://github.com/Hamlib/Hamlib/releases/tag/4.7.0"},
  {"label":"Red Hat Bugzilla — 2581266 (CVE-2026-134857)","url":"https://bugzilla.redhat.com/show_bug.cgi?id=2581266"},
 ],
)

# 65 [보완] Pluto Security — AI IDE 제로클릭 RCE (CVE-2026-70094)
add(
 id="2026-12-22-pluto-security-ai-ides-cursor-antigravity-positron-cve-2026-70094-zero-click-rce-backfill",
 category="vuln", severity="high",
 severityLabel="[보완] Pluto Security 12/21 23:37 KST·The Benchmarque 12/22 · VS Code 기반 AI IDE(Cursor/Grok Build·Google Antigravity·Positron·Devin Desktop·Kiro)에서 신뢰하지 않은 폴더 열기만으로 코드 실행(CVE-2026-70094, CVSS 8.8/7.7) · MS가 11/10 VS Code 1.145.3에서 수정했으나 포크 미반영 · 공개 PoC 존재 · Antigravity 2.10.0 미패치, Cursor는 패치 포함하지만 Workspace Trust 기본 꺼짐 · Positron 2026.12.0 수정",
 pocStatus="poc",
 pocLabel="Pluto Security 'Exploited&Behind: Cursor and Major AI IDEs Are Vulnerable to Zero-Click RCE'(2026-12-21 14:37 UTC=23:37 KST) · CVE-2026-70094(GitHub microsoft/vscode#347423, CVSS 8.8, MS 1.145.3 패치 11/10) · 무기화된 공개 PoC 저장소 12/1 등장 · Antigravity 2.8.0/2.10.0·Positron 2026.11.1-4 테스트, The Benchmarque 12/22 재점검",
 title="[보완] Cursor·구글 Antigravity 등 AI IDE, 폴더 열기만으로 코드 실행(CVE-2026-70094)…공개 PoC, Antigravity 미패치",
 summary=(
  "보안업체 **Pluto Security** 가 12월 21일 공개한 연구에 따르면 VS Code 기반 AI 코드 편집기(Cursor, Google Antigravity, Positron, Devin Desktop, Kiro 등)에서 신뢰 여부를 묻기 전에 저장소가 지정한 실행 파일이 실행될 수 있는 취약점 **CVE-2026-70094** 가 남아 있었다(Pluto Security 12/21 23:37 KST, The Benchmarque 12/22 재검토).\n\n"
  "**원인** — VS Code 내장 JavaScript 디버거의 자동 연결(auto-attach) 설정(`debug.javascript.terminalOptions.executable`)이 신뢰하지 않은 워크스페이스에서도 실행 파일 경로를 지정할 수 있어, 악성 폴더를 열기만 하면 Workspace Trust(Restricted Mode)가 보호하기 전에 공격자 코드가 실행된다. CVSS 8.8(마이크로소프트 자체 평가 7.7).\n\n"
  "**패치 현황** — 마이크로소프트는 11월 10일 VS Code 1.145.3에서 수정했다. Devin Desktop 3.17.16, Positron 2026.12.0, Kiro 1.7.25 이상은 수정을 반영했다. **Google Antigravity IDE** 는 12월 4일 빌드 2.10.0까지 VS Code 1.107.0 기반·JS 디버거 1.104.0으로 미패치다(Google은 보고를 수용하고 수정 진행). **Cursor**(현 Grok Build 3.35.11)는 핵심 코드에 차단이 있지만 Workspace Trust가 기본 비활성화여 우회 가능하다. 공개 PoC 저장소가 12월 1일 등장했고 연구진은 이를 무기화된 PoC로 봤다. 실제 악용 보도는 아직 없다."
 ),
 pocDetail=(
  "확인된 것: Pluto Security 연구(2026-12-21 14:37 UTC), The Benchmarque 2026-12-22 재점검, CVE-2026-70094(GitHub microsoft/vscode#347423, CVSS 8.8), VS Code 1.145.3(11/10) 수정, JavaScript 디버거 자동 연결 terminalOptions.executable 우회, Devin Desktop 3.17.16·Positron 2026.12.0·Kiro 1.7.25 수정, Antigravity IDE 2.10.0 미패치(VS Code 1.107.0·JS 디버거 1.104.0 기반), Cursor/Grok Build 3.35.11 패치 포함·Workspace Trust 기본 비활성화, 공개 PoC 저장소(12/1).\n"
  "확인되지 않은 것: 실제 악용·침해 사례, Antigravity 수정 일정, 기타 VS Code 포크의 패치 여부."
 ),
 action=(
  "① Antigravity IDE·Cursor(Grok Build) 등 편집기를 최신 빌드로 업데이트하고, Cursor는 설정에서 security.workspace.trust.enabled=true로 Workspace Trust를 활성화한다. "
  "② 신뢰하지 않는 저장소는 브라우저나 격리 VM에서 먼저 확인하고, 개발자 단말에서 낯선 폴더를 바로 열지 않는다. "
  "③ 개발자 단말의 클라우드 자격증명·SSH 키·토큰 접근을 최소화하고 다중 인증을 적용한다."
 ),
 links=[
  {"label":"Pluto Security — Exploited&Behind: Cursor and Major AI IDEs Are Vulnerable to Zero-Click RCE (2026-12-21)","url":"https://pluto.security/blog/ai-ides-zero-click-rce/"},
  {"label":"The Benchmarque — Cursor and Antigravity Zero-Click Bug: Who Is Patched Now (2026-12-22)","url":"https://thebenchmarque.com/articles/2026-12-22-cursor-antigravity-zero-click-folder-open-patch-audit"},
  {"label":"NVD — CVE-2026-70094 (VS Code JavaScript debugger RCE)","url":"https://nvd.nist.gov/vuln/detail/CVE-2026-70094"},
  {"label":"GitHub — microsoft/vscode issue #347423","url":"https://github.com/microsoft/vscode/issues/347423"},
 ],
)

items.extend(new_items)
with open(out, "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", out, len(items), "items (+%d)" % len(new_items))
