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

## Kindle 설치 예시

이 예는 Kindle에서 시험했습니다. 플러그인은 /mnt/us/LiteratureClock을 사용합니다. Kobo와 PocketBook에서는 경로와 절전 동작의 조정 및 검증이 필요합니다.

### 시작하기 전에

KOReader가 작동하는 Kindle, USB 데이터 케이블, 컴퓨터가 필요합니다. Kindle을 충전하고 파일을 백업하세요.

### 단계 1 · 이미지 준비

시계 디자인으로 모음을 만들거나 이미지 다운로드로 기본 패키지를 받으세요. LiteratureClock과 literatureclock.koplugin 폴더가 준비되면 2단계로 진행하세요.

- [시계 디자인하기](/ko-KR/design-your-clock)
- [이미지 다운로드](/ko-KR/guide/releases)

::: info
플러그인이 최신이면 업데이트할 때만 다시 복사하세요. 시계를 설치하거나 변경하려면 이미지와 설정을 복사하세요.
:::

### 단계 2 · Kindle에 복사

Kindle을 USB로 연결하세요. 압축을 푼 ZIP 폴더 또는 생성 결과 폴더를 여세요. 복사할 두 폴더가 있습니다.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    ko-KR/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

literatureclock.koplugin을 Kindle의 koreader/plugins/에 복사하세요.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### 단계 3 · KOReader 열기

컴퓨터에서 Kindle을 안전하게 꺼내세요. Kindle 홈 화면에서 KOReader를 여세요. KUAL을 사용하면 거기서 KOReader를 선택하세요. 복사 중 이미 열려 있었다면 종료 후 다시 열어 플러그인을 인식하게 하세요.

### 단계 4 · Kindle 절전 방지

KOReader에서 도구 (🔧) → 추가 도구 → Keep alive를 여세요. Stay alive를 누르면 알림을 닫은 후에도 Kindle이 깨어 있습니다. 일반 절전으로 돌아가려면 Keep alive를 열고 Close를 선택하세요. 배터리를 더 사용합니다. KOReader가 예기치 않게 종료되면 Keep alive를 열고 Close를 누르세요. 화면을 터치하지 않고 시간이 진행되는지 확인하세요.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="도구 탭에서 More tools를 여세요." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>도구 탭에서 More tools를 여세요.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="도구 메뉴에서 Keep alive가 활성화되어 있습니다." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>도구 메뉴에서 Keep alive가 활성화되어 있습니다.</figcaption>
</figure>

### 단계 5 · Literature Clock 열기

KOReader 메뉴에서 Literature Clock을 터치하세요. Kindle의 현재 시간에 맞는 이미지가 표시됩니다. 화면을 터치해 일시 정지, 재개 또는 종료하세요.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="이전 이름이 표시된 KOReader 메뉴." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>이전 이름이 표시된 KOReader 메뉴.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Literature Clock을 표시하는 Kindle Paperwhite 1." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Literature Clock을 표시하는 Kindle Paperwhite 1.</figcaption>
</figure>

완료입니다. 컴퓨터 연결 없이 작동합니다. 몇 분 후 시간이 바뀌는지 확인하세요.

<details>
<summary>확인 및 문제 해결</summary>

Kindle 루트의 LiteratureClock/player.conf와 이미지, KOReader plugins의 플러그인을 확인하세요. KOReader를 다시 시작하세요. 시간이 틀리면 Kindle 설정의 기기 시간을 확인하세요. 이미지가 멈추면 절전 여부를 확인하세요.

</details>

[참고 튜토리얼 · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

