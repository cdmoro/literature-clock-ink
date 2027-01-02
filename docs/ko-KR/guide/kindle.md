# Kindle

## KOReader 텍스트 시계

KOReader용 텍스트 시계를 디자인하고 다운로드하세요. Python은 필요하지 않습니다.

[KOReader 텍스트 시계](/en/guide/text-clock)

<details>
<summary>고급 CLI · Kindle</summary>

## 시작하기 전에

KOReader가 작동하는 Kindle, USB 데이터 케이블, 컴퓨터가 필요합니다. Kindle을 충전하고 파일을 백업하세요.

## 단계 1 · 이미지 준비

[고급 CLI](/ko-KR/guide/cli) · [시계 다운로드](/ko-KR/guide/releases)

::: info
플러그인이 최신이면 업데이트할 때만 다시 복사하세요. 시계를 설치하거나 변경하려면 이미지와 설정을 복사하세요.
:::

## 단계 2 · Kindle에 복사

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

## 단계 3 · KOReader 열기

컴퓨터에서 Kindle을 안전하게 꺼내세요. Kindle 홈 화면에서 KOReader를 여세요. KUAL을 사용하면 거기서 KOReader를 선택하세요. 복사 중 이미 열려 있었다면 종료 후 다시 열어 플러그인을 인식하게 하세요.

## 단계 4 · Literature Clock 열기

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

</details>
