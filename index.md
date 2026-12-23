---
title: 실습 홈
---

# MS-4019 수강생 실습 가이드

강사 시연 후 Lab 1부터 순서대로 따라 합니다. 스크린샷의 빨간 박스는 클릭할 항목이나 확인할 결과입니다.

<a class="button" href="{{ '/guide.html' | relative_url }}">실습 시작 전 준비</a>
<a class="button button-secondary" href="{{ '/files/' | relative_url }}">실습 파일 받기</a>

## 실습 목록

{% for lab in site.data.labs %}
### [Lab {{ lab.number }}. {{ lab.title }}]({{ lab.path | relative_url }})

{{ lab.description }}
{% endfor %}

## 실습 시 유의사항

- 강사가 지정한 Microsoft 365 Copilot 실습 계정만 사용합니다.
- Outlook 메일은 수신자 없이 초안으로만 저장합니다. Teams 업로드는 승인된 실습 채널에서만 합니다.
- 사용자 추가, 권한 변경, 링크 배포, 조직 카탈로그 제출 및 삭제는 하지 않습니다.

[촬영·검증 현황]({{ '/Lab-Results.html' | relative_url }})
