# 명령줄 옵션

이 페이지에서는 clock.py 옵션을 설명합니다. 터미널에서 옵션 이름과 값은 그대로 사용하세요.

```sh
python3 clock.py generate --locales ko-KR
```

## 화면과 레이아웃

`--device`는 기기 프로필을 선택합니다(`devices`로 목록 확인). `--layout vertical|horizontal`은 방향을, `--width`와 `--height`는 사용자 지정 크기를 설정합니다. `--body-align auto|left|center|right`는 인용문 정렬을, `--font-weight regular|bold`는 굵기를 정합니다. `--header`는 머리글 내용, `--header-text`는 `{{time}}`, `{{locale}}`, `{{language}}`를 사용할 사용자 지정 텍스트, `--header-align`은 정렬을 설정합니다. `--attribution`과 `--attribution-align`은 제목과 작가 표시를 설정합니다.

## 글꼴

`--font serif|sans|monospace`, Google Fonts 패밀리 이름을 받는 `--google-font`, 로컬 TTF/OTF 파일 경로를 받는 `--local-font`를 사용합니다. 사용자 지정 글꼴 옵션 둘은 함께 사용할 수 없습니다. Google Fonts 첫 다운로드에는 인터넷 연결이 필요합니다.

## 배경, 테두리, 색상

`--background-style`은 내장 배경(`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`)을 선택합니다. `--background-photo`는 로컬 PNG, JPEG, WebP 이미지(최대 10 MB, 25메가픽셀)를 사용합니다. `--border`는 테두리를 선택합니다. `--theme light|dark`와 `--display mono|color`는 팔레트를 설정하며 `--text-color`, `--highlight-color`, `--background-color`로 사용자 지정 색을 지정합니다.

## 언어와 생성

`--locales`는 하나 이상의 언어 코드 또는 `all`을 받습니다. `--mode single|fixed|rotate`는 고정 언어 또는 순환을 선택합니다. `--out`은 출력 폴더, `--clock-name`은 시계 이름을 정합니다. `--overwrite`는 기존 이미지를 덮어쓰고 `--no-review`는 샘플 확인을 건너뜁니다. `--include-unsafe`와 `--config`는 하위 명령 앞에 지정합니다.

`--locales`를 생략하고 프로젝트 파일이 자동 선택으로 설정되어 있으면, 지원되는 경우 시스템 로캘을 사용하고 그렇지 않으면 영국 영어(`en-GB`)를 사용합니다.

`--footer-style`은 이전 디자인과의 호환성을 위한 레거시 옵션입니다.

## 기타 명령

`sample`은 이미지 한 장을 만들고 `preview`는 대화형 미리보기를 엽니다(`--port`로 포트 변경). `export`는 카탈로그를 내보내고 `frame`은 이미지 경로를 출력합니다. `devices`와 `languages`는 목록을, `validate`는 설정을 표시합니다.

하위 명령 옵션: `sample`은 `--out`과 `--time`, `preview`는 `--port`, `export`는 `--out`을 받습니다. `frame`에는 `--time`이 필수이며 `--dir`도 지정할 수 있습니다.

```sh
python3 clock.py generate --locales ko-KR
```
