# E-reader

전자책 리더에 Literature Clock을 설치할 때 시계는 KOReader 플러그인을 사용합니다. Kindle, Kobo, PocketBook 등 KOReader가 설치되어 작동하는 기기가 필요합니다.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## KOReader 텍스트 시계

KOReader용 텍스트 시계를 디자인하고 다운로드하세요. Python은 필요하지 않습니다.

[KOReader 텍스트 시계](/en/guide/text-clock)

## Kindle 설치 예시

이 예는 Kindle에서 시험했습니다. 플러그인은 /mnt/us/LiteratureClock을 사용합니다. Kobo와 PocketBook에서는 경로와 절전 동작의 조정 및 검증이 필요합니다.

[Kindle](/ko-KR/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>고급 CLI</summary>

## 여러 시계 설치

플러그인 하나로 KOReader에서 여러 시계를 선택할 수 있습니다. 각 시계에는 자체 이미지와 설정이 있습니다.

1. 각 시계에 다른 --clock-name을 지정하세요. 출력 폴더는 같아도 됩니다.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. LiteratureClock을 Kindle에 복사하고 기존 폴더와 병합하세요. 시계는 이미 LiteratureClock/clocks에 있습니다.

```text
LiteratureClock/
  clocks/
    espanol-clasico/
      player.conf
      es-ES/
        0000.png
        ...
    english_dark/
      player.conf
      en-US/
        0000.png
        ...
```

3. KOReader는 폴더 이름의 하이픈과 밑줄을 공백으로 바꿉니다. english_dark는 english dark로 표시됩니다.

4. KOReader → Literature Clock에서 시계를 선택하세요. LiteratureClock 바로 아래의 유효한 player.conf도 기본 시계로 표시됩니다.


</details>
