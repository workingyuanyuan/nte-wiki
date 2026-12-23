---
title: Combat formulas
description: How NTE calculates damage, critical hits, Break and Ultimate Energy.
aliases:
  - 戰鬥數值
  - 战斗数值
  - 戦闘の計算式
  - 전투 공식
appliesTo: Version 1.5, game data 1.5.4
lastVerified: 2026-12-23
caveat: Break does not make the enemy take more damage. It stops the enemy for a while and deals one Break Damage hit, worked out from all four party members.
sources:
  - title: nanoka.cc game data 1.5.4, character files in English (base Crit, Ultimate Energy cost, role tags)
    url: https://static.nanoka.cc/nte/1.5.4/en/character/1003.json
  - title: nanoka.cc game data 1.5.4, character files in Chinese
    url: https://static.nanoka.cc/nte/1.5.4/zh/character/1003.json
  - title: nanoka.cc game data 1.5.4, character files in Japanese (base Crit, Ultimate Energy cost, role tags)
    url: https://static.nanoka.cc/nte/1.5.4/ja/character/1003.json
  - title: nanoka.cc game data 1.5.4, character files in Korean (base Crit, Ultimate Energy cost, role tags)
    url: https://static.nanoka.cc/nte/1.5.4/ko/character/1003.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in English (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in Chinese (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in Japanese (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in Korean (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in English (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in Chinese (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in Japanese (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: 'nanoka.cc game data 1.5.4, enemy files in Korean (DEF and RES by level; example: Empty Shell)'
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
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
  - title: 'NTE_Assets, game data table DT_SkillDamageData (commit c457cb6, game version 1.5.4): base energy, Cycle gauge, Break value, fixed CRIT Rate and skill type of each hit'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillDamageData.json
  - title: 'NTE_Assets, game data table DT_GameplayAbilityCostData (commit c457cb6, game version 1.5.4): cost of each Ultimate'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_GameplayAbilityCostData.json
  - title: 'NTE_Assets, game data table DT_GlobalCommonData (commit c457cb6, game version 1.5.4): level base of Break Damage'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/GlobalCharacterData/DT_GlobalCommonData.json
  - title: 'NTE_Assets, game data table DT_SkillTeamChargeRelationData (commit c457cb6, game version 1.5.4): share of Ultimate Energy for the rest of the team'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillTeamChargeRelationData.json
  - title: 'NTE_Assets, game data table DT_SkillRestrainUnbalData (commit c457cb6, game version 1.5.4): damage and Break coefficients by attribute'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillRestrainUnbalData.json
  - title: NGA forum, player analysis of damage and Esper Cycle mechanics, in Simplified Chinese (read 2026-12-23)
    url: https://bbs.nga.cn/read.php?tid=46659382
  - title: 零号攻略组, video on damage multipliers, Bilibili, in Simplified Chinese (2026-06-21)
    url: https://www.bilibili.com/video/BV13ijt6gEF4/
  - title: 零号攻略组, video on how Esper Cycles resolve, Bilibili, in Simplified Chinese (2026-06-25)
    url: https://www.bilibili.com/video/BV1E97868EJ7/
  - title: Beware the Raddish, video on how damage is calculated, YouTube (2026-07-21)
    url: https://www.youtube.com/watch?v=B6TrwDEAlSs
  - title: 叫我棉被, Nanally guide video, Bilibili, in Simplified Chinese (2026-04-23)
    url: https://www.bilibili.com/video/BV1ybo8BPEpx/
  - title: 叫我棉被 and 零号攻略组, Lacrimosa guide video, Bilibili, in Simplified Chinese (2026-05-28)
    url: https://www.bilibili.com/video/BV1BNGS6KEXm/
  - title: 叫我棉被 and 零号攻略组, Linko guide video, Bilibili, in Simplified Chinese (2026-09-03)
    url: https://www.bilibili.com/video/BV19rtS6vEg7/
  - title: 叫我棉被 and 零号攻略组, Zankou guide video, Bilibili, in Simplified Chinese (2026-08-13)
    url: https://www.bilibili.com/video/BV1ksg76LETE/
---

## Damage

Damage = skill multiplier × scaling stat × DMG Bonus × Crit × DEF × RES × independent multipliers.

Bonuses inside one multiplier add up; separate multipliers multiply. The number on screen is rounded down, but the calculation keeps the fraction, ATK included.[^4] By default one hit deals at most 9,999,999.[^1]

Game text is wording that the game shows. Game data is a value read from the game's files. Player test is a relation that players worked out from the numbers on screen.

| Multiplier | How it works | Basis |
| --- | --- | --- |
| Skill multiplier | Most skills scale with ATK; some scale with HP or DEF, and the skill text says so | Game text |
| Scaling stat | ATK = (character base ATK + Arc base ATK) × (1 + ATK%) + flat ATK. HP and DEF = character base × (1 + bonus%) + flat bonus | Player test[^1] |
| DMG Bonus | 1 + every damage bonus that applies (universal, attribute, skill type and so on) − any reduction of the damage the attacker deals | Player test[^1][^2] |
| Starting Crit | Every character starts with 5% CRIT Rate and 50% CRIT DMG; enemies have 0% of both | Game data |
| Crit | A critical hit multiplies damage by 1 + CRIT DMG. The average over many hits is 1 + CRIT Rate × CRIT DMG | Player test[^1] |
| DEF | (600 + 6 × attacker level) ÷ (target DEF + 600 + 6 × attacker level) | Player test[^1][^2] |
| RES | 1 − RES, for RES from 0% to 60%; above and below that range the curve is less steep | Player test[^1][^2] |
| Independent | Effects that multiply on their own: two 10% effects give 1.1 × 1.1 = 1.21, not 1.2. Stain is one. Final DMG is another: [Sakiri](/characters/sakiri/)'s Scorch passive and the bonus that [Adler](/characters/adler/)'s Redirect Skill gets from Karma both belong to it and add up inside it.[^1] Skill texts rarely call a bonus Final DMG | Player test[^1][^2]; Game text for the name |

## Enemy DEF

| Enemy | DEF | Basis |
| --- | --- | --- |
| Most enemies | 600 + 6 × level (1,080 at Lv. 80) | Game data |
| Enemies in Beyond the Rails | 540 + 6 × level (1,080 at Lv. 90) | Game data |
| Empty Shell, Backstreet Boxer and Rooftop Boxer in the open world | About twice the DEF of other enemies of their level | Game data |

With no DEF reduction or DEF ignore, the DEF multiplier against most enemies comes to (100 + attacker level) ÷ (200 + attacker level + enemy level):

| Character level | Enemy Lv. 60 | Enemy Lv. 70 | Enemy Lv. 80 | Enemy Lv. 90 |
| --- | --- | --- | --- | --- |
| 60 | 50.0% | 48.5% | 47.1% | 45.7% |
| 70 | 51.5% | 50.0% | 48.6% | 47.2% |
| 80 | 52.9% | 51.4% | 50.0% | 48.6% |

In Beyond the Rails an enemy counts as 10 levels lower: a Lv. 80 character keeps 50% of its damage against a Lv. 90 enemy.

DEF reductions on the enemy add up; DEF ignore on the attacker multiplies with them. 20% DEF reduction and 30% DEF ignore leave 0.8 × 0.7 = 56% of the enemy's DEF.[^2]

## Weakness and RES

Attacks of an enemy's weakness attribute deal more damage because the enemy has less RES to that attribute. There is no weakness multiplier beside it: every attribute has the same damage coefficient, 1, against each of the seven types of Break gauge (game data).

| Enemy | RES to its weakness | RES to other attributes | Basis |
| --- | --- | --- | --- |
| Open-world enemies with a weakness | 16% | 20% | Game data |
| Most open-world enemies without a weakness | No weakness | 20% | Game data |
| Empty Shell in the open world | No weakness | 28% | Game data |
| Beyond the Rails, Fracture Circle | 0% | 20% | Game data |
| Beyond the Rails, Special Routes after the first | 10% | 30% | Game data |

An enemy without a weakness has the same RES to every attribute. Mental RES equals the RES to the attributes that are not a weakness.

RES reduction on the enemy and RES ignore on the attacker add up, and both are subtracted from the enemy's RES.[^2] [Adler](/characters/adler/)'s 10% RES reduction lowers Mental RES too.[^1] The result sets the multiplier:

| RES after reductions | Multiplier | Examples | Basis |
| --- | --- | --- | --- |
| Above 60% | 1 ÷ (6.25 × RES − 1.25) | 80%: 0.267; 100%: 0.2 | Player test[^1] |
| 0% to 60% | 1 − RES | 10%: 0.9; 16%: 0.84; 20%: 0.8; 30%: 0.7; 60%: 0.4 | Player test[^1][^2] |
| Below 0% | 1 − RES ÷ (1 − RES) | −10%: 1.091; −20%: 1.167; −50%: 1.333 | Player test[^1][^2] |

## Damage types

| Damage | DMG Bonus | Crit | DEF and RES | Basis |
| --- | --- | --- | --- | --- |
| Skill hit | Universal, the hit's attribute, its skill type | The character's own | DEF; RES to the attribute | Player test[^1] |
| Follow-up attack | As a skill hit, plus bonuses to Follow-up Attack DMG | The character's own | As a skill hit | Game text for those bonuses; Game data for the skill type |
| Damage over time (DoT) other than Scorch | As a skill hit, plus bonuses to DoT | CRIT Rate fixed at 50% | As a skill hit | Player test[^1]; Game text for DoT bonuses; Game data for the CRIT Rate |
| Mental damage of [Fadia](/characters/fadia/)'s Ultimate | Universal and Mental | The character's own | No DEF; Mental RES | Player test[^3]; Game data for Crit |
| [Esper Cycle](/systems/esper-cycles/) reactions | None | Scorch only, CRIT Rate fixed at 50% | Blossom, Scorch: as a skill hit. Nova: no DEF, Mental RES | Player test[^1][^3] |
| Break Damage | Break DMG bonuses only | None | DEF; RES to each character's attribute | Player test[^1] |

- Every hit has one skill type, follow-up attacks included (game data). All hits of the Underboss that [Nanally](/characters/nanally/) summons are Basic Attack hits, those of its Redirect Skill and Support Skill moves too, and give no Ultimate Energy, Cycle gauge or Break.
- [Linko](/characters/linko/)'s Synced Strike is a Support Skill whose damage counts as Follow-up Attack DMG. It uses Linko's stats and her Support Skill level, whoever strikes (game text).
- The DoT hits with the fixed 50% CRIT Rate are Scorch, [Lacrimosa](/characters/lacrimosa/)'s Nightmare, the DoT of [Adler](/characters/adler/)'s Redirect Skill, the DoT of [Baicang](/characters/baicang/)'s Ultimate and the two DoTs of [Zankou](/characters/zankou/) (game data). More CRIT Rate does nothing for them; CRIT DMG does.
- The bonus damage that [Chiz](/characters/chiz/)'s Redirect Skills deal from Grains cannot crit, except that the first Grain Settlement in Grain Market always does (game text). It is an amount per Grain × the number of Grains instead of skill multiplier × scaling stat, so ATK does not raise it.[^1]
- Lacrimosa, Adler, Baicang and Zankou carry the role tag "DoT". A skill that hurts every second is not DoT by that alone:[^2] [Jiuyuan](/characters/jiuyuan/)'s Lethal Rose Pact is not DoT.[^1]

## Worked example

[Nanally](/characters/nanally/) at Lv. 80 with [Ready-Ready](/systems/arcs/) at Lv. 80 lands the first hit of Colucci Secret Skill (Basic Attack Lv. 10) on a Lv. 90 Teehee Bear, weak to Anima, on a Special Route of Beyond the Rails.[^4]

| Step | Calculation | Result |
| --- | --- | --- |
| ATK | (636 + 570) × (1 + 32.5%) + 366 | 1,963.95 |
| Skill multiplier × ATK | 59.2% × 1,963.95 | 1,162.66 |
| DMG Bonus | 1 + 47.5% Anima + 29% Universal | 1.765 |
| DEF | 1,080 ÷ (1,080 + 1,080) | 0.5 |
| RES | 1 − 10% | 0.9 |
| Hit without a crit | 1,162.66 × 1.765 × 0.5 × 0.9 | 923.44, shown as 923 |
| Critical hit, 64.4% CRIT DMG | 923.44 × 1.644 | 1,518.14, shown as 1,518 |
| Average, 69% CRIT Rate | 923.44 × (1 + 69% × 64.4%) | 1,333.78 |

The game showed 1,518 for this critical hit. The next one came with 8% more CRIT DMG from the Fireflies and the Forest set: 923.44 × 1.724 = 1,592.01, and the game showed 1,592. Both match once rounded down.[^4]

## Break

The white bar under an enemy's HP is its Break gauge. Hits take Break from it. At zero the enemy is Broken: it cannot act for a while and takes one hit of Break Damage, based on the whole team (game text). Being Broken does not by itself raise the damage of other hits.[^1] Some enemies have special effects while Broken: in the commission Clearing After Snowfall, breaking the [Rain-Sweeping Maid](/anomalies/rain-sweeping-maid/) greatly reduces its DEF (game text).

Break taken by a hit = the hit's Break value × (1 + the attacker's Break Efficiency) × the enemy's Break Efficiency taken.[^1] [Daffodill](/characters/daffodill/)'s Resonance stacks raise the first, [Adler](/characters/adler/)'s Scorch enhancement the second, so the two multiply.

| Source | Break taken | Basis |
| --- | --- | --- |
| Any hit | A fixed value per hit, whatever damage it deals; 0.226 for the first hit of Nanally's Colucci Secret Skill | Game data |
| Critical Riposte | 2.5 in total for most characters | Game data |
| Support Skill | 2.5 in total for most characters | Game data |
| Support Skill of the enemy's weakness attribute | More than that | Game text |
| Discord | 15% of the gauge maximum. Half of that against an enemy 1 to 5 levels above the character, a fifth against one more than 5 levels above; in co-op, divided by the number of players | Player test[^1] |

Break Damage is worked out for each of the four party members and the results are added. Each member's share is:

Break Damage = level base × (1 + Break Intensity ÷ 300 + Break DMG bonus) × (Break gauge maximum ÷ 3) × DEF × RES.

| Term | Value | Basis |
| --- | --- | --- |
| Level base | Grows with character level: 91 at Lv. 1, 3,603 at Lv. 80 | Game data |
| Break Intensity | Raises only that character's own share | Game text |
| Break Intensity ÷ 300 | Fits the bonus that the stats screen shows | Player test[^1] |
| Break DMG bonus | From Daffodill's kit, and 300% for the whole party from [Zankou](/characters/zankou/)'s Awakening Bloom in Blood, added to Break Intensity ÷ 300 | Game text; Player test[^8] for the adding |
| Break gauge maximum ÷ 3 | The enemy's original maximum: Daffodill's Discord enhancement, which lowers it for a time, makes Break come sooner without lowering this term | Player test[^1] |
| DEF, RES | As for damage, with the character's own level and attribute | Player test[^1] |

| Character level | 1 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Level base | 91 | 114 | 140 | 257 | 462 | 854 | 1,440 | 2,384 | 3,603 |

Characters off the field contribute too; defeated ones do not. Esper Zero and Mint at Lv. 1 against a Lv. 9 Picture Frame (gauge 45, DEF 654, Anima RES 16%, other RES 20%) give 91 × 15 × 606 ÷ 1,260 × (0.8 + 0.84) = 1,076.66, and the game showed 1,076.[^1]

## Ultimate Energy

Most Ultimates cost 100 or 120 Ultimate Energy (game data). [Hotori](/characters/hotori/)'s Ultimate needs no Ultimate Energy and has no cooldown; [Shinku](/characters/shinku/)'s Ultimate spends Defiant Spirit instead.

| Cost | Characters |
| --- | --- |
| 100 | [Akane Rin](/characters/akane-rin/), [Blackbird](/characters/blackbird/), [Chaos](/characters/chaos/), [Chiz](/characters/chiz/), [Edgar](/characters/edgar/), [Elyms](/characters/elyms/), [Esper Zero](/characters/zero/), [Exe](/characters/exe/), [Hathor](/characters/hathor/), [Iroi](/characters/iroi/), [Jiuyuan](/characters/jiuyuan/), [Linko](/characters/linko/), [Mint](/characters/mint/), [Nanally](/characters/nanally/), [Skia](/characters/skia/) |
| 120 | [Adler](/characters/adler/), [Aurelia](/characters/aurelia/), [Baicang](/characters/baicang/), [Daffodill](/characters/daffodill/), [Fadia](/characters/fadia/), [Haniel](/characters/haniel/), [Lacrimosa](/characters/lacrimosa/), [Sakiri](/characters/sakiri/), [Zankou](/characters/zankou/) |

Of the characters with a cost, Cosmos, Anima and Lakshana characters cost 100; Incantation, Chaos and Psyche characters cost 120, except Blackbird and Exe at 100.

Energy gained from a hit = the hit's base energy × Charge Efficiency × team share.[^1]

| Term | Value | Basis |
| --- | --- | --- |
| Base energy | A fixed value per hit, which attack, damage and crits do not change; 1.138 for the first hit of Nanally's Colucci Secret Skill | Game data |
| Hits that give none | Among others, Ultimate hits, except the attacks of [Fadia](/characters/fadia/)'s Lilith state and [Elyms](/characters/elyms/)'s Remembrance, and Esper Cycle damage | Game data |
| Team share | 100% for the attacker, 60% for every other party member, whatever the party size | Game data for the 60%; Player test[^1] |
| Charge Efficiency | Each character's own; it raises only the energy that character gains | Player test[^1][^3] |

Energy from Charge goes to the active character; with [Shinku](/characters/shinku/) on the team, the others gain the same amount (game text). Energy from Awakenings goes to the character that the Awakening names. Charge Efficiency raises neither.[^1]

## Co-op and Pink Paws Heist

| Situation | Rule | Basis |
| --- | --- | --- |
| Co-op with 1, 2, 3 or 4 players | Enemy HP ×1, ×1.75, ×2.5, ×3.25; enemy ATK ×1, ×1.2, ×1.4, ×1.6; Break gauge ×1, ×2, ×3, ×4 | Player test[^1] |
| Pink Paws Heist | The story balance mode is on: each hit deals 10,000 × a ratio set for that hit, for most ATK skills its Lv. 1 multiplier, so the character's stats do not change it. Effects that raise a skill's multiplier still do, and so do Hexed and Stain | Player test[^1]; Game data for the ratios |

## Ultimate animations

While an Ultimate's animation plays, enemies' actions, timers, buff durations and skill cooldowns stop. Actions that party members have already started play to their end, those of a character just switched out included.[^5][^6][^7]

[^1]: [NGA forum, player analysis of damage and Esper Cycle mechanics, in Simplified Chinese (read 2026-12-23)](https://bbs.nga.cn/read.php?tid=46659382)
[^2]: [零号攻略组, video on damage multipliers, Bilibili, in Simplified Chinese (2026-06-21)](https://www.bilibili.com/video/BV13ijt6gEF4/)
[^3]: [零号攻略组, video on how Esper Cycles resolve, Bilibili, in Simplified Chinese (2026-06-25)](https://www.bilibili.com/video/BV1E97868EJ7/)
[^4]: [Beware the Raddish, video on how damage is calculated, YouTube (2026-07-21)](https://www.youtube.com/watch?v=B6TrwDEAlSs)
[^5]: [叫我棉被, Nanally guide video, Bilibili, in Simplified Chinese (2026-04-23)](https://www.bilibili.com/video/BV1ybo8BPEpx/)
[^6]: [叫我棉被 and 零号攻略组, Lacrimosa guide video, Bilibili, in Simplified Chinese (2026-05-28)](https://www.bilibili.com/video/BV1BNGS6KEXm/)
[^7]: [叫我棉被 and 零号攻略组, Linko guide video, Bilibili, in Simplified Chinese (2026-09-03)](https://www.bilibili.com/video/BV19rtS6vEg7/)
[^8]: [叫我棉被 and 零号攻略组, Zankou guide video, Bilibili, in Simplified Chinese (2026-08-13)](https://www.bilibili.com/video/BV1ksg76LETE/)
