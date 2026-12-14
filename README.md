# HitHealth

**English** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

HitHealth shows the name and remaining HP of the mob or player you just hit. It runs on Paper and shows the information only to the attacker. By default it appears on the action bar, the line above the hotbar. You can use a boss bar at the top of the screen instead, or use both.

```
Zombie ❤ 12.0/20.0
```

## Requirements

- **Server:** Paper 26.2 or 26.3. Start Paper with Java 25 or later, as specified in the [Paper setup guide](https://docs.papermc.io/paper/getting-started/).
- **Plugin build target:** Java 21 and Paper API `1.21.4`. Paper has its own Java requirement when you run the server.
- **Required plugins:** none. Install [PlaceholderAPI 2.12.3 or later](https://github.com/PlaceholderAPI/PlaceholderAPI/releases) if you need the [placeholders](#placeholderapi).
- Players who join from Bedrock through Geyser can also see the display.

## Installation

1. Download `hithealth-1.0.0.jar` from [HitHealth 1.0.0](https://github.com/spa77k/HitHealth/releases/tag/v1.0.0).
2. Put the JAR in your Paper server’s `plugins/` folder and restart the server.
3. Join the server and hit a mob. You should see its name and HP on your action bar.

No configuration is needed to get started. The first startup creates `plugins/HitHealth/config.yml`. To hide your own display, run `/hithealth off`; use `/hithealth on` to bring it back.

## What it shows

- Hits count when the player attacks directly, with a projectile they shot (bow, crossbow, trident and so on), or through a tamed pet such as a wolf. Pet hits are shown only while the owner is online.
- Mobs with a custom name show that name. Other mobs show the mob name in each player's client language.
- The HP text color follows the remaining HP ratio. By default it is green at 50% or more, yellow at 25% or more, and red below 25%.
- HP is rounded up, so a living target never shows `0.0`. A killed target shows `0.0`.
- Optional extras: the damage of the latest hit, a text HP bar (`<bar>`), and a display that stays on screen for a set time.
- Armor stands, and hits on yourself, are ignored. You can also exclude worlds and entity types.
- Command messages are shown in the player's client language: English, Japanese, Chinese (Simplified Chinese text for every `zh` locale) or Korean. Other languages and the console get English.

## Commands

| Command | What it does | Permission |
|---|---|---|
| `/hithealth` | Toggle your own HP display on or off | `hithealth.toggle` |
| `/hithealth on` | Turn your own HP display on | `hithealth.toggle` |
| `/hithealth off` | Turn your own HP display off | `hithealth.toggle` |
| `/hithealth reload` | Reload `config.yml` | `hithealth.reload` |

`on`, `off` and the toggle can only be used by players. `reload` also works from the console. Players who turn the display off are saved in `plugins/HitHealth/players.yml`, so the setting survives server restarts.

## Permissions

| Permission | What it allows | Default |
|---|---|---|
| `hithealth.use` | See the HP display when attacking | Everyone |
| `hithealth.toggle` | Use `/hithealth`, `/hithealth on` and `/hithealth off` | Everyone |
| `hithealth.reload` | Use `/hithealth reload` | OP |

## Configuration

Edit `plugins/HitHealth/config.yml`, then run `/hithealth reload`. The reload stops every display that is on screen and applies the new settings from the next hit.

| Key | Default | Description |
|---|---|---|
| `format` | `"<white><name></white> <color>❤ <hp>/<max></color>"` | Display text in MiniMessage format. Placeholders: `<name>`, `<hp>`, `<max>`, `<damage>`, `<color>...</color>`, `<bar>`. |
| `thresholds.high` | `0.5` | At or above this HP ratio, `colors.high` is used. |
| `thresholds.low` | `0.25` | At or above this HP ratio, `colors.mid` is used. Below it, `colors.low` is used. |
| `colors.high` | `"#55FF55"` | Hex color for high HP. |
| `colors.mid` | `"#FFFF55"` | Hex color for medium HP. |
| `colors.low` | `"#FF5555"` | Hex color for low HP. |
| `decimals` | `1` | Decimal places for HP and damage, from 0 to 2. |
| `show-players` | `true` | Also show HP when attacking players. |
| `damage.enabled` | `false` | Append `damage.format` to the end of `format`. |
| `damage.format` | `" <gray>(-<damage>)</gray>"` | Text appended when `damage.enabled` is `true`. Uses the same placeholders as `format`. Include a leading space if you want one. |
| `bar.length` | `10` | Number of segments in `<bar>`, from 1 to 40. |
| `bar.full` | `"■"` | Character(s) for filled segments. Must not be empty. |
| `bar.empty` | `"□"` | Character(s) for empty segments. May be empty. |
| `bar.empty-color` | `"#555555"` | Hex color for empty segments. Filled segments use the `<color>` color. |
| `display.mode` | `actionbar` | Where to show the text: `actionbar`, `bossbar` or `both`. Not case-sensitive. |
| `display.duration-seconds` | `0.0` | `0` sends the text once. A positive value keeps it on screen and refreshes it once per second for this many seconds (up to 60). |
| `bossbar.color-by-health` | `true` | Color the boss bar `GREEN`, `YELLOW` or `RED` using `thresholds.high` and `thresholds.low`. |
| `bossbar.color` | `RED` | Boss bar color when `bossbar.color-by-health` is `false`. Any `BossBar.Color` name. |
| `bossbar.overlay` | `PROGRESS` | Boss bar style: `PROGRESS`, `NOTCHED_6`, `NOTCHED_10`, `NOTCHED_12` or `NOTCHED_20`. |
| `bossbar.hide-after-seconds` | `3.0` | How long the boss bar stays when `display.duration-seconds` is `0`. Greater than 0 and at most 60. |
| `placeholderapi.target-timeout-seconds` | `10` | How long, in whole seconds from 1 to 600, the latest hit stays available to PlaceholderAPI. |
| `exclusions.enabled` | `true` | Apply `exclusions.worlds` and `exclusions.entity-types`. Set to `false` to turn them off without deleting the lists. |
| `exclusions.worlds` | `[]` | World names where targets are ignored. Not case-sensitive. |
| `exclusions.entity-types` | `[]` | Bukkit `EntityType` names to ignore, such as `ZOMBIE`, `WITHER` or `PLAYER`. Not case-sensitive. |

### Damage value

With `damage.enabled: true`, the display looks like `Zombie ❤ 12.0/20.0 (-8.0)`.

The number is the final damage of that hit after armor and other reductions. Damage taken by absorption hearts is not counted, and the number is capped at the target's HP before the hit, so overkill is not counted. A hit fully taken by absorption shows zero damage. Because the number comes from the damage event, it can differ from the actual HP change when healing, a Totem of Undying or another plugin changes the target's HP.

You can also put `<damage>` directly in `format`. It always works there; `damage.enabled` only controls the appended `damage.format`.

### Boss bar

Set `display.mode` to `bossbar` to show the text on a boss bar instead of the action bar, or `both` to use both.

- Each player gets one boss bar. Its text, fill and color are updated on every refresh. The fill is the remaining HP ratio, from 0 to 1.
- A boss bar does not fade by itself. When `display.duration-seconds` is `0`, the `bossbar` and `both` modes keep the display for `bossbar.hide-after-seconds` instead. In `both` mode the action bar is also resent once per second during that time.
- The boss bar is hidden when the time runs out, on `/hithealth off`, when the player leaves, on `/hithealth reload`, and when the plugin is disabled.

### HP bar

Put `<bar>` anywhere in `format` or `damage.format`:

```yaml
format: "<white><name></white> <bar> <color><hp>/<max></color>"
```

The number of filled segments is `ceil(HP ratio × bar.length)`. A living target always has at least one filled segment, and a dead target has none. The `bar.full`, `bar.empty` and `bar.empty-color` values are inserted as plain text, so MiniMessage tags in them are not interpreted.

### Display duration

- With the default `0`, the text is sent once and fades from the action bar on its own.
- The first display is sent one server tick after the hit, once the target's new HP is known.
- With a positive value such as `3.0`, the target's HP is refreshed once per second until the time runs out, and then the display is cleared. Every new hit replaces the target and damage and restarts the timer. The time is measured from the first display.
- Fractions are rounded up to the next server tick (normally 1/20 second). Real time depends on the server's tick rate.
- Turning the display off, leaving the server, `/hithealth reload` and disabling the plugin all stop the display.

### Exclusions

- A target is ignored if its world or its entity type is in a list. The target's world is checked, not the attacker's.
- Use Bukkit enum names such as `ENDERMAN`. Translated names and IDs such as `minecraft:enderman` are not accepted.
- `show-players: false` and the armor stand rule still apply when `exclusions.enabled` is `false`.

### Invalid values

The configuration is checked when it is loaded. For each invalid entry, a warning is written to the console and a fallback is used:

| Setting | When it is invalid |
|---|---|
| `format`, `damage.format` | Default text is used if the MiniMessage text cannot be parsed. |
| `thresholds.high`, `thresholds.low` | Both go back to `0.5` and `0.25` unless both are numbers from 0 to 1 and `high` is at least `low`. |
| `colors.*`, `bar.empty-color` | Default color is used. |
| `decimals` | Whole numbers outside 0–2 are clamped to 0 or 2. Anything else becomes `1`. |
| `bar.length`, `bar.full`, `bar.empty` | Default value is used. |
| `display.mode` | `actionbar` is used. |
| `display.duration-seconds` | Negative, infinite or non-numeric values become `0`. Values above 60 become 60. |
| `bossbar.color`, `bossbar.overlay`, `bossbar.hide-after-seconds` | Default value is used. |
| `placeholderapi.target-timeout-seconds` | `10` is used unless it is a whole number from 1 to 600. |
| `true`/`false` settings | Default value is used. |
| Entries in `exclusions.worlds`, `exclusions.entity-types` | The entry is skipped. |

## PlaceholderAPI

When [PlaceholderAPI](https://www.spigotmc.org/resources/placeholderapi.6245/) is installed, HitHealth registers placeholders under the `hithealth` identifier. Nothing needs to be configured, and HitHealth works normally without PlaceholderAPI.

| Placeholder | Value |
|---|---|
| `%hithealth_enabled%` | `true` or `false`: whether the player's own display is on. |
| `%hithealth_target_name%` | Name of the latest target as plain text, in the player's client language. |
| `%hithealth_target_hp%` | Remaining HP of the target, formatted like `<hp>`. |
| `%hithealth_target_max%` | Max HP of the target, formatted like `<max>`. |
| `%hithealth_target_damage%` | Damage of the latest hit, formatted like `<damage>`. |
| `%hithealth_target_percent%` | Remaining HP as a whole-number percentage. Rounded up while alive, `0` when dead. |
| `%hithealth_target_bar%` | The `<bar>` text without colors. |

- The `target_*` placeholders use the latest hit that was shown to the player. They return an empty string when there is no such hit, when the player is offline, or when the hit is older than `placeholderapi.target-timeout-seconds`.
- HP is `0` when the target has died or no longer exists.
- When a placeholder is requested outside the server thread (for example by an asynchronous scoreboard), the values come from the last time the display was drawn, not from the live entity.
- Unknown `hithealth` placeholders return null, so other expansions can handle them.

## Troubleshooting

| Problem | What to check |
|---|---|
| The HP display does not appear | The player has `hithealth.use`, has not turned it off with `/hithealth off`, and the target is not excluded (`show-players`, `exclusions.*`, armor stands). |
| Another plugin's action bar text replaces the HP display, or the other way round | Set `display.mode: bossbar`. In `both` mode the action bar part can still be overwritten. |
| A setting seems to be ignored | Look for a HitHealth warning in the console after `/hithealth reload`. See [Invalid values](#invalid-values). |
| A placeholder is empty | The player has not hit anything shown by HitHealth within `placeholderapi.target-timeout-seconds`. |

## Build and tests

With Java 21 or later and Maven installed:

```bash
mvn -B package
```

This runs the unit tests and writes `target/hithealth-1.0.0.jar`. To run only the unit tests:

```bash
mvn -B test
```

`scripts/test-hithealth-paper.py` runs an optional check on a real Paper server. It needs Python 3.10 or later and [paper-plugin-kit](https://github.com/spa77k/paper-plugin-kit) cloned next to this repository.

1. Build the plugin with `mvn -B package`.
2. Run the script:

   ```bash
   python3 scripts/test-hithealth-paper.py
   ```

- The script uses `paper-26.2-129.jar` from `paper-plugin-kit/server-data/`, or from the folder in the `PAPER_SERVER_DATA` environment variable. If the JAR is missing, it is downloaded from PaperMC and its SHA-256 is checked. Set `PAPER_NO_DOWNLOAD=1` to turn the download off.
- Java is taken from `JAVA_BIN`, then `JAVA_HOME`, then Homebrew's OpenJDK, then `java` on `PATH`.
- The server runs in `target/hithealth-paper-smoke` and the script writes `eula=true`. Run it only if you accept the [Minecraft EULA](https://www.minecraft.net/eula).

## License

[MIT License](LICENSE)
