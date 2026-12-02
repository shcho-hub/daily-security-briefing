#!/usr/bin/env python3
"""2026-12-02 19시 라운드 — NVD 일괄 등재 Spring 취약점 추가."""
import json, sys, os

P = os.path.join(os.path.dirname(__file__), '..', 'data', '2026-12-02.json')
data = json.load(open(P, encoding='utf-8'))
have = {x['id'] for x in data}

new = []

new.append({
  "id": "2026-12-02-spring-boot-nvd-batch-cve-2026-59414",
  "category": "vuln",
  "severity": "critical",
  "severityLabel": "CVE-2026-59414 CVSS 3.1 9.1 Critical(경로 정규화 불일치 인증 우회) · CVE-2026-59411 9.1 Critical(Cloud Foundry Actuator 기본 보안 비활성) · CVE-2026-59378 8.2 High(Jersey 헬스 경로 인증 우회) + Medium 7건 · Spring Boot 2.7~4.1 전 계열 영향 · NVD 12/2 17:17 KST 일괄 등록",
  "pocStatus": "none",
  "pocLabel": "공개 PoC·실제 악용 증거 없음(12/2 19:00 기준) · CISA KEV 미등재 · 공식 권고 11/19, NVD 등록 12/2 08:17 UTC(17:17 KST)",
  "title": "NVD, Spring Boot 결함 10건 일괄 등재…경로 우회 CVE-2026-59414·59411 'CVSS 9.1'",
  "summary": "미국 국립표준기술연구소(NVD)가 12월 2일 17시 17분(한국시간) Spring Boot 보안 권고 10건을 한꺼번에 정식 등록했다. Spring 팀이 11월 19일 공개했던 권고들이 약 2주 만에 CVE 레코드와 CVSS 점수를 갖춘 것으로, 자동 스캐너·SBOM 점검 도구가 이제 이 결함들을 '알려진 취약점'으로 잡아내기 시작한다는 뜻이다.\n\n가장 높은 점수는 두 건이다. CVE-2026-59414(CVSS 3.1 9.1, CWE-647)는 `EndpointRequest`·`PathRequest`로 만든 요청 매처가 후행 슬래시(/)가 붙은 경로를 제대로 처리하지 못해 보안 규칙이 의도한 경로에 적용되지 않고, 그 경로가 인증 없이 열리는 문제다. CVE-2026-59411(CVSS 3.1 9.1, CWE-306)은 Actuator를 쓰는 서블릿 기반 애플리케이션을 Cloud Foundry에 배포하면 Spring Boot의 기본 웹 보안이 꺼져버리는 결함이다. 리액티브 애플리케이션이나 자체 보안 설정을 둔 서블릿 앱은 영향받지 않는다.\n\nCVE-2026-59378(CVSS 8.2, CWE-288)은 Jersey 기반 애플리케이션에서 Actuator 헬스 엔드포인트와 같은 경로에 인증이 필요한 JAX-RS 리소스가 매핑돼 있을 때 인증을 우회할 수 있는 문제다. 나머지 7건은 모두 Medium이다.\n\n영향 범위는 Spring Boot 4.1.0~4.1.2, 4.0.0~4.0.9, 3.5.0~3.5.17, 3.0.0~3.4.18이며, 59414·59413·59409·59408·59407·59373은 2.7.35 이하까지 포함한다. 수정 버전은 OSS 기준 4.1.3·4.0.10이고, 3.5.18·3.4.19·2.7.36은 Enterprise Support 전용이다. 즉 3.5·3.4·2.7 계열을 쓰는 OSS 사용자는 공개된 OSS 수정판이 없다.",
  "pocDetail": "이번 묶음에서 실무적으로 가장 위험한 것은 점수 9.1 두 건이 아니라 '경로 매칭'과 '기본 보안 설정'이 동시에 흔들린다는 점이다. CVE-2026-59414는 공격자가 `/admin` 대신 `/admin/`로 요청하면 매처가 이를 다른 경로로 판단해 인가 규칙을 건너뛰게 만든다. 보안 설정은 맞게 써 놓았는데도 특정 표기만으로 우회되는 유형이라, 코드 리뷰로는 잘 드러나지 않고 실제 요청을 던져봐야 확인된다. CVE-2026-59411은 배포 환경(Cloud Foundry)에 따라 기본 보안이 조용히 꺼지는 유형으로, 애플리케이션 코드에는 아무 흔적이 남지 않는다.\n\nCVE-2026-59378은 조건이 좁다. Jersey 스타터를 쓰고, Actuator와 Spring Security가 함께 있고, 헬스 경로를 애플리케이션 리소스와 겹쳐 매핑한 경우에만 성립한다. Spring 팀도 \"프로덕션에서 이 구성은 드물 것\"이라고 밝혔다. 다만 조건이 맞으면 헬스 경로 아래의 업무 리소스가 인증 없이 노출된다.\n\nMedium 7건은 대부분 '설정이 미묘하게 어긋나 보호가 반쪽이 되는' 유형이다. CVE-2026-59410(6.8)은 JDK HttpClient에서 InetAddressFilter가 최초 요청에만 적용되고 302 리다이렉트 대상에는 적용되지 않아, 공격자 URL이 내부 주소로 리다이렉트하면 내부 응답 본문이 그대로 반환된다(SSRF). CVE-2026-59413(5.3)은 Actuator의 `@Selector` 값을 경로 대신 쿼리 파라미터로 지정할 수 있어 보안 매칭이 어긋난다. CVE-2026-59412(5.3)는 InetAddressFilter의 '0 bits' 마스크(0.0.0.0/0, ::0/0)가 IPv4와 IPv6를 모두 매칭해 필터 의도와 반대로 동작한다. CVE-2026-59409(5.5)는 heapdump 엔드포인트가 힙을 다른 사용자가 읽을 수 있는 임시 파일로 남기고, CVE-2026-59407(5.5)은 Buildpacks로 컨테이너 이미지를 만들 때 4KB가 넘는 레이어가 세계 읽기 가능한 임시 파일에 기록된다. CVE-2026-59408(5.0)은 Maven 플러그인의 start 골이 인증 없는 JMX를 모든 인터페이스에 바인딩해 원격 코드 실행 경로를 만들고, CVE-2026-59373(5.0)은 Redis SSL 연결에서 호스트명 검증을 하지 않는다.\n\nNVD 등재가 늦었다는 점도 봐야 한다. 권고는 11월 19일에 나왔지만 CVE 레코드가 없던 2주 동안은 대부분의 스캐너가 이 결함을 보고하지 않았다. 반대로 지금부터는 갑자기 경보가 쏟아질 수 있으니, 이미 알고 있던 항목인지 확인하지 않고 '신규 취약점'으로 오인해 대응 우선순위를 흔들지 않는 것이 중요하다.",
  "action": "① Spring Boot 4.1.3·4.0.10(OSS)으로 올린다. 3.5·3.4·2.7 계열 OSS 사용자는 Enterprise Support 없이는 수정판이 없으므로 아래 완화책을 먼저 적용한다. ② CVE-2026-59414: 인가 규칙이 걸린 경로에 후행 슬래시를 붙여 실제로 차단되는지 확인하고, 매처를 경로 패턴 단위로 재점검한다. ③ CVE-2026-59411: Cloud Foundry 배포 앱은 자체 SecurityFilterChain을 명시적으로 정의해 기본 보안 비활성화를 우회한다. ④ CVE-2026-59378: Jersey 앱에서 Actuator 헬스 경로(management.endpoints.web.base-path=/, probes 추가 경로 포함)와 겹치는 JAX-RS 리소스를 제거한다. ⑤ CVE-2026-59410: InetAddressFilter를 쓰는 JDK HttpClient 코드는 리다이렉트를 끄거나 다른 클라이언트로 교체한다. ⑥ CVE-2026-59409·59407: JVM 임시 디렉터리를 해당 사용자만 접근 가능한 경로로 지정한다. ⑦ CVE-2026-59408: Maven start 골 사용 시 JMX를 끄거나 로컬만 바인딩한다. ⑧ Actuator 엔드포인트는 외부에 노출하지 말고, 노출이 필요하면 인증·IP 제한을 건다.",
  "links": [
    {"label": "Spring 공식 권고 CVE-2026-59414 — EndpointRequest·PathRequest 후행 슬래시 경로 매칭(2026-11-19, Critical)", "url": "https://spring.io/security/cve-2026-59414"},
    {"label": "Spring 공식 권고 CVE-2026-59411 — Cloud Foundry 배포 시 기본 서블릿 보안 비활성(2026-11-19, Critical)", "url": "https://spring.io/security/cve-2026-59411"},
    {"label": "Spring 공식 권고 CVE-2026-59378 — Jersey Actuator 헬스 경로 인증 우회(2026-11-19, High 8.2)", "url": "https://spring.io/security/cve-2026-59378"},
    {"label": "NVD CVE-2026-59414 — 2026-12-02 08:17 UTC 등록·CVSS 3.1 9.1", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-59414"}
  ],
  "date": "2026-12-02"
})

new.append({
  "id": "2026-12-02-spring-framework-cve-2026-59374-databinding",
  "category": "vuln",
  "severity": "high",
  "severityLabel": "CVE-2026-59374 CVSS 3.1 7.5 High · DataBinder allowedFields/disallowedFields 규칙 우회로 제외한 중첩·맵·리스트 인덱스 필드에 값 주입 · Spring Framework 5.2~7.0 전 계열 · OSS 수정 7.0.11",
  "pocStatus": "none",
  "pocLabel": "공개 PoC·실제 악용 증거 없음(12/2 19:00 기준) · CISA KEV 미등재 · NVD 12/2 17:17 KST 등록 · 조건(정확 패턴 disallowedFields·와일드카드 없음) 충족 시에만 성립",
  "title": "Spring Framework 데이터 바인딩 규칙 우회(CVE-2026-59374, CVSS 7.5)…'금지 필드'에 값이 들어간다",
  "summary": "Spring Framework의 데이터 바인딩 규칙을 우회해 애플리케이션이 명시적으로 막아 둔 필드에 값을 써 넣을 수 있는 결함 CVE-2026-59374가 12월 2일 NVD에 정식 등록됐다. CVSS 3.1은 7.5(High)이고, 무결성에만 영향(I:H)을 주며 기밀성·가용성 영향은 없다.\n\n성립 조건은 세 가지가 모두 맞아야 한다. 애플리케이션이 사용자 입력 파라미터를 객체에 바인딩하고, `disallowedFields`에 정확한 필드명 패턴을 지정하거나 제한적인 `allowedFields`를 쓰고, 와일드카드 형태의 `disallowedFields`나 더 엄격한 `allowedFields`는 두지 않아야 한다. 이 조건에서 공격자는 중첩 객체·맵 키·리스트 인덱스로 표현되는 필드를 조작해 바인딩에서 제외한 속성에 값을 넣을 수 있다.\n\n영향 버전은 Spring Framework 7.0.0~7.0.10, 6.2.0~6.2.20, 6.1.0~6.1.29, 6.0.0~6.0.32, 5.3.0~5.3.50, 5.2.26.RELEASE 이하다. OSS 수정판은 7.0.11이며, 7.0.10.1·6.2.21·6.1.30·6.0.33·5.3.51·5.2.27.RELEASE는 Enterprise Support 전용이다.",
  "pocDetail": "데이터 바인딩은 Spring MVC에서 폼을 객체로 받는 가장 흔한 방식이고, `disallowedFields`는 '이 필드는 사용자가 못 바꾸게' 막는 안전장치로 널리 쓰인다. 예를 들어 회원 정보 수정 폼에서 `role`, `point`, `owner.id` 같은 필드를 막아 두는 식이다. 이번 결함은 그 목록이 중첩·맵·인덱스 형태를 만나면 빗나간다는 것이다.\n\n공격자는 `orders[0].price`, `attrs[role]`, `user.role` 같은 형태로 파라미터를 보내 막아 둔 속성에 값을 넣는다. 결과적으로 권한 상승(role 변경), 금액·포인트 조작, 소유자 변경 같은 비즈니스 로직 우회가 가능해진다. CVSS가 무결성만 높게 평가한 이유도 여기에 있다. 정보가 새는 것이 아니라 값이 바뀐다.\n\n조건이 '정확한 패턴만 지정 + 와일드카드 없음'이라 모든 앱이 해당하지는 않는다. 반대로 말하면, `setDisallowedFields(role)`처럼 한 줄로 막아 두고 안심한 코드가 정확히 이 조건에 걸린다. 점검은 소스에서 `setAllowedFields`/`setDisallowedFields` 호출을 모두 찾고, 그 목록이 중첩·컬렉션 속성까지 덮는지 확인하는 방식으로 한다. @InitBinder에서 필드 목록을 화이트리스트로 좁히고 와일드카드(`*`) 패턴을 함께 두는 것이 가장 확실한 완화다.",
  "action": "① Spring Framework 7.0.11(OSS)로 업그레이드한다. 6.x·5.x는 Enterprise Support 수정판이므로, OSS만 쓴다면 아래 완화를 적용한다. ② @InitBinder에서 `setAllowedFields`를 화이트리스트로 쓰고, `setDisallowedFields`에 와일드카드 패턴(`*role*`, `*.owner.*` 등)을 함께 지정해 중첩·인덱스 표기까지 차단한다. ③ 폼 바인딩 대상 객체에 권한·금액·소유자 같은 민감 필드를 두지 말고, 별도 DTO로 분리해 필요한 필드만 매핑한다. ④ 컨트롤러 로그에서 `[`, `]`, `.`이 들어간 파라미터명(예: attrs[role], orders[0].price)을 탐지해 비정상 바인딩 시도를 모니터링한다. ⑤ 바인딩 이후 서버 측에서 권한·금액을 재검증하는 로직이 있는지 확인한다(방어의 최후 수단).",
  "links": [
    {"label": "Spring 공식 권고 CVE-2026-59374 — DataBinder 인덱스 타입 데이터 바인딩 규칙 우회(2026-11-19, High)", "url": "https://spring.io/security/cve-2026-59374"},
    {"label": "NVD CVE-2026-59374 — 2026-12-02 08:17 UTC 등록·CVSS 3.1 7.5", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-59374"}
  ],
  "date": "2026-12-02"
})

new.append({
  "id": "2026-12-02-spring-ldap-cve-2026-59367",
  "category": "vuln",
  "severity": "critical",
  "severityLabel": "CVE-2026-59367 CVSS 3.1 9.4 Critical · spring-ldap-test 내장 LDAP 서버가 모든 인터페이스에 바인딩+하드코딩된 관리자 자격증명 · Spring LDAP 2.4~4.1 · OSS 수정 4.1.3·4.0.7",
  "pocStatus": "none",
  "pocLabel": "공개 PoC·실제 악용 증거 없음(12/2 19:00 기준) · CISA KEV 미등재 · NVD 12/2 17:17 KST 등록 · 테스트·CI 환경 노출 시 성립",
  "title": "같은 날 등재된 Spring LDAP CVE-2026-59367(CVSS 9.4)…내장 LDAP 서버가 '공개된 관리자 비밀번호'로 열린다",
  "summary": "Spring Boot·Framework와 같은 NVD 일괄 등록 묶음에 Spring LDAP의 결함 CVE-2026-59367도 포함됐다. 이 묶음에서 가장 높은 CVSS 3.1 9.4(Critical)다. `spring-ldap-test`가 제공하는 `EmbeddedLdapServer`가 호스트의 모든 네트워크 인터페이스에서 수신하고, 관리자 바인딩 자격증명이 라이브러리에 고정값으로 들어 있어 포트에 닿을 수 있는 누구나 디렉터리 관리자로 인증할 수 있다.\n\n본래 이 서버는 테스트 픽스처로, 실행 중인 머신 안에서만 쓰이도록 의도된 것이다. 그러나 수신 주소가 루프백으로 제한되지 않아 공유 CI 에이전트, 공유 개발망, 포트를 공개한 컨테이너처럼 외부에서 접근 가능한 환경에서는 인증 없이 디렉터리 항목을 읽고, 추가·수정·삭제할 수 있다.\n\n영향 버전은 Spring LDAP 4.1.0~4.1.2, 4.0.0~4.0.6, 3.3.0~3.3.9, 3.2.0~3.2.19, 2.4.6 이하다. OSS 수정판은 4.1.3과 4.0.7이고, 4.1.2.1·4.0.6.1·3.3.10·3.2.20·2.4.7은 Enterprise Support 전용이다.",
  "pocDetail": "이 결함의 특징은 '프로덕션 코드가 아니라 테스트 의존성'에서 터진다는 점이다. spring-ldap-test는 보통 test 스코프에 넣지만, 컨테이너 이미지에 테스트 의존성이 함께 패키징되거나, 통합 테스트용 서비스가 CI 러너·개발 서버에 상시 떠 있는 경우가 흔하다. 그 순간 '테스트용' 서버가 네트워크에 열린 관리자 계정이 된다.\n\n공격자가 할 수 있는 일은 디렉터리 내용 조작이다. 테스트 데이터라 해도 실제 사용자 정보를 복제해 쓰는 경우가 있고, 더 중요한 것은 이 디렉터리를 신뢰하는 다른 시스템(인증 위임, 사용자 조회 연계)이 같은 망에 있을 때다. 거기서는 '테스트용 LDAP'이 신뢰 원천이 되어 계정 추가나 권한 변경으로 이어진다.\n\n점검은 두 갈래다. 빌드 산출물에 spring-ldap-test가 들어가는지(runtime/test 스코프 확인, 컨테이너 이미지 내 jar 목록 검사), 그리고 현재 떠 있는 프로세스가 10389 등 LDAP 포트를 0.0.0.0으로 리스닝하는지다. 후자는 `ss -lntp` 한 번으로 확인된다. 수정판이 나온 지금은 4.1.3·4.0.7로 올리는 것이 가장 간단하고, 올릴 수 없다면 테스트 실행 시 임베디드 서버를 루프백에만 바인딩하도록 설정하고 CI 네트워크에서 포트를 차단해야 한다.",
  "action": "① Spring LDAP를 4.1.3 또는 4.0.7(OSS)로 업그레이드한다. ② spring-ldap-test 의존성이 테스트 스코프에만 있는지 확인하고, 운영 컨테이너 이미지에 포함되지 않게 빌드 설정을 점검한다. ③ CI 러너·개발 서버에서 10389 등 LDAP 포트가 0.0.0.0에 열려 있는지 확인하고, 열려 있으면 즉시 루프백 바인딩으로 바꾸거나 방화벽으로 차단한다. ④ 공유 CI·개발망에서 임베디드 LDAP에 접속한 기록이 있는지 확인하고, 의심되면 해당 망에서 쓰는 연계 계정 자격증명을 재발급한다. ⑤ 테스트 픽스처가 실제 사용자 데이터를 복제해 쓰지 않도록 더미 데이터로 대체한다.",
  "links": [
    {"label": "Spring 공식 권고 CVE-2026-59367 — spring-ldap-test 내장 LDAP 서버 하드코딩 관리자 자격증명(2026-11-19, Critical)", "url": "https://spring.io/security/cve-2026-59367"},
    {"label": "NVD CVE-2026-59367 — 2026-12-02 08:17 UTC 등록·CVSS 3.1 9.4", "url": "https://nvd.nist.gov/vuln/detail/CVE-2026-59367"}
  ],
  "date": "2026-12-02"
})

added = [x for x in new if x['id'] not in have]
data.extend(added)
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('added', len(added), 'total', len(data))
