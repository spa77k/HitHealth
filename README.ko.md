# HitHealth

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **한국어**

HitHealth는 방금 공격한 몹이나 플레이어의 이름과 남은 HP를 공격한 사람에게만 보여 주는 Paper 플러그인입니다. 기본 표시 위치는 단축바 위의 액션바입니다. 화면 위쪽의 보스바로 바꾸거나 두 곳에 모두 표시할 수 있습니다.

```
좀비 ❤ 12.0/20.0
```

## 요구 사항

- **서버:** Paper 26.2 또는 26.3. [Paper 시작 안내](https://docs.papermc.io/paper/getting-started/)에 따라 Java 25 이상으로 서버를 실행합니다.
- **플러그인 빌드 대상:** Java 21과 Paper API `1.21.4`. 서버 실행에는 Paper 자체의 Java 요구 사항이 적용됩니다.
- **필수 플러그인:** 없음. [플레이스홀더](#placeholderapi)를 쓰려면 [PlaceholderAPI 2.12.3 이상](https://github.com/PlaceholderAPI/PlaceholderAPI/releases)을 설치합니다.
- Geyser를 통해 접속한 베드락 에디션 플레이어에게도 표시됩니다.

## 설치

1. [HitHealth 1.0.0 릴리스](https://github.com/spa77k/HitHealth/releases/tag/v1.0.0)에서 `hithealth-1.0.0.jar`를 다운로드합니다.
2. Paper 서버의 `plugins/` 폴더에 JAR를 넣고 서버를 재시작합니다.
3. 서버에 접속해 몹을 공격합니다. 액션바에 대상의 이름과 HP가 나오면 설치가 완료된 것입니다.

처음에는 설정을 바꿀 필요가 없습니다. 첫 실행 시 `plugins/HitHealth/config.yml`이 생성됩니다. 내 화면에서 표시를 끄려면 `/hithealth off`, 다시 켜려면 `/hithealth on`을 입력합니다.

## 표시 내용

- 직접 공격뿐 아니라 자신이 쏜 발사체(활, 쇠뇌, 삼지창 등)와 길들인 펫(늑대 등)의 공격에도 표시됩니다. 펫의 공격은 주인이 접속해 있을 때만 표시됩니다.
- 이름을 붙인 몹은 그 이름을, 그 외의 몹은 각 플레이어의 클라이언트 언어로 된 몹 이름을 표시합니다.
- HP 글자 색은 남은 HP 비율에 따라 바뀝니다. 기본값은 50% 이상 초록, 25% 이상 노랑, 25% 미만 빨강입니다.
- HP는 올림해서 표시하므로 살아 있는 대상이 `0.0`으로 보이지 않습니다. 처치한 대상은 `0.0`으로 표시됩니다.
- 선택 기능: 최근 공격의 피해량, 텍스트 HP 바(`<bar>`), 정해진 시간 동안 계속 표시.
- 갑옷 거치대 공격과 자기 자신에게 준 피해는 표시하지 않습니다. 월드나 엔티티 유형을 지정해 제외할 수도 있습니다.
- 명령어 메시지는 플레이어의 클라이언트 언어에 맞춰 영어, 일본어, 중국어(모든 `zh` 언어에서 간체), 한국어로 표시됩니다. 그 외의 언어와 콘솔에서는 영어입니다.

## 명령어

| 명령어 | 하는 일 | 권한 |
|---|---|---|
| `/hithealth` | 내 HP 표시 켜기/끄기 전환 | `hithealth.toggle` |
| `/hithealth on` | 내 HP 표시 켜기 | `hithealth.toggle` |
| `/hithealth off` | 내 HP 표시 끄기 | `hithealth.toggle` |
| `/hithealth reload` | `config.yml` 다시 불러오기 | `hithealth.reload` |

전환, `on`, `off`는 플레이어만 사용할 수 있습니다. `reload`는 콘솔에서도 실행할 수 있습니다. 표시를 끈 플레이어는 `plugins/HitHealth/players.yml`에 저장되므로 서버를 재시작해도 꺼진 상태가 유지됩니다.

## 권한

| 권한 | 허용하는 것 | 기본값 |
|---|---|---|
| `hithealth.use` | 공격할 때 HP 표시를 봄 | 모두 |
| `hithealth.toggle` | `/hithealth`, `/hithealth on`, `/hithealth off` 사용 | 모두 |
| `hithealth.reload` | `/hithealth reload` 사용 | OP |

## 설정

`plugins/HitHealth/config.yml`을 편집한 뒤 `/hithealth reload`를 실행하면 적용됩니다. 다시 불러오면 화면에 떠 있는 표시가 모두 사라지고, 다음 공격부터 새 설정으로 표시됩니다.

| 키 | 기본값 | 설명 |
|---|---|---|
| `format` | `"<white><name></white> <color>❤ <hp>/<max></color>"` | 표시할 텍스트(MiniMessage 형식). 사용 가능한 플레이스홀더: `<name>`, `<hp>`, `<max>`, `<damage>`, `<color>...</color>`, `<bar>` |
| `thresholds.high` | `0.5` | HP 비율이 이 값 이상이면 `colors.high` 사용 |
| `thresholds.low` | `0.25` | HP 비율이 이 값 이상이면 `colors.mid`, 미만이면 `colors.low` 사용 |
| `colors.high` | `"#55FF55"` | HP가 많을 때의 16진수 색상 |
| `colors.mid` | `"#FFFF55"` | HP가 중간일 때의 16진수 색상 |
| `colors.low` | `"#FF5555"` | HP가 적을 때의 16진수 색상 |
| `decimals` | `1` | HP와 피해량의 소수점 자릿수 (0–2) |
| `show-players` | `true` | 플레이어를 공격할 때도 표시 |
| `damage.enabled` | `false` | `format` 뒤에 `damage.format`을 붙임 |
| `damage.format` | `" <gray>(-<damage>)</gray>"` | `damage.enabled`가 `true`일 때 붙는 텍스트. `format`과 같은 플레이스홀더 사용 가능. 앞에 공백이 필요하면 직접 넣어야 함 |
| `bar.length` | `10` | `<bar>`의 칸 수 (1–40) |
| `bar.full` | `"■"` | 채워진 칸의 문자. 비워 둘 수 없음 |
| `bar.empty` | `"□"` | 빈 칸의 문자. 비워 둬도 됨 |
| `bar.empty-color` | `"#555555"` | 빈 칸의 16진수 색상. 채워진 칸은 `<color>` 색상을 사용 |
| `display.mode` | `actionbar` | 표시 위치: `actionbar`, `bossbar`, `both` (대소문자 구분 없음) |
| `display.duration-seconds` | `0.0` | `0`이면 한 번만 보냄. 양수이면 그 시간(최대 60초) 동안 계속 표시하며 1초마다 갱신 |
| `bossbar.color-by-health` | `true` | `thresholds.high`와 `thresholds.low`에 따라 보스바를 `GREEN`, `YELLOW`, `RED`로 표시 |
| `bossbar.color` | `RED` | `bossbar.color-by-health`가 `false`일 때의 보스바 색상 (`BossBar.Color` 이름) |
| `bossbar.overlay` | `PROGRESS` | 보스바 모양: `PROGRESS`, `NOTCHED_6`, `NOTCHED_10`, `NOTCHED_12`, `NOTCHED_20` 중 하나 |
| `bossbar.hide-after-seconds` | `3.0` | `display.duration-seconds`가 `0`일 때 보스바를 표시하는 시간(0보다 크고 60 이하) |
| `placeholderapi.target-timeout-seconds` | `10` | 최근 공격을 PlaceholderAPI에서 읽을 수 있는 시간(1–600 사이의 정수, 초) |
| `exclusions.enabled` | `true` | `exclusions.worlds`와 `exclusions.entity-types`를 적용. `false`로 하면 목록을 남겨 둔 채 제외를 끔 |
| `exclusions.worlds` | `[]` | 대상을 무시할 월드 이름 (대소문자 구분 없음) |
| `exclusions.entity-types` | `[]` | 무시할 Bukkit `EntityType` 이름. `ZOMBIE`, `WITHER`, `PLAYER` 등 (대소문자 구분 없음) |

### 피해량 값

`damage.enabled: true`로 설정하면 `좀비 ❤ 12.0/20.0 (-8.0)`처럼 표시됩니다.

이 값은 방어구 등으로 줄어든 뒤의, 그 공격의 최종 피해량입니다. 흡수 체력이 받은 양은 포함하지 않고, 공격 전 HP를 상한으로 하므로 처치할 때 넘친 피해도 세지 않습니다. 흡수 체력이 전부 받아 낸 공격은 피해량 0으로 표시됩니다. 피해 이벤트에서 가져온 값이라서 회복, 불사의 토템, 다른 플러그인의 처리로 HP가 바뀌면 실제 HP 변화량과 다를 수 있습니다.

`<damage>`는 `format`에 직접 넣어도 됩니다. `damage.enabled`는 뒤에 붙는 `damage.format`만 켜고 끕니다.

### 보스바

`display.mode`를 `bossbar`로 하면 액션바 대신 보스바에, `both`로 하면 둘 다에 표시합니다.

- 보스바는 플레이어마다 하나이며, 갱신할 때마다 텍스트, 진행도, 색상을 바꿉니다. 진행도는 남은 HP 비율(0–1)입니다.
- 보스바는 스스로 사라지지 않습니다. 그래서 `display.duration-seconds`가 `0`이면 `bossbar`와 `both` 모드에서는 `bossbar.hide-after-seconds` 동안 표시합니다. `both` 모드에서는 그동안 액션바도 1초마다 다시 보냅니다.
- 보스바는 표시 시간이 끝날 때, `/hithealth off`, 플레이어 퇴장, `/hithealth reload`, 플러그인 비활성화 때 숨겨집니다.

### HP 바

`format`이나 `damage.format`의 원하는 위치에 `<bar>`를 넣습니다.

```yaml
format: "<white><name></white> <bar> <color><hp>/<max></color>"
```

채워지는 칸 수는 `ceil(HP 비율 × bar.length)`입니다. 살아 있는 대상은 최소 1칸이 채워지고, 처치한 대상은 채워지지 않습니다. `bar.full`, `bar.empty`, `bar.empty-color` 값은 일반 텍스트로 들어가므로, 그 안에 MiniMessage 태그를 써도 해석되지 않습니다.

### 표시 시간

- 기본값 `0`에서는 한 번만 보내고, 액션바 글자는 자연스럽게 사라집니다.
- 대상의 바뀐 HP를 읽기 위해 첫 표시는 공격 1틱 뒤에 보냅니다.
- `3.0`처럼 양수로 하면 시간이 끝날 때까지 1초마다 대상의 HP를 갱신하고, 끝나면 표시를 지웁니다. 새로 공격할 때마다 대상과 피해량이 바뀌고 시간도 처음부터 다시 셉니다. 시간은 첫 표시부터 셉니다.
- 소수점 이하는 다음 틱(보통 1/20초)으로 올림합니다. 실제 시간은 서버의 틱 속도에 따라 달라집니다.
- 표시 끄기, 서버 퇴장, `/hithealth reload`, 플러그인 비활성화 때 표시가 멈춥니다.

### 제외

- 대상의 월드나 엔티티 유형 중 하나라도 목록에 있으면 무시합니다. 공격한 쪽이 아니라 대상이 있는 월드를 봅니다.
- 유형은 `ENDERMAN` 같은 Bukkit 이름으로 씁니다. 번역된 이름이나 `minecraft:enderman` 같은 ID는 쓸 수 없습니다.
- `exclusions.enabled`가 `false`여도 `show-players: false`와 갑옷 거치대 제외는 적용됩니다.

### 잘못된 값

설정은 불러올 때 검사합니다. 잘못된 항목마다 콘솔에 경고를 남기고 다음 값을 대신 사용합니다.

| 설정 | 잘못되었을 때 쓰는 값 |
|---|---|
| `format`, `damage.format` | MiniMessage로 읽을 수 없으면 기본 텍스트 |
| `thresholds.high`, `thresholds.low` | 둘 다 0–1의 숫자이고 `high`가 `low` 이상이 아니면 둘 다 `0.5`와 `0.25` |
| `colors.*`, `bar.empty-color` | 기본 색상 |
| `decimals` | 0–2를 벗어난 정수는 0 또는 2로 맞춤. 정수가 아니면 `1` |
| `bar.length`, `bar.full`, `bar.empty` | 기본값 |
| `display.mode` | `actionbar` |
| `display.duration-seconds` | 음수, 무한대, 숫자가 아닌 값은 `0`. 60을 넘는 값은 60 |
| `bossbar.color`, `bossbar.overlay`, `bossbar.hide-after-seconds` | 기본값 |
| `placeholderapi.target-timeout-seconds` | 1–600 사이의 정수가 아니면 `10` |
| `true`/`false` 설정 | 기본값 |
| `exclusions.worlds`, `exclusions.entity-types`의 항목 | 그 항목을 건너뜀 |

## PlaceholderAPI

[PlaceholderAPI](https://www.spigotmc.org/resources/placeholderapi.6245/)가 설치되어 있으면 HitHealth는 `hithealth` 식별자로 플레이스홀더를 등록합니다. 따로 설정할 것은 없고, PlaceholderAPI가 없어도 HitHealth는 정상적으로 동작합니다.

| 플레이스홀더 | 값 |
|---|---|
| `%hithealth_enabled%` | 플레이어 자신의 표시가 켜져 있으면 `true`, 꺼져 있으면 `false` |
| `%hithealth_target_name%` | 최근 대상의 이름 (플레이어 클라이언트 언어의 일반 텍스트) |
| `%hithealth_target_hp%` | 대상의 남은 HP (`<hp>`와 같은 형식) |
| `%hithealth_target_max%` | 대상의 최대 HP (`<max>`와 같은 형식) |
| `%hithealth_target_damage%` | 최근 공격의 피해량 (`<damage>`와 같은 형식) |
| `%hithealth_target_percent%` | 남은 HP의 정수 퍼센트. 살아 있는 동안은 올림, 처치하면 `0` |
| `%hithealth_target_bar%` | 색상을 뺀 `<bar>` 텍스트 |

- `target_*` 플레이스홀더는 그 플레이어에게 마지막으로 표시한 공격을 사용합니다. 그런 공격이 없거나, 플레이어가 오프라인이거나, 공격 후 `placeholderapi.target-timeout-seconds`초가 지났으면 빈 문자열을 반환합니다.
- 대상이 죽었거나 더 이상 없으면 HP는 `0`입니다.
- 서버 스레드 밖(예: 비동기 스코어보드)에서 요청하면, 실시간 엔티티가 아니라 마지막으로 표시한 시점의 값을 반환합니다.
- 알 수 없는 `hithealth` 플레이스홀더는 null을 반환해 다른 확장이 처리하도록 합니다.

## 문제 해결

| 증상 | 확인할 것 |
|---|---|
| HP가 표시되지 않음 | 플레이어에게 `hithealth.use`가 있는지, `/hithealth off`로 끄지 않았는지, 대상이 제외되지 않았는지(`show-players`, `exclusions.*`, 갑옷 거치대) |
| 다른 플러그인의 액션바 표시와 서로 덮어씀 | `display.mode: bossbar`로 설정. `both` 모드에서는 액션바 쪽이 덮어씌워질 수 있음 |
| 설정이 적용되지 않는 것 같음 | `/hithealth reload` 후 콘솔에 HitHealth 경고가 있는지 확인. [잘못된 값](#잘못된-값) 참고 |
| 플레이스홀더가 비어 있음 | `placeholderapi.target-timeout-seconds`초 안에 HitHealth가 표시한 공격이 없음 |

## 빌드와 테스트

Java 21 이상과 Maven이 설치된 환경에서 다음을 실행합니다.

```bash
mvn -B package
```

단위 테스트가 실행되고 `target/hithealth-1.0.0.jar`가 만들어집니다. 단위 테스트만 실행하려면 다음과 같이 합니다.

```bash
mvn -B test
```

`scripts/test-hithealth-paper.py`는 실제 Paper 서버에서 동작을 확인하는 선택 테스트입니다. Python 3.10 이상과, 이 저장소 옆에 클론한 [paper-plugin-kit](https://github.com/spa77k/paper-plugin-kit)가 필요합니다.

1. `mvn -B package`로 플러그인을 빌드합니다.
2. 스크립트를 실행합니다.

   ```bash
   python3 scripts/test-hithealth-paper.py
   ```

- `paper-plugin-kit/server-data/`(환경 변수 `PAPER_SERVER_DATA`를 설정하면 그 폴더)의 `paper-26.2-129.jar`를 사용합니다. JAR가 없으면 PaperMC에서 내려받고 SHA-256을 확인합니다. 내려받지 않게 하려면 `PAPER_NO_DOWNLOAD=1`을 설정합니다.
- Java는 `JAVA_BIN`, `JAVA_HOME`, Homebrew의 OpenJDK, `PATH`의 `java` 순서로 찾습니다.
- 서버는 `target/hithealth-paper-smoke`에서 실행되며 스크립트가 `eula=true`를 기록합니다. [Minecraft EULA](https://www.minecraft.net/eula)에 동의하는 경우에만 실행하세요.

## 라이선스

[MIT License](LICENSE)
