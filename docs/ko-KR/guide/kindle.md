# Kindle

## 시작하기 전에

KOReader가 설치되어 작동하는 Kindle, 데이터 USB 케이블, 프로젝트가 있는 컴퓨터가 필요합니다. 충전하고 개인 파일을 백업하세요.

## 단계 1 · 이미지 선택

[시작하기](/ko-KR/guide/start)

시작 안내에 따라 Python과 의존성을 준비하세요. 모델 프로필을 선택하세요. Paperwhite 2 또는 3은 paperwhite-1을 paperwhite-2 또는 paperwhite-3으로 바꾸세요. 전체 생성은 언어당 이미지 1,440개를 만듭니다. 여유 공간을 확인하세요.

일반 해상도

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[시계 디자인하기](/ko-KR/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales ko-KR
```

[Python 미리 보기](/ko-KR/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales ko-KR --out LiteraryClock
```

## 단계 2 · Kindle에 복사

USB로 Kindle을 연결하고 저장소를 여세요.

LiteraryClock을 Kindle 루트에 복사하세요. 파일은 /mnt/us/LiteraryClock/player.conf에 있어야 합니다.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    ko-KR/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## KOReader 터치 제어

literaryclock.koplugin을 KOReader의 plugins 폴더에 직접 복사하세요. Kindle을 꺼내고 KOReader를 다시 시작하세요. 메뉴에서 Literature Clock을 선택하세요. 화면을 터치해 일시 정지, 재개 또는 종료하세요. KUAL로 KOReader를 열 수 있습니다.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="이전 이름이 표시된 KOReader 메뉴." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>이전 이름이 표시된 KOReader 메뉴.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## 일상 사용

KOReader 메뉴에서 Literature Clock을 여세요. 플러그인은 Kindle 시간에 따라 이미지를 선택하고 활성 상태에서 매분 갱신합니다. 화면을 터치해 일시 정지, 재개 또는 종료하세요. 컴퓨터는 연결하지 않아도 됩니다. 절전 시 갱신이 중단될 수 있습니다. 잠시 후 분이 바뀌는지 확인하세요.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Literature Clock을 표시하는 Kindle Paperwhite 1." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Literature Clock을 표시하는 Kindle Paperwhite 1.</figcaption>
</figure>

## Kindle 절전 방지

KOReader에서 도구 (🔧) → 추가 도구 → Keep alive를 여세요. Stay alive를 누르면 알림을 닫은 후에도 Kindle이 깨어 있습니다. 이후 Literature Clock을 여세요. 일반 절전으로 돌아가려면 Keep alive를 열고 Close를 선택하세요. 배터리를 더 사용합니다. KOReader가 예기치 않게 종료되면 Keep alive를 열고 Close를 누르세요. 화면을 터치하지 않고 시간이 진행되는지 확인하세요.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="도구 탭에서 More tools를 여세요." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>도구 탭에서 More tools를 여세요.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="도구 메뉴에서 Keep alive가 활성화되어 있습니다." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>도구 메뉴에서 Keep alive가 활성화되어 있습니다.</figcaption>
</figure>

## 언어 설정

rotate로 다른 컬렉션을 생성하면 언어가 번갈아 표시됩니다. Kindle에서는 LiteraryClock 이름을 유지하세요.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## 확인 및 문제 해결

Kindle 루트의 LiteraryClock/player.conf와 이미지, KOReader plugins의 플러그인을 확인하세요. KOReader를 다시 시작하세요. 시간이 틀리면 Kindle 설정의 기기 시간을 확인하세요. 이미지가 멈추면 절전 여부를 확인하세요.

[참고 튜토리얼 · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
