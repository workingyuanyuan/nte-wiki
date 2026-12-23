---
title: Esper Cycles
description: Esper Cycles are reactions between adjacent attributes, triggered when the party switches characters.
aliases:
  - 異能環合
  - 异能环合
  - 異能連環
  - 에스퍼 사이클
appliesTo: Version 1.5, game data 1.5.4
lastVerified: 2026-12-23
caveat: Charge and Discord are not set off by a switch of their own. They happen when a target already carries two reactions, Blossom on a target in Remora, or Nova and Scorch together.
sources:
  - title: nanoka.cc game data 1.5.4, character files (passive texts in English)
    url: https://static.nanoka.cc/nte/1.5.4/en/character/1003.json
  - title: nanoka.cc game data 1.5.4, character files (passive texts in Chinese)
    url: https://static.nanoka.cc/nte/1.5.4/zh/character/1003.json
  - title: nanoka.cc game data 1.5.4, character files (passive texts in Japanese)
    url: https://static.nanoka.cc/nte/1.5.4/ja/character/1003.json
  - title: nanoka.cc game data 1.5.4, character files (passive texts in Korean)
    url: https://static.nanoka.cc/nte/1.5.4/ko/character/1003.json
  - title: NTE_Assets, game text (Localization/en, commit c457cb6, game version 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/en/game.json
  - title: NTE_Assets, game text (Localization/zh-Hant, commit c457cb6, game version 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hant/game.json
  - title: NTE_Assets, game text (Localization/zh-Hans, commit c457cb6, game version 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hans/game.json
  - title: NTE_Assets, game text (Localization/ja, commit c457cb6, game version 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ja/game.json
  - title: NTE_Assets, game text (Localization/ko, commit c457cb6, game version 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ko/game.json
  - title: 'NTE_Assets, game data table DT_ReactionDamageData (commit c457cb6, game version 1.5.4): base damage of the reactions'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Reaction/DT_ReactionDamageData.json
  - title: 'NTE_Assets, game data table DT_ReactionEffectFigure (commit c457cb6, game version 1.5.4): durations, intervals and amounts of the reactions'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Reaction/DT_ReactionEffectFigure.json
  - title: 'NTE_Assets, game data table DT_SkillDamageData (commit c457cb6, game version 1.5.4): base energy, Cycle gauge, Break value, fixed CRIT Rate and skill type of each hit'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillDamageData.json
  - title: NGA forum, player analysis of damage and Esper Cycle mechanics, in Simplified Chinese (read 2026-12-23)
    url: https://bbs.nga.cn/read.php?tid=46659382
  - title: 零号攻略组, video on how Esper Cycles resolve, Bilibili, in Simplified Chinese (2026-06-25)
    url: https://www.bilibili.com/video/BV1E97868EJ7/
  - title: GameWith, Cycle Intensity guide
    url: https://gamewith.net/nte/76296
---

## The cycle

The six attributes sit on a ring in this order: Cosmos, Anima, Incantation, Chaos, Psyche, Lakshana, and back to Cosmos. Charge and Discord combine three neighbours.

When the Cycle gauge is full and the player switches to a character whose attribute borders the one on the field, the incoming character makes an Entry Attack and the gauge of the character who leaves is emptied. The reaction takes effect on the enemies that the Entry Attack hits (game text).

The gauge holds 100.[^1] Most hits of Basic Attacks, Redirect Skills, Plunge Attacks and Critical Ripostes fill it, each by a fixed amount. Support Skills and Ultimates do not, except [Linko](/characters/linko/)'s own Synced Strike and some Ultimate hits of [Elyms](/characters/elyms/), [Fadia](/characters/fadia/) and [Shinku](/characters/shinku/) (game data). Characters with the role tag "Instant Cycle" have a Redirect Skill that gives all 100 at once,[^1] though not every form of it does: of those of Elyms, only The Ones Who Left (game text).

## Reactions

| Reaction | Attributes | Effect (game text) |
| --- | --- | --- |
| Blossom | Cosmos, Anima | A Vita Bud grows near the target and blooms 5 Vita Pistils; every 2 s a Pistil flies at a target in range and explodes for area damage. Up to 3 Vita Buds at once |
| Hexed | Anima, Incantation | For 12 s, Anima or Incantation damage taken by the target adds a follow-up attack worth 20% of that damage |
| Scorch | Incantation, Chaos | The target takes damage over time for 15 s |
| Nova | Chaos, Psyche | The target is in Nova for 5 s; when it ends, the target takes heavy Mental damage |
| Stain | Psyche, Lakshana | For 12 s the target takes 20% more Psyche and Lakshana damage |
| Remora | Lakshana, Cosmos | For 5 s the target moves and attacks more slowly, recovering over time; repeated Remora wears off faster |
| Charge | Lakshana, Cosmos, Anima | When Vita Pistils hit a target in Remora, the active character gains 10 extra Ultimate Energy |
| Discord | Incantation, Chaos, Psyche | A target in Nova and Scorch at the same time loses a percentage of its Break: [Combat formulas](/systems/combat/) |

Scorch deals its damage once a second, and Charge gives its energy at most once every 0.8 s (game data).

## Whose stats count

A reaction set off by a switch involves two characters: the one on the field and the one switched in. Whose stats count depends on the reaction.

| Reaction | Whose stats count | Basis |
| --- | --- | --- |
| Blossom, Scorch, Nova | Of the two, the one whose final effect is higher, whether that character switched in or out | Game text |
| Hexed, Stain | The character who deals the Anima or Incantation damage (Hexed), or the Psyche or Lakshana damage (Stain), while the effect lasts | Game text |

The final effect of Blossom, Scorch and Nova is the character's base reaction damage, which grows with level, multiplied by the Cycle Intensity factor. On a tie, the character whose Entry Attack set off the reaction counts.[^1] The choice is fixed when the reaction triggers, but that character's buffs count as they stand: once a DEF ignore effect on it ends, the Vita Pistils that follow no longer ignore DEF.[^2]

## Reaction damage

| Reaction | Damage | Basis |
| --- | --- | --- |
| Blossom, each Vita Pistil | Base damage × (1 + Cycle Intensity ÷ 600) × DEF × RES | Player test[^1][^2]; Game data for the base |
| Scorch, each second | Base damage × (1 + Cycle Intensity ÷ 600) × Crit × DEF × RES | Player test[^1][^2]; Game data for the base |
| Nova | Base damage × (1 + Cycle Intensity ÷ 600) × Mental RES | Player test[^1][^2]; Game data for the base |
| Hexed, the follow-up attack | Damage of the hit × (20% + 24% × Cycle Intensity ÷ (Cycle Intensity + 180)) | Game text for the 20%; Player test[^1][^2] |
| Stain, on Psyche and Lakshana damage | Damage × (1 + 20% + 24% × Cycle Intensity ÷ (Cycle Intensity + 180)) | Game text for the 20%; Player test[^1][^2] |

Blossom and Scorch deal the attribute of the character whose stats count, so that character's level and RES ignore set the [DEF and RES multipliers](/systems/combat/). Nova always deals Mental damage. The Cycle Intensity terms fit the increases that the stats screen shows.[^1] The passives of [Linko](/characters/linko/) and [Blackbird](/characters/blackbird/) raise the 20% base to 30%, Linko for Hexed and Blackbird for Stain (game text).

| Cycle Intensity | Factor for Blossom, Scorch and Nova | Hexed and Stain |
| --- | --- | --- |
| 0 | 1 | 20% |
| 100 | 1.167 | 28.57% |
| 200 | 1.333 | 32.63% |
| 300 | 1.5 | 35% |
| 600 | 2 | 38.46% |

Base damage is a value of the game data for each band of five character levels:[^1]

| Character level | Blossom, each Vita Pistil | Scorch, each second | Nova |
| --- | --- | --- | --- |
| 1–5 | 80 | 20 | 400 |
| 6–10 | 120 | 35 | 600 |
| 11–15 | 200 | 60 | 1,000 |
| 16–20 | 300 | 90 | 1,500 |
| 21–25 | 400 | 120 | 2,000 |
| 26–30 | 600 | 180 | 3,000 |
| 31–35 | 800 | 240 | 4,000 |
| 36–40 | 1,000 | 300 | 5,000 |
| 41–45 | 1,700 | 510 | 8,500 |
| 46–50 | 2,200 | 660 | 11,000 |
| 51–55 | 3,600 | 1,080 | 18,000 |
| 56–60 | 5,000 | 1,500 | 25,000 |
| 61–65 | 6,000 | 1,800 | 30,000 |
| 66–70 | 7,000 | 2,100 | 35,000 |
| 71–75 | 8,000 | 2,400 | 40,000 |
| 76–80 | 9,000 | 2,700 | 45,000 |

At level 80 with 300 Cycle Intensity, Nova deals 45,000 × 1.5 × 0.8 = 54,000 to an enemy with 20% Mental RES.

No reaction takes DMG bonuses.[^2] [Sakiri](/characters/sakiri/)'s passive still raises Scorch, because it is a multiplier of its own.[^1] Of the reactions, only Scorch can land critical hits by default. Its CRIT Rate is fixed at 50% (game data), and it uses the CRIT DMG of the character whose stats count. Cycle Intensity has no effect on Remora, Charge and Discord, which deal no damage.[^3]

- Vita Pistils do not set off Hexed.[^2]
- A new Scorch replaces the one on the target instead of stacking ([Zankou](/characters/zankou/)'s passive aside).[^2]
- Two Novas on one target coexist and burst separately when their stats come from different characters; from the same character, the new Nova bursts the old one at once.[^2] A second analysis differs: a new Nova always bursts the old one.[^1]
- Effects that apply "when Nova ends" wait until the last Nova on the target runs out and bursts; a Nova burst early does not count.[^2]

## Character enhancements

Every playable character has a passive that strengthens one or two reactions. The passive works for the whole party while that character is on the team.[^2]

| Reaction | Character | Passive text (game data 1.5.4) |
| --- | --- | --- |
| Blossom | [Nanally](/characters/nanally/) | Fires 10 Vita Pistils with Vita Bud, reducing the interval between each shot to 1s. |
| Blossom | [Mint](/characters/mint/) | Expands Vita Pistils' damage area on hit. |
| Blossom | [Hotori](/characters/hotori/) | Prevents Vita Bud attacks from pausing during Time Stop. |
| Blossom | [Jiuyuan](/characters/jiuyuan/) | Spawns 1 additional Vita Bud and increases Vita Bud limit on field to 6. |
| Blossom | [Iroi](/characters/iroi/) | Generates a Vita Bud Copy when the current Vita Bud has existed for 3s. This copy cannot duplicate and does not count toward the Vita Bud limit. The copy produces 20 Copied Vita Pistils. Every 0.5s, one Copied Vita Pistil flies toward a target within range and explodes, dealing 37.5% of the original Vita Pistil's DMG. |
| Remora | [Skia](/characters/skia/) | Inflicts an additional Remora on a target when Fang Thrust locks onto them in Remora state. |
| Remora | [Hathor](/characters/hathor/) | Extends the target's Remora duration to 12s and increases Crit Rate by 10% when the whole team attack a target affected by Remora. |
| Remora | [Akane Rin](/characters/akane-rin/) | Grants Akane Rin an enhancement that lasts until she leaves combat after the team triggers Remora for the first time. Applies Remora to the target affected by Overtone and to all enemies within Reverb Field every 3s. Deals Lakshana DMG (counts as Redirect Skill DMG) equal to 150% of Akane Rin's ATK whenever the team reapplies Remora to an affected target. Increases this DMG by 20% for each 1s of Remora duration remaining on the target, up to 160%. Calculates each target's remaining Remora duration independently. Triggers this DMG no more than once per target every 1s. |
| Remora | [Chaos](/characters/chaos/) | Deals Lakshana DMG equal to 800% of ATK to the target when Remora ends, based on Remora's duration. Each second beyond the base 5s duration increases total DMG by 45%, up to 300%. Resets Remora's duration when reapplied. |
| Remora | [Elyms](/characters/elyms/) | Causes Elyms to reapply Remora to the same target after 7.5s whenever an ally applies Remora. Triggers at most once every 7s. Remora applied this way cannot trigger this effect again. |
| Charge | [Edgar](/characters/edgar/) | Grants 120 Ultimate Energy instantly when a character triggers Charge using a Support Skill. Disables Ultimate Energy gain from Vita Pistils when hitting Slowed targets afterward. Cooldown: 30s. |
| Charge | [Esper Zero](/characters/zero/) | Restores HP equal to 50% of Zero's Base ATK when the active character gains Ultimate Energy. |
| Charge | [Chiz](/characters/chiz/) | Grants active characters 4 additional Ultimate Energy. |
| Charge | [Shinku](/characters/shinku/) | Grants off-field characters the same amount of Charge when the active character gains Ultimate Energy. While Shinku is active and in Charge state, each trigger deals AoE DMG equal to 400% of ATK (scales with Basic Attack level, reaching 863.6% at level 11), and increases her ATK by 5% for 30s, up to 10 stacks. Cooldown: 1s. |
| Charge | [Elyms](/characters/elyms/) | Increases the whole team's Cosmos DMG by 3.75% for 30s whenever the active character gains Ultimate Energy, up to 8 stacks. Resets the duration when triggered again. |
| Hexed | [Linko](/characters/linko/) | Increases the base DMG of additional Follow-up Attacks from Hexed to 30% while Linko is on the team. Targets affected by Hexed take 10% more Follow-up Attack DMG. |
| Scorch | [Sakiri](/characters/sakiri/) | Increases DoT taken by the target by 25% for each type of DoT effect while in Scorch state, up to 100%. |
| Scorch | [Baicang](/characters/baicang/) | Inflicts another instance of Scorch with the same effect as the existing one when a Power Word is generated on a target affected by Scorch. |
| Scorch | [Adler](/characters/adler/) | Applies one of three random debuffs whenever Scorch is inflicted on a target: -20% ATK, -10% Esper Resistance, or +10% Break Efficiency, lasting for 15s. The same effect cannot stack. |
| Scorch | [Zankou](/characters/zankou/) | Scorch can be stacked up to 3 times. For each DoT effect allies inflict on a target afflicted with Scorch, Zankou inflicts 1 stack of Scorch on them, replacing the DMG, type, and duration of existing Scorch on the target with those of the newly inflicted effect. Scorch inflicted by this effect cannot trigger it again. |
| Nova | [Haniel](/characters/haniel/) | Allows all allies to drain ATK from the target when Nova ends. The target loses ATK equal to 4% of Haniel's Base ATK, and each ally gains ATK equal to 8% of Haniel's Base ATK. The total drain is capped at 16% of Haniel's Base ATK, and the target cannot lose more than 20% of their initial ATK. Restores both parties' stats upon exiting combat. |
| Nova | [Fadia](/characters/fadia/) | Allows all allies to drain Max HP from the target when Nova ends. The target loses Max HP equal to 200% of Fadia's base Max HP, and each ally gains Max HP equal to 10% of Fadia's base Max HP. Total drained cannot exceed 50% of Fadia's base Max HP. Restores both parties' stats upon exiting combat. |
| Nova | [Blackbird](/characters/blackbird/) | When Nova ends, deals additional Mental DMG equal to 20% of the actual total DMG taken by the target while Nova was active (excluding DMG dealt by the Support Skill that triggered Nova and by Nova itself), up to 1,000× Blackbird's Base ATK. This additional DMG is not affected by any other DMG Buffs or Debuffs. Inflicts Nova on the target once afterward. Prevents Nova inflicted by this effect from triggering the Nova reapplication effect again. |
| Nova | [Aurelia](/characters/aurelia/) | Deals 3 instances of Psyche DMG to the target after their Nova status ends, each equal to 50% of ATK. |
| Discord | [Lacrimosa](/characters/lacrimosa/) | Deals additional DMG equal to 400% of ATK to the target when Discord is triggered, if the target is already Broken. |
| Discord | [Daffodill](/characters/daffodill/) | Further reduces the target's Break cap by 10% for 30s while affected by Discord and restores it to normal upon leaving combat. Stacks Discord Enhancement effects up to a maximum reduction of 20% of the target's initial Break cap. |
| Stain | [Blackbird](/characters/blackbird/) | Increases Stain's base DMG Bonus to 30% and extends its duration to 20s. |

[^1]: [NGA forum, player analysis of damage and Esper Cycle mechanics, in Simplified Chinese (read 2026-12-23)](https://bbs.nga.cn/read.php?tid=46659382)
[^2]: [零号攻略组, video on how Esper Cycles resolve, Bilibili, in Simplified Chinese (2026-06-25)](https://www.bilibili.com/video/BV1E97868EJ7/)
[^3]: [GameWith, Cycle Intensity guide](https://gamewith.net/nte/76296)
