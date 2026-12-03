import json, io, os

path = os.path.join(os.path.dirname(__file__), '..', 'data', '2026-12-03.json')
data = json.load(open(path, encoding='utf-8'))
if any(x['id'] == '2026-12-03-kisa-spring-boot-update-notice' for x in data):
    print('already present'); raise SystemExit

item = {
 "id": "2026-12-03-kisa-spring-boot-update-notice",
 "category": "vuln",
 "severity": "high",
 "severityLabel": "KISA 보호나라 12/3 신규 공지 · Spring Boot CVE-2026-59414(경로 조작)·CVE-2026-59411(중요 기능 인증 누락), Spring LDAP CVE-2026-59367(하드코딩 자격증명) · Boot 4.1.3·4.0.10 이상으로, 3.5·3.4·2.7 계열은 Enterprise 지원 버전(3.5.18·3.4.19·2.7.36)으로만 수정본 제공 · 전날 NVD 일괄 등재된 3건의 국내 공식 권고",
 "pocStatus": "none",
 "pocLabel": "공식 권고(KISA 보호나라, 2026-12-03) · 공개 PoC·실제 악용 정황 확인되지 않음 · spring.io 보안 권고 [1][2][3] 및 NVD 링크를 참고 사이트로 제시 · 패치 전 노출 여부 점검 필요",
 "title": "KISA, Spring Boot·Spring LDAP 보안 업데이트 권고…3.x·2.7은 상용 지원 버전으로만 패치",
 "summary": "한국인터넷진흥원(KISA) 보호나라가 12월 3일 'Spring 제품 보안 업데이트 권고'를 새로 게시했다. 전날 NVD에 일괄 등재돼 보도된 Spring Boot·Spring Framework·Spring LDAP 결함 가운데 3건에 대한 국내 공식 권고다.\n\n대상은 Spring Boot의 경로 조작(CVE-2026-59414)과 중요 기능 인증 누락(CVE-2026-59411), Spring LDAP의 하드코딩 자격증명(CVE-2026-59367)이다. 해결 버전은 Spring Boot 4.1.3(4.1.2.1 Enterprise), 4.0.10(4.0.9.1 Enterprise)이며, 3.5.0~3.5.17은 3.5.18, 3.0.0~3.4.18은 3.4.19, 2.7.35 이하는 2.7.36으로 올려야 한다. 다만 이 세 계열의 수정 버전은 모두 'Enterprise' 표기로, 상용 지원 없이 오픈소스로만 쓰는 조직은 4.x로 올리는 것이 현실적인 경로다.\n\nSpring LDAP는 4.1.3(4.1.2.1 Enterprise), 4.0.7(4.0.6.1 Enterprise), 3.3.10, 3.2.20, 2.4.7(이상 Enterprise)로 수정 버전이 안내됐다. KISA는 참고 사이트로 spring.io 보안 권고 3건과 NVD 레코드를 제시하고, 영향 버전 사용자는 해결 방안에 따라 최신 버전으로 업데이트하라고 권고했다.\n\n공지 본문 첫 줄 업체명이 'VMware社'로 시작하는 템플릿 오기가 있으나, 취약점 번호·영향 버전·해결 버전·참고 링크는 Spring 보안 권고와 일치한다.",
 "pocDetail": "국내 Spring Boot 운영 조직에 실질적인 의미는 '패치 경로가 갈린다'는 점이다. 4.1·4.0 계열은 오픈소스 릴리스로 바로 올릴 수 있지만, 3.5·3.4·2.7 계열은 수정본이 Enterprise 지원 고객에게만 제공된다. 상용 지원 없이 3.x·2.7을 쓰는 서비스는 4.x 마이그레이션 계획 없이는 이 결함을 계속 안고 가게 된다.\n\nCVE-2026-59414는 경로 조작, CVE-2026-59411은 중요 기능에 대한 인증 누락이다. 둘 다 인증·접근 통제를 우회해 의도하지 않은 경로나 기능에 닿는 유형이라, 정적 리소스·파일 업로드·관리 엔드포인트를 외부에 열어 둔 서비스는 패치 전 노출 여부를 먼저 확인해야 한다. CVE-2026-59367은 내장 LDAP 서버의 하드코딩 자격증명으로, 테스트·데모 환경이 그대로 운영에 남아 있는 경우 위험이 커진다.\n\n전날 NVD 일괄 등재 보도에서는 CVSS와 영향 범위가 제품별로 흩어져 있었다. 이번 KISA 공지는 버전 표를 한곳에 정리해 줬다는 점에서, 사내 자산 목록과 대조하기에 더 실용적이다.",
 "action": "① Spring Boot 4.1.3·4.0.10 이상으로 우선 업데이트하고, Spring LDAP도 함께 올린다. ② 3.5·3.4·2.7 계열은 Enterprise 지원 계약 여부를 확인해 수정본(3.5.18·3.4.19·2.7.36) 적용 가능성을 판단하고, 불가하면 4.x 전환 일정을 세운다. ③ 패치 전에는 관리 엔드포인트·정적 리소스·파일 업로드 경로의 외부 노출을 점검하고, 내장 LDAP·데모 환경이 운영에 남아 있지 않은지 확인한다. ④ 자산 목록에서 Spring Boot 버전을 전수 조사해 지원 종료(EOL) 버전을 표시한다. ⑤ 공지 원문과 spring.io 권고를 함께 확인해 사내 패치 티켓에 버전 표를 첨부한다.",
 "links": [
  {"label": "Spring 제품 보안 업데이트 권고(KISA 보호나라, 2026-12-03)", "url": "https://www.boho.or.kr/kr/bbs/view.do?bbsId=B0000133&categoryCode=&menuNo=205020&nttId=72341&pageIndex=1"},
  {"label": "Spring Security: CVE-2026-59414(spring.io)", "url": "https://spring.io/security/cve-2026-59414"},
  {"label": "CVE-2026-59414(NVD)", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-59414"}
 ],
 "date": "2026-12-03"
}
data.append(item)
with io.open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('total', len(data))
