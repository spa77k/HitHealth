# HitHealth

[English](README.md) | **日本語** | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

HitHealthは、攻撃した相手の名前と残りHPを自分の画面に表示するPaper用プラグインです。Mobとプレイヤーの両方に使えます。初期設定ではホットバーの上のアクションバーに表示され、画面上部のボスバーや、その両方にも切り替えられます。

```
ゾンビ ❤ 12.0/20.0
```

## 動作環境

- **サーバー：** Paper 26.2、26.3。[Paperの導入ガイド](https://docs.papermc.io/paper/getting-started/)に従い、Java 25以降でサーバーを起動します。
- **プラグインのビルド対象：** Java 21、Paper API `1.21.4`。サーバー起動に必要なJavaは、Paper側の条件に従います。
- **必須プラグイン：** なし。[プレースホルダー](#placeholderapi)を使う場合は、[PlaceholderAPI 2.12.3以降](https://github.com/PlaceholderAPI/PlaceholderAPI/releases)を入れます。
- Geyser経由で参加する統合版のプレイヤーにも表示されます。

## 導入手順

1. [HitHealth 1.0.0](https://github.com/spa77k/HitHealth/releases/tag/v1.0.0)から`hithealth-1.0.0.jar`をダウンロードします。
2. Paperサーバーの`plugins/`フォルダーにJARを置き、サーバーを再起動します。
3. サーバーに入り、Mobを攻撃します。アクションバーに相手の名前とHPが出れば使えています。

導入時に設定を変える必要はありません。初回の起動で`plugins/HitHealth/config.yml`が作られます。自分の表示を消すときは`/hithealth off`、戻すときは`/hithealth on`を使います。

## 表示される内容

- 直接の攻撃のほか、自分が撃った飛び道具（弓、クロスボウ、トライデントなど）や、飼いならしたペット（オオカミなど）の攻撃でも表示されます。ペットの攻撃は、飼い主がオンラインのときだけ表示されます。
- 名前を付けたMobはその名前を、それ以外のMobは各プレイヤーのクライアントの言語でのMob名を表示します。
- HPの文字色は残りHPの割合で変わります。既定では、50%以上が緑、25%以上が黄、25%未満が赤です。
- HPは切り上げて表示するので、生きている相手が`0.0`になることはありません。倒した相手は`0.0`と表示されます。
- 必要なら、直前の攻撃のダメージ、文字のHPバー（`<bar>`）、一定時間表示し続ける設定を足せます。
- 防具立てへの攻撃と、自分自身へのダメージでは表示しません。ワールドやエンティティの種類を指定して除外することもできます。
- コマンドのメッセージは、プレイヤーのクライアントの言語に合わせて英語・日本語・中国語（`zh`の言語はすべて簡体字）・韓国語で表示します。ほかの言語とコンソールでは英語です。

## コマンド

| コマンド | 内容 | 権限 |
|---|---|---|
| `/hithealth` | 自分のHP表示のオン・オフを切り替える | `hithealth.toggle` |
| `/hithealth on` | 自分のHP表示をオンにする | `hithealth.toggle` |
| `/hithealth off` | 自分のHP表示をオフにする | `hithealth.toggle` |
| `/hithealth reload` | `config.yml`を読み直す | `hithealth.reload` |

切り替え・`on`・`off`はプレイヤーだけが使えます。`reload`はコンソールからも実行できます。表示をオフにしたプレイヤーは`plugins/HitHealth/players.yml`に保存されるので、サーバーを再起動してもオフのままです。

## 権限

| 権限 | できること | 既定値 |
|---|---|---|
| `hithealth.use` | 攻撃したときにHPが表示される | 全員 |
| `hithealth.toggle` | `/hithealth`、`/hithealth on`、`/hithealth off`を使う | 全員 |
| `hithealth.reload` | `/hithealth reload`を使う | OP |

## 設定

`plugins/HitHealth/config.yml`を編集し、`/hithealth reload`を実行すると反映されます。読み直すと、表示中のHPはすべて消え、次の攻撃から新しい設定で表示されます。

| キー | 既定値 | 内容 |
|---|---|---|
| `format` | `"<white><name></white> <color>❤ <hp>/<max></color>"` | 表示する文字（MiniMessage形式）。使えるプレースホルダーは`<name>`、`<hp>`、`<max>`、`<damage>`、`<color>...</color>`、`<bar>` |
| `thresholds.high` | `0.5` | HPの割合がこの値以上なら`colors.high`を使う |
| `thresholds.low` | `0.25` | HPの割合がこの値以上なら`colors.mid`、未満なら`colors.low`を使う |
| `colors.high` | `"#55FF55"` | HPが多いときの色（16進数） |
| `colors.mid` | `"#FFFF55"` | HPが中くらいのときの色（16進数） |
| `colors.low` | `"#FF5555"` | HPが少ないときの色（16進数） |
| `decimals` | `1` | HPとダメージの小数点以下の桁数（0〜2） |
| `show-players` | `true` | プレイヤーを攻撃したときも表示する |
| `damage.enabled` | `false` | `format`の後ろに`damage.format`を付ける |
| `damage.format` | `" <gray>(-<damage>)</gray>"` | `damage.enabled`が`true`のときに付ける文字。`format`と同じプレースホルダーを使える。前に空白が必要なら自分で入れる |
| `bar.length` | `10` | `<bar>`の区切りの数（1〜40） |
| `bar.full` | `"■"` | 埋まった区切りの文字。空にはできない |
| `bar.empty` | `"□"` | 空の区切りの文字。空でもよい |
| `bar.empty-color` | `"#555555"` | 空の区切りの色（16進数）。埋まった区切りは`<color>`の色になる |
| `display.mode` | `actionbar` | 表示先。`actionbar`、`bossbar`、`both`のどれか（大文字・小文字は区別しない） |
| `display.duration-seconds` | `0.0` | `0`なら1回だけ送る。正の値なら、その秒数（最大60）のあいだ表示し続け、1秒ごとに更新する |
| `bossbar.color-by-health` | `true` | `thresholds.high`と`thresholds.low`に合わせて、ボスバーを`GREEN`・`YELLOW`・`RED`にする |
| `bossbar.color` | `RED` | `bossbar.color-by-health`が`false`のときのボスバーの色（`BossBar.Color`の名前） |
| `bossbar.overlay` | `PROGRESS` | ボスバーの見た目。`PROGRESS`、`NOTCHED_6`、`NOTCHED_10`、`NOTCHED_12`、`NOTCHED_20`のどれか |
| `bossbar.hide-after-seconds` | `3.0` | `display.duration-seconds`が`0`のときに、ボスバーを出しておく秒数（0より大きく60以下） |
| `placeholderapi.target-timeout-seconds` | `10` | 直前の攻撃をPlaceholderAPIで取り出せる秒数（1〜600の整数） |
| `exclusions.enabled` | `true` | `exclusions.worlds`と`exclusions.entity-types`を使う。`false`にすると、リストを残したまま除外を止められる |
| `exclusions.worlds` | `[]` | 相手を無視するワールドの名前（大文字・小文字は区別しない） |
| `exclusions.entity-types` | `[]` | 無視するBukkitの`EntityType`名。`ZOMBIE`、`WITHER`、`PLAYER`など（大文字・小文字は区別しない） |

### ダメージの値

`damage.enabled: true`にすると、`ゾンビ ❤ 12.0/20.0 (-8.0)`のように表示されます。

この数値は、防具などで減ったあとの、その攻撃の最終的なダメージです。衝撃吸収のハートが受けた分は含めず、攻撃前のHPを上限にするので、倒したときの余分なダメージも数えません。すべて衝撃吸収で受けた攻撃はダメージ0になります。ダメージのイベントから取った値なので、回復、不死のトーテム、ほかのプラグインの処理でHPが変わると、実際のHPの差とずれることがあります。

`<damage>`は`format`に直接書いても使えます。`damage.enabled`が切り替えるのは、後ろに付ける`damage.format`だけです。

### ボスバー

`display.mode`を`bossbar`にするとアクションバーの代わりにボスバーへ、`both`にすると両方へ表示します。

- ボスバーはプレイヤーごとに1本で、更新のたびに文字・ゲージ・色を書き換えます。ゲージは残りHPの割合（0〜1）です。
- ボスバーはひとりでに消えません。そのため`display.duration-seconds`が`0`のとき、`bossbar`と`both`では`bossbar.hide-after-seconds`の秒数だけ表示します。`both`では、そのあいだアクションバーも1秒ごとに送り直します。
- ボスバーは、表示時間が終わったとき、`/hithealth off`、プレイヤーの退出、`/hithealth reload`、プラグインの停止で消えます。

### HPバー

`format`か`damage.format`の好きな位置に`<bar>`を書きます。

```yaml
format: "<white><name></white> <bar> <color><hp>/<max></color>"
```

埋まる区切りの数は`ceil(HPの割合 × bar.length)`です。生きている相手は最低1つ埋まり、倒した相手は1つも埋まりません。`bar.full`、`bar.empty`、`bar.empty-color`の値はただの文字として入るので、MiniMessageのタグを書いても解釈されません。

### 表示時間

- 既定の`0`では1回だけ送り、アクションバーの文字はそのまま自然に消えます。
- 最初の表示は、相手のHPが変わったあとの値を取るため、攻撃の1tick後に送ります。
- `3.0`のような正の値にすると、時間が終わるまで1秒ごとに相手のHPを更新し、終わると表示を消します。新しく攻撃するたびに、相手とダメージが入れ替わり、時間も最初から数え直します。時間は最初の表示から数えます。
- 端数は次のtick（通常は1/20秒）に切り上げます。実際の時間はサーバーのtickの速さで変わります。
- 表示のオフ、退出、`/hithealth reload`、プラグインの停止で、表示は止まります。

### 除外

- 相手のワールドかエンティティの種類のどちらかがリストにあれば無視します。見るのは攻撃した側ではなく、相手のいるワールドです。
- 種類は`ENDERMAN`のようなBukkitの名前で書きます。日本語の名前や`minecraft:enderman`のようなIDは使えません。
- `exclusions.enabled`が`false`でも、`show-players: false`と防具立ての除外は効きます。

### 不正な値

設定は読み込むときに確かめます。不正な項目があると、コンソールに警告を出し、次の値を代わりに使います。

| 設定 | 不正なときに使う値 |
|---|---|
| `format`、`damage.format` | MiniMessageとして読めなければ既定の文字 |
| `thresholds.high`、`thresholds.low` | 両方が0〜1の数値で、`high`が`low`以上でなければ、両方とも`0.5`と`0.25` |
| `colors.*`、`bar.empty-color` | 既定の色 |
| `decimals` | 0〜2の外の整数は0か2に寄せる。整数でなければ`1` |
| `bar.length`、`bar.full`、`bar.empty` | 既定値 |
| `display.mode` | `actionbar` |
| `display.duration-seconds` | 負の値・無限大・数値でない値は`0`。60を超える値は60 |
| `bossbar.color`、`bossbar.overlay`、`bossbar.hide-after-seconds` | 既定値 |
| `placeholderapi.target-timeout-seconds` | 1〜600の整数でなければ`10` |
| `true`/`false`の設定 | 既定値 |
| `exclusions.worlds`、`exclusions.entity-types`の項目 | その項目を飛ばす |

## PlaceholderAPI

[PlaceholderAPI](https://www.spigotmc.org/resources/placeholderapi.6245/)を入れていると、HitHealthは`hithealth`という名前でプレースホルダーを登録します。設定は要りません。PlaceholderAPIがなくても、HitHealthはふつうに動きます。

| プレースホルダー | 値 |
|---|---|
| `%hithealth_enabled%` | そのプレイヤーの表示がオンなら`true`、オフなら`false` |
| `%hithealth_target_name%` | 直前の相手の名前（プレイヤーのクライアントの言語、装飾なしの文字） |
| `%hithealth_target_hp%` | 相手の残りHP（`<hp>`と同じ書式） |
| `%hithealth_target_max%` | 相手の最大HP（`<max>`と同じ書式） |
| `%hithealth_target_damage%` | 直前の攻撃のダメージ（`<damage>`と同じ書式） |
| `%hithealth_target_percent%` | 残りHPの割合（整数のパーセント）。生きているあいだは切り上げ、倒したら`0` |
| `%hithealth_target_bar%` | `<bar>`を色なしの文字にしたもの |

- `target_*`のプレースホルダーは、そのプレイヤーに最後に表示した攻撃を使います。該当する攻撃がない、プレイヤーがオフライン、攻撃から`placeholderapi.target-timeout-seconds`秒を過ぎた、のどれかなら空の文字を返します。
- 相手が死んだか、いなくなったときのHPは`0`です。
- サーバーのスレッドの外（非同期のスコアボードなど）から呼ばれたときは、生きているエンティティからではなく、最後に表示した時点の値を返します。
- `hithealth`の知らないプレースホルダーにはnullを返し、ほかの拡張に任せます。

## 困ったとき

| 症状 | 確かめること |
|---|---|
| HPが表示されない | プレイヤーが`hithealth.use`を持っているか、`/hithealth off`でオフにしていないか、相手が除外されていないか（`show-players`、`exclusions.*`、防具立て） |
| ほかのプラグインのアクションバーとHP表示が上書きし合う | `display.mode: bossbar`にする。`both`ではアクションバーの側は上書きされることがある |
| 設定が効いていないように見える | `/hithealth reload`のあと、コンソールにHitHealthの警告が出ていないか。[不正な値](#不正な値)を見る |
| プレースホルダーが空になる | `placeholderapi.target-timeout-seconds`秒のあいだに、HitHealthが表示した攻撃がない |

## ビルドとテスト

Java 21以降とMavenを入れた環境で、次を実行します。

```bash
mvn -B package
```

単体テストが走り、`target/hithealth-1.0.0.jar`ができます。単体テストだけを走らせるときは次のとおりです。

```bash
mvn -B test
```

`scripts/test-hithealth-paper.py`は、実際のPaperサーバーで動きを確かめる任意のテストです。Python 3.10以降と、このリポジトリの隣にcloneした[paper-plugin-kit](https://github.com/spa77k/paper-plugin-kit)が要ります。

1. `mvn -B package`でプラグインをビルドします。
2. スクリプトを実行します。

   ```bash
   python3 scripts/test-hithealth-paper.py
   ```

- Paperは`paper-plugin-kit/server-data/`（環境変数`PAPER_SERVER_DATA`を設定するとそのフォルダー）の`paper-26.2-129.jar`を使います。JARがなければPaperMCからダウンロードし、SHA-256を照合します。ダウンロードさせないときは`PAPER_NO_DOWNLOAD=1`を設定します。
- Javaは`JAVA_BIN`、`JAVA_HOME`、HomebrewのOpenJDK、`PATH`上の`java`の順に探します。
- サーバーは`target/hithealth-paper-smoke`で動き、スクリプトが`eula=true`を書き込みます。[Minecraft EULA](https://www.minecraft.net/eula)に同意する場合だけ実行してください。

## ライセンス

[MIT License](LICENSE)
