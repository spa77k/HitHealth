# HitHealth

[English](README.md) | [日本語](README.ja.md) | **简体中文** | [한국어](README.ko.md)

HitHealth 是一款 Paper 插件。击中生物或其他玩家时，只有发起攻击的玩家会看到目标名称和剩余生命值。默认显示在快捷栏上方的动作栏，也可以改用屏幕顶部的 Boss 栏，或同时在两处显示。

```
僵尸 ❤ 12.0/20.0
```

## 运行环境

- **服务端：** Paper 26.2 或 26.3。请按 [Paper 入门指南](https://docs.papermc.io/paper/getting-started/)使用 Java 25 或更高版本启动服务器。
- **插件构建目标：** Java 21 和 Paper API `1.21.4`。运行服务器时，以 Paper 自身的 Java 要求为准。
- **必需插件：** 无。需要使用[占位符](#placeholderapi)时，请安装 [PlaceholderAPI 2.12.3 或更高版本](https://github.com/PlaceholderAPI/PlaceholderAPI/releases)。
- 通过 Geyser 加入的基岩版玩家也能看到生命值显示。

## 安装

1. 从 [HitHealth 1.0.0 发布页](https://github.com/spa77k/HitHealth/releases/tag/v1.0.0)下载 `hithealth-1.0.0.jar`。
2. 将 JAR 放入 Paper 服务器的 `plugins/` 文件夹，然后重启服务器。
3. 进入服务器并攻击一个生物。动作栏出现目标名称和生命值，即表示插件可用。

初次使用无需修改配置。首次启动时会生成 `plugins/HitHealth/config.yml`。输入 `/hithealth off` 可关闭自己的显示，输入 `/hithealth on` 可重新开启。

## 显示内容

- 直接攻击、自己射出的弹射物（弓、弩、三叉戟等）以及已驯服宠物（如狼）的攻击都会显示。宠物的攻击仅在主人在线时显示。
- 有自定义名称的生物显示该名称，其他生物按各玩家客户端语言显示生物名称。
- 生命值文字的颜色随剩余比例变化。默认 50% 及以上为绿色，25% 及以上为黄色，低于 25% 为红色。
- 生命值向上取整显示，因此存活的目标不会显示 `0.0`。被击杀的目标显示 `0.0`。
- 可选功能：显示最近一次攻击的伤害、文本生命值条（`<bar>`）、在设定时间内持续显示。
- 攻击盔甲架和对自己造成的伤害不会显示。也可以按世界或实体类型排除目标。
- 命令消息按玩家客户端语言显示为英语、日语、中文（所有 `zh` 语言均显示简体中文）或韩语。其他语言和控制台显示英语。

## 命令

| 命令 | 作用 | 权限 |
|---|---|---|
| `/hithealth` | 切换自己的生命值显示开关 | `hithealth.toggle` |
| `/hithealth on` | 开启自己的生命值显示 | `hithealth.toggle` |
| `/hithealth off` | 关闭自己的生命值显示 | `hithealth.toggle` |
| `/hithealth reload` | 重新加载 `config.yml` | `hithealth.reload` |

切换、`on` 和 `off` 只能由玩家使用。`reload` 也可以在控制台执行。关闭显示的玩家会保存在 `plugins/HitHealth/players.yml` 中，服务器重启后仍保持关闭。

## 权限

| 权限 | 允许的操作 | 默认 |
|---|---|---|
| `hithealth.use` | 攻击时看到生命值显示 | 所有人 |
| `hithealth.toggle` | 使用 `/hithealth`、`/hithealth on`、`/hithealth off` | 所有人 |
| `hithealth.reload` | 使用 `/hithealth reload` | OP |

## 配置

编辑 `plugins/HitHealth/config.yml` 后执行 `/hithealth reload` 即可生效。重新加载会停止所有正在显示的内容，从下一次攻击开始使用新配置。

| 配置项 | 默认值 | 说明 |
|---|---|---|
| `format` | `"<white><name></white> <color>❤ <hp>/<max></color>"` | 显示的文本（MiniMessage 格式）。可用占位符：`<name>`、`<hp>`、`<max>`、`<damage>`、`<color>...</color>`、`<bar>` |
| `thresholds.high` | `0.5` | 生命值比例达到此值及以上时使用 `colors.high` |
| `thresholds.low` | `0.25` | 生命值比例达到此值及以上时使用 `colors.mid`，低于此值使用 `colors.low` |
| `colors.high` | `"#55FF55"` | 生命值较高时的十六进制颜色 |
| `colors.mid` | `"#FFFF55"` | 生命值中等时的十六进制颜色 |
| `colors.low` | `"#FF5555"` | 生命值较低时的十六进制颜色 |
| `decimals` | `1` | 生命值和伤害的小数位数（0–2） |
| `show-players` | `true` | 攻击玩家时也显示 |
| `damage.enabled` | `false` | 在 `format` 末尾追加 `damage.format` |
| `damage.format` | `" <gray>(-<damage>)</gray>"` | `damage.enabled` 为 `true` 时追加的文本。可使用与 `format` 相同的占位符。如需前导空格请自行加入 |
| `bar.length` | `10` | `<bar>` 的段数（1–40） |
| `bar.full` | `"■"` | 填充段的字符，不能为空 |
| `bar.empty` | `"□"` | 空白段的字符，可以为空 |
| `bar.empty-color` | `"#555555"` | 空白段的十六进制颜色。填充段使用 `<color>` 的颜色 |
| `display.mode` | `actionbar` | 显示位置：`actionbar`、`bossbar` 或 `both`（不区分大小写） |
| `display.duration-seconds` | `0.0` | `0` 表示只发送一次。正数表示在该秒数内（最多 60）持续显示并每秒刷新 |
| `bossbar.color-by-health` | `true` | 按 `thresholds.high` 和 `thresholds.low` 将 Boss 栏设为 `GREEN`、`YELLOW` 或 `RED` |
| `bossbar.color` | `RED` | `bossbar.color-by-health` 为 `false` 时的 Boss 栏颜色（`BossBar.Color` 名称） |
| `bossbar.overlay` | `PROGRESS` | Boss 栏样式：`PROGRESS`、`NOTCHED_6`、`NOTCHED_10`、`NOTCHED_12` 或 `NOTCHED_20` |
| `bossbar.hide-after-seconds` | `3.0` | `display.duration-seconds` 为 `0` 时 Boss 栏的显示秒数（大于 0 且不超过 60） |
| `placeholderapi.target-timeout-seconds` | `10` | 最近一次攻击可供 PlaceholderAPI 读取的秒数（1–600 的整数） |
| `exclusions.enabled` | `true` | 启用 `exclusions.worlds` 和 `exclusions.entity-types`。设为 `false` 可保留列表但停止排除 |
| `exclusions.worlds` | `[]` | 忽略目标的世界名称（不区分大小写） |
| `exclusions.entity-types` | `[]` | 要忽略的 Bukkit `EntityType` 名称，如 `ZOMBIE`、`WITHER`、`PLAYER`（不区分大小写） |

### 伤害数值

设置 `damage.enabled: true` 后，显示类似 `僵尸 ❤ 12.0/20.0 (-8.0)`。

该数值是这次攻击经护甲等减伤后的最终伤害。被伤害吸收之心承受的部分不计入，并以攻击前的生命值为上限，因此击杀时的溢出伤害也不计入。完全被伤害吸收抵消的攻击显示为零伤害。由于数值取自伤害事件，若治疗、不死图腾或其他插件改变了目标生命值，可能与实际生命值的变化不同。

也可以直接在 `format` 中写 `<damage>`。`damage.enabled` 只控制是否追加 `damage.format`。

### Boss 栏

将 `display.mode` 设为 `bossbar` 时改为在 Boss 栏显示，设为 `both` 时两处都显示。

- 每位玩家只有一条 Boss 栏，每次刷新时更新文字、进度和颜色。进度为剩余生命值比例（0–1）。
- Boss 栏不会自行消失。因此当 `display.duration-seconds` 为 `0` 时，`bossbar` 和 `both` 模式会显示 `bossbar.hide-after-seconds` 秒。`both` 模式下，这段时间内动作栏也会每秒重新发送。
- 在显示时间结束、`/hithealth off`、玩家退出、`/hithealth reload` 以及插件停用时，Boss 栏会隐藏。

### 生命值条

在 `format` 或 `damage.format` 的任意位置写入 `<bar>`：

```yaml
format: "<white><name></white> <bar> <color><hp>/<max></color>"
```

填充段数为 `ceil(生命值比例 × bar.length)`。存活目标至少填充 1 段，被击杀的目标不填充。`bar.full`、`bar.empty` 和 `bar.empty-color` 的值作为纯文本插入，其中的 MiniMessage 标签不会被解析。

### 显示时长

- 默认值 `0` 只发送一次，动作栏文字会自然淡出。
- 为了取得目标受伤后的生命值，首次显示在攻击后 1 tick 发送。
- 设为 `3.0` 等正数时，会在时间结束前每秒刷新目标生命值，结束后清除显示。每次新的攻击都会替换目标和伤害，并重新计时。时长从首次显示开始计算。
- 小数部分向上取整到下一个 tick（通常为 1/20 秒）。实际时长受服务器 tick 速度影响。
- 关闭显示、退出服务器、`/hithealth reload` 和停用插件都会停止显示。

### 排除

- 目标所在世界或实体类型任一在列表中即被忽略。检查的是目标所在的世界，而不是攻击者的世界。
- 实体类型请使用 `ENDERMAN` 这样的 Bukkit 枚举名，不能使用本地化名称或 `minecraft:enderman` 这样的 ID。
- 即使 `exclusions.enabled` 为 `false`，`show-players: false` 和盔甲架排除仍然有效。

### 无效值

配置在加载时检查。每个无效项都会在控制台输出警告，并改用以下值：

| 配置 | 无效时使用的值 |
|---|---|
| `format`、`damage.format` | 无法按 MiniMessage 解析时使用默认文本 |
| `thresholds.high`、`thresholds.low` | 除非两者都是 0–1 的数字且 `high` 不小于 `low`，否则两者都恢复为 `0.5` 和 `0.25` |
| `colors.*`、`bar.empty-color` | 默认颜色 |
| `decimals` | 超出 0–2 的整数取 0 或 2，非整数为 `1` |
| `bar.length`、`bar.full`、`bar.empty` | 默认值 |
| `display.mode` | `actionbar` |
| `display.duration-seconds` | 负数、无穷大或非数字为 `0`，超过 60 的值为 60 |
| `bossbar.color`、`bossbar.overlay`、`bossbar.hide-after-seconds` | 默认值 |
| `placeholderapi.target-timeout-seconds` | 不是 1–600 的整数时为 `10` |
| `true`/`false` 类配置 | 默认值 |
| `exclusions.worlds`、`exclusions.entity-types` 中的条目 | 跳过该条目 |

## PlaceholderAPI

安装 [PlaceholderAPI](https://www.spigotmc.org/resources/placeholderapi.6245/) 后，HitHealth 会以 `hithealth` 标识符注册占位符。无需配置；没有 PlaceholderAPI 时 HitHealth 也能正常运行。

| 占位符 | 值 |
|---|---|
| `%hithealth_enabled%` | 玩家自己的显示开启时为 `true`，关闭时为 `false` |
| `%hithealth_target_name%` | 最近目标的名称（玩家客户端语言的纯文本） |
| `%hithealth_target_hp%` | 目标的剩余生命值，格式同 `<hp>` |
| `%hithealth_target_max%` | 目标的最大生命值，格式同 `<max>` |
| `%hithealth_target_damage%` | 最近一次攻击的伤害，格式同 `<damage>` |
| `%hithealth_target_percent%` | 剩余生命值的整数百分比。存活时向上取整，死亡时为 `0` |
| `%hithealth_target_bar%` | 去掉颜色的 `<bar>` 文本 |

- `target_*` 占位符使用最近一次向该玩家显示的攻击。没有这样的攻击、玩家离线，或攻击已超过 `placeholderapi.target-timeout-seconds` 秒时，返回空字符串。
- 目标已死亡或已不存在时，生命值为 `0`。
- 在服务器线程以外（例如异步计分板）请求时，返回的是最近一次显示时的值，而不是实时读取实体。
- 未知的 `hithealth` 占位符返回 null，交由其他扩展处理。

## 常见问题

| 现象 | 检查项 |
|---|---|
| 不显示生命值 | 玩家是否有 `hithealth.use`、是否用 `/hithealth off` 关闭了显示、目标是否被排除（`show-players`、`exclusions.*`、盔甲架） |
| 与其他插件的动作栏显示互相覆盖 | 设置 `display.mode: bossbar`。`both` 模式下动作栏部分仍可能被覆盖 |
| 配置似乎没有生效 | 执行 `/hithealth reload` 后查看控制台是否有 HitHealth 的警告，并参阅[无效值](#无效值) |
| 占位符为空 | 在 `placeholderapi.target-timeout-seconds` 秒内没有 HitHealth 显示过的攻击 |

## 构建与测试

在安装了 Java 21 及以上版本和 Maven 的环境中执行：

```bash
mvn -B package
```

该命令会运行单元测试并生成 `target/hithealth-1.0.0.jar`。只运行单元测试时：

```bash
mvn -B test
```

`scripts/test-hithealth-paper.py` 是在真实 Paper 服务器上检查行为的可选测试。需要 Python 3.10 及以上版本，以及克隆到本仓库旁边的 [paper-plugin-kit](https://github.com/spa77k/paper-plugin-kit)。

1. 用 `mvn -B package` 构建插件。
2. 运行脚本：

   ```bash
   python3 scripts/test-hithealth-paper.py
   ```

- 脚本使用 `paper-plugin-kit/server-data/`（设置环境变量 `PAPER_SERVER_DATA` 时为该文件夹）中的 `paper-26.2-129.jar`。JAR 不存在时会从 PaperMC 下载并校验 SHA-256。设置 `PAPER_NO_DOWNLOAD=1` 可关闭下载。
- Java 依次从 `JAVA_BIN`、`JAVA_HOME`、Homebrew 的 OpenJDK、`PATH` 中的 `java` 查找。
- 服务器在 `target/hithealth-paper-smoke` 中运行，脚本会写入 `eula=true`。仅在你同意 [Minecraft EULA](https://www.minecraft.net/eula) 时运行。

## 许可证

[MIT License](LICENSE)
