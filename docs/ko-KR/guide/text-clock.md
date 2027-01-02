# KOReader 텍스트 시계

KOReader용 텍스트 시계를 디자인하고 다운로드하세요. Python은 필요하지 않습니다.

[시계 디자이너](/ko-KR/design-your-clock)에서 “Text for KOReader”를 선택하고 시계를 설정한 뒤 다운로드하세요. 시계, 플러그인 또는 설치 안내가 포함된 두 항목을 함께 다운로드할 수 있습니다. 통합 ZIP에는 `LiteratureClock/`과 `koreader/plugins/`가 들어 있습니다.

텍스트 시계는 인용문을 JSON 파일에 저장하고 KOReader가 화면에 표시합니다. 여러 언어를 사용하면 KOReader가 매분 무작위로 언어를 선택하며, 시계 조작 메뉴에서 언어를 고정할 수도 있습니다. 언어는 하나 또는 여러 개를 설정할 수 있습니다.

## 설치

`LiteratureClock/`을 Kindle 저장 공간에 복사하고 `literatureclock.koplugin/`을 `koreader/plugins/`에 복사하세요. KOReader를 다시 시작하고 Literature Clock을 여세요. 기존 시계를 유지하려면 새 카탈로그를 `LiteratureClock/name/`에 넣으세요.

선택한 시계를 KOReader 절전 화면에 표시하려면 KOReader 기본 메뉴에서 **Clock on sleep screen**을 켜세요. 기기가 절전 상태에 들어갈 때 플러그인이 시계를 그리며, 이미지는 다음에 깨어났다가 다시 절전할 때까지 고정됩니다. 처음에는 설치된 첫 번째 시계를 사용하고, 다른 시계를 열면 그 시계가 선택됩니다.

배포되는 텍스트 패키지에는 `LiteratureClock/`이 포함됩니다. KOReader 플러그인도 별도로 다운로드하세요.
