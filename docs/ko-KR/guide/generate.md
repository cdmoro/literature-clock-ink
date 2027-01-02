# 이미지 생성

## 기본 디자인으로 생성

기본 디자인으로 이미지를 생성하려면 프로젝트 폴더에서 이 명령을 실행하세요. 지정한 언어의 이미지가 분당 한 장씩 images/에 생성됩니다.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales ko-KR
```

## 고급 CLI 옵션

이 고급 안내에서는 터미널에서 이미지 시계를 생성하는 방법을 설명합니다. 일반적인 사용은 웹에서 텍스트 시계를 디자인하고 다운로드하세요.

[CLI](/ko-KR/guide/cli)

<a id="interactive-preview"></a>

## 로컬 대화형 미리 보기

`generate`의 빠른 샘플 외에도 `python3 clock.py preview`를 실행하면 설정을 시험하고 실제 PNG를 확인할 수 있는 로컬 대화형 미리 보기가 열립니다.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
