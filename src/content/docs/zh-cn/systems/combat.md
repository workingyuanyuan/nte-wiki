---
title: 战斗数值
description: 《异环》如何计算伤害、暴击、倾陷与终结能量。
aliases:
  - Combat formulas
  - 戰鬥數值
  - 戦闘の計算式
  - 전투 공식
appliesTo: 1.5 版，游戏资料 1.5.4
lastVerified: 2026-12-23
caveat: 倾陷不会让敌人承受更高伤害，而是使敌人暂时无法行动并触发一次倾陷伤害，由全队四名角色共同计算。
sources:
  - title: nanoka.cc 游戏资料 1.5.4，角色档案（英文：基础暴击、终结能量消耗、角色标签）
    url: https://static.nanoka.cc/nte/1.5.4/en/character/1003.json
  - title: nanoka.cc 游戏资料 1.5.4，角色档案（中文）
    url: https://static.nanoka.cc/nte/1.5.4/zh/character/1003.json
  - title: nanoka.cc 游戏资料 1.5.4，角色档案（日文：基础暴击、终结能量消耗、角色标签）
    url: https://static.nanoka.cc/nte/1.5.4/ja/character/1003.json
  - title: nanoka.cc 游戏资料 1.5.4，角色档案（韩文：基础暴击、终结能量消耗、角色标签）
    url: https://static.nanoka.cc/nte/1.5.4/ko/character/1003.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（英文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（中文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（日文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（韩文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（英文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（中文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（日文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: nanoka.cc 游戏资料 1.5.4，敌人档案（韩文：各等级的防御力与抗性，例：空铠甲）
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
  - title: NTE_Assets，游戏文字（Localization/en，commit c457cb6，游戏版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/en/game.json
  - title: NTE_Assets，游戏文字（Localization/zh-Hant，commit c457cb6，游戏版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hant/game.json
  - title: NTE_Assets，游戏文字（Localization/zh-Hans，commit c457cb6，游戏版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hans/game.json
  - title: NTE_Assets，游戏文字（Localization/ja，commit c457cb6，游戏版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ja/game.json
  - title: NTE_Assets，游戏文字（Localization/ko，commit c457cb6，游戏版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ko/game.json
  - title: NTE_Assets，游戏资料表 DT_SkillDamageData（commit c457cb6，游戏版本 1.5.4）：每次命中的基础能量、环合值、倾陷值、固定暴击率与技能类型
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillDamageData.json
  - title: NTE_Assets，游戏资料表 DT_GameplayAbilityCostData（commit c457cb6，游戏版本 1.5.4）：各极轨终结的消耗
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_GameplayAbilityCostData.json
  - title: NTE_Assets，游戏资料表 DT_GlobalCommonData（commit c457cb6，游戏版本 1.5.4）：倾陷伤害的等级基础值
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/GlobalCharacterData/DT_GlobalCommonData.json
  - title: NTE_Assets，游戏资料表 DT_SkillTeamChargeRelationData（commit c457cb6，游戏版本 1.5.4）：其余队友获得的终结能量比例
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillTeamChargeRelationData.json
  - title: NTE_Assets，游戏资料表 DT_SkillRestrainUnbalData（commit c457cb6，游戏版本 1.5.4）：各属性的伤害与倾陷系数
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillRestrainUnbalData.json
  - title: NGA 论坛玩家分析：伤害与异能环合机制（简体中文，2026-12-23 读取）
    url: https://bbs.nga.cn/read.php?tid=46659382
  - title: 零号攻略组，伤害乘区解析影片，Bilibili（简体中文，2026-06-21）
    url: https://www.bilibili.com/video/BV13ijt6gEF4/
  - title: 零号攻略组，环合结算机制影片，Bilibili（简体中文，2026-06-25）
    url: https://www.bilibili.com/video/BV1E97868EJ7/
  - title: Beware the Raddish，伤害计算解说影片，YouTube（英文，2026-07-21）
    url: https://www.youtube.com/watch?v=B6TrwDEAlSs
  - title: 叫我棉被，娜娜莉攻略影片，Bilibili（简体中文，2026-04-23）
    url: https://www.bilibili.com/video/BV1ybo8BPEpx/
  - title: 叫我棉被、零号攻略组，安魂曲攻略影片，Bilibili（简体中文，2026-05-28）
    url: https://www.bilibili.com/video/BV1BNGS6KEXm/
  - title: 叫我棉被、零号攻略组，灵可攻略影片，Bilibili（简体中文，2026-09-03）
    url: https://www.bilibili.com/video/BV19rtS6vEg7/
  - title: 叫我棉被、零号攻略组，残虹攻略影片，Bilibili（简体中文，2026-08-13）
    url: https://www.bilibili.com/video/BV1ksg76LETE/
---

## 伤害

伤害 = 倍率 × 对应属性 × 增伤区 × 暴击区 × 防御区 × 抗性区 × 独立乘区。

同一乘区内的加成相加，不同乘区之间相乘。画面上的数字无条件舍去小数，计算时则保留小数，攻击力也是如此。[^4]单次伤害默认上限为 9,999,999。[^1]

「游戏文字」是游戏内显示的说明；「游戏资料」是游戏文件中的数值；「玩家实测」是玩家由画面上的数字推得的关系。

| 乘区 | 计算方式 | 依据 |
| --- | --- | --- |
| 倍率 | 多数技能依攻击力计算；部分依生命值或防御力计算，技能说明会注明 | 游戏文字 |
| 对应属性 | 攻击力 = (角色基础攻击力 + 弧盘基础攻击力) × (1 + 攻击力百分比) + 固定攻击力。生命值与防御力 = 角色基础值 × (1 + 百分比加成) + 固定加成 | 玩家实测[^1] |
| 增伤区 | 1 + 所有适用的伤害加成（通用增伤、属性增伤、技能类型增伤等）− 攻击者造成伤害的降低 | 玩家实测[^1][^2] |
| 初始暴击 | 每名角色基础暴击率为 5%、基础暴击伤害为 50%；敌人两者皆为 0% | 游戏资料 |
| 暴击区 | 暴击时伤害乘以 1 + 暴击伤害。多次命中的平均为 1 + 暴击率 × 暴击伤害 | 玩家实测[^1] |
| 防御区 | (600 + 6 × 攻击者等级) ÷ (目标防御力 + 600 + 6 × 攻击者等级) | 玩家实测[^1][^2] |
| 抗性区 | 抗性为 0% 至 60% 时为 1 − 抗性；超出此范围时曲线较平缓 | 玩家实测[^1][^2] |
| 独立乘区 | 各自独立相乘的效果：两个 10% 效果合计为 1.1 × 1.1 = 1.21，而非 1.2。「浸染」是其一；「最终伤害」是另一个，[早雾](/zh-cn/characters/sakiri/)的「浊燃」强化与[阿德勒](/zh-cn/characters/adler/)变轨技能消耗「业」的增伤都属于它，彼此相加。[^1]技能说明很少标明增伤属于「最终伤害」 | 玩家实测[^1][^2]；名称为游戏文字 |

## 敌人防御力

| 敌人 | 防御力 | 依据 |
| --- | --- | --- |
| 多数敌人 | 600 + 6 × 敌人等级（80 级为 1,080） | 游戏资料 |
| 「轨外之境」的敌人 | 540 + 6 × 敌人等级（90 级为 1,080） | 游戏资料 |
| 开放世界的空铠甲、「后街拳王」与「天台拳王」 | 约为同等级其他敌人的两倍 | 游戏资料 |

没有防御力降低或无视防御力时，攻击多数敌人的防御区等于 (100 + 攻击者等级) ÷ (200 + 攻击者等级 + 敌人等级)：

| 角色等级 | 敌人 60 级 | 敌人 70 级 | 敌人 80 级 | 敌人 90 级 |
| --- | --- | --- | --- | --- |
| 60 | 50.0% | 48.5% | 47.1% | 45.7% |
| 70 | 51.5% | 50.0% | 48.6% | 47.2% |
| 80 | 52.9% | 51.4% | 50.0% | 48.6% |

在「轨外之境」中，敌人视同低 10 级：80 级角色攻击 90 级敌人时，防御区让伤害剩下 50%。

敌人身上的防御力降低效果相加，再与攻击者的无视防御力相乘。20% 防御力降低与 30% 无视防御力叠加后，敌人剩余 0.8 × 0.7 = 56% 防御力。[^2]

## 弱点与抗性

以敌人的弱点属性攻击会造成更高伤害，是因为敌人对该属性的抗性较低。弱点没有另外的乘区：每种属性对七种倾陷条的伤害系数都是 1（游戏资料）。

| 敌人 | 对弱点属性的抗性 | 对其他属性的抗性 | 依据 |
| --- | --- | --- | --- |
| 开放世界有弱点的敌人 | 16% | 20% | 游戏资料 |
| 开放世界没有弱点的多数敌人 | 无弱点 | 20% | 游戏资料 |
| 开放世界的空铠甲 | 无弱点 | 28% | 游戏资料 |
| 「轨外之境」节理环线 | 0% | 20% | 游戏资料 |
| 「轨外之境」第二条起的特别路线 | 10% | 30% | 游戏资料 |

没有弱点的敌人对每种属性的抗性相同。心灵伤害抗性与非弱点属性的抗性相同。

敌人身上的抗性降低与攻击者的无视抗性相加，两者都从敌人的抗性中扣除。[^2][阿德勒](/zh-cn/characters/adler/)的 10% 抗性降低也会降低心灵伤害抗性。[^1]扣除后的抗性决定抗性区：

| 扣除后的抗性 | 抗性区 | 例子 | 依据 |
| --- | --- | --- | --- |
| 高于 60% | 1 ÷ (6.25 × 抗性 − 1.25) | 80%：0.267；100%：0.2 | 玩家实测[^1] |
| 0% 至 60% | 1 − 抗性 | 10%：0.9；16%：0.84；20%：0.8；30%：0.7；60%：0.4 | 玩家实测[^1][^2] |
| 低于 0% | 1 − 抗性 ÷ (1 − 抗性) | −10%：1.091；−20%：1.167；−50%：1.333 | 玩家实测[^1][^2] |

## 伤害类别

| 伤害 | 增伤区 | 暴击区 | 防御区与抗性区 | 依据 |
| --- | --- | --- | --- | --- |
| 技能命中 | 通用增伤、该次命中的属性增伤与技能类型增伤 | 依角色 | 防御区；对该属性的抗性 | 玩家实测[^1] |
| 追加攻击 | 与技能命中相同，另加追加攻击伤害加成 | 依角色 | 与技能命中相同 | 追加攻击加成为游戏文字；技能类型为游戏资料 |
| 「浊燃」以外的持续伤害 | 与技能命中相同，另加持续伤害加成 | 暴击率固定 50% | 与技能命中相同 | 玩家实测[^1]；持续伤害加成为游戏文字；暴击率为游戏资料 |
| [法帝娅](/zh-cn/characters/fadia/)极轨终结的心灵伤害 | 通用增伤与心灵伤害增强 | 依角色 | 无防御区；心灵伤害抗性 | 玩家实测[^3]；暴击区为游戏资料 |
| [异能环合](/zh-cn/systems/esper-cycles/)反应 | 无 | 仅「浊燃」，暴击率固定 50% | 「创生」、「浊燃」与技能命中相同；「黯星」无防御区，依心灵伤害抗性 | 玩家实测[^1][^3] |
| 倾陷伤害 | 仅倾陷伤害加成 | 无 | 防御区；对各角色自身属性的抗性 | 玩家实测[^1] |

- 每次命中都属于一种技能类型，追加攻击也是（游戏资料）。[娜娜莉](/zh-cn/characters/nanally/)召唤的「副手」所有命中都属于普通攻击，连副手的变轨技能与援护技招式也不例外，且不提供终结能量、环合值，也不扣除倾陷值。
- [灵可](/zh-cn/characters/linko/)的「同频合击」是援护技，伤害视为追加攻击伤害；不论由谁出手，都依灵可的面板与灵可的援护技等级计算（游戏文字）。
- 暴击率固定 50% 的持续伤害有：「浊燃」、[安魂曲](/zh-cn/characters/lacrimosa/)的「噩梦」、[阿德勒](/zh-cn/characters/adler/)变轨技能的持续伤害、[白藏](/zh-cn/characters/baicang/)极轨终结的持续伤害，以及[残虹](/zh-cn/characters/zankou/)的两种持续伤害（游戏资料）。提高暴击率对这些伤害没有收益，提高暴击伤害则有。
- [小吱](/zh-cn/characters/chiz/)的变轨技能依「金谷」数造成的额外伤害不可暴击，但「金谷市场」期间第一次「谷价结算」必定暴击（游戏文字）。这部分以每个「金谷」的伤害 × 「金谷」数取代倍率 × 对应属性，攻击力不会提高它。[^1]
- 安魂曲、阿德勒、白藏与残虹带有「持续伤害」角色标签。技能每秒造成伤害本身不代表它属于持续伤害：[^2][九原](/zh-cn/characters/jiuyuan/)的「致命玫约」就不是持续伤害。[^1]

## 计算实例

80 级的[娜娜莉](/zh-cn/characters/nanally/)装备 80 级的[预备备](/zh-cn/systems/arcs/)，在「轨外之境」的特别路线，以「柯林斯秘传技法」第一段（普通攻击 10 级）命中弱点为灵属性的 90 级桀桀熊。[^4]

| 步骤 | 计算 | 结果 |
| --- | --- | --- |
| 攻击力 | (636 + 570) × (1 + 32.5%) + 366 | 1,963.95 |
| 倍率 × 攻击力 | 59.2% × 1,963.95 | 1,162.66 |
| 增伤区 | 1 + 灵属性 47.5% + 通用 29% | 1.765 |
| 防御区 | 1,080 ÷ (1,080 + 1,080) | 0.5 |
| 抗性区 | 1 − 10% | 0.9 |
| 未暴击 | 1,162.66 × 1.765 × 0.5 × 0.9 | 923.44，显示为 923 |
| 暴击，暴击伤害 64.4% | 923.44 × 1.644 | 1,518.14，显示为 1,518 |
| 期望值，暴击率 69% | 923.44 × (1 + 69% × 64.4%) | 1,333.78 |

这次暴击在游戏中显示 1,518。下一次暴击时，「森林萤火之心」套装使暴击伤害提高 8%：923.44 × 1.724 = 1,592.01，游戏中显示 1,592。两者舍去小数后都与算式相符。[^4]

## 倾陷

敌人血条下方的白色条即为倾陷值，受到攻击时会被扣除。归零时敌人进入倾陷状态，暂时无法行动，并受到一次与全队角色相关的倾陷伤害（游戏文字）。倾陷状态本身不会提高敌人受到的其他伤害。[^1]部分敌人的倾陷状态有特殊效果：在委托「骤雪初霁」中，使[扫晴娘](/zh-cn/anomalies/rain-sweeping-maid/)进入倾陷状态后，其防御力会大幅降低（游戏文字）。

扣除的倾陷值 = 该次命中的倾陷值 × (1 + 攻击者的倾陷效率加成) × 敌人承受的倾陷效率。[^1][达芙蒂尔](/zh-cn/characters/daffodill/)的「同振」层数提高前者，[阿德勒](/zh-cn/characters/adler/)的「浊燃」强化提高后者，因此两者相乘。

| 来源 | 扣除的倾陷值 | 依据 |
| --- | --- | --- |
| 任何命中 | 每次命中有固定数值，与造成的伤害无关；娜娜莉「柯林斯秘传技法」第一段为 0.226 | 游戏资料 |
| 极限反击 | 多数角色合计 2.5 | 游戏资料 |
| 援护技 | 多数角色合计 2.5 | 游戏资料 |
| 属性符合敌人弱点的援护技 | 高于上列数值 | 游戏文字 |
| 「失谐」 | 倾陷值上限的 15%。敌人比角色高 1 至 5 级时减为一半，高出超过 5 级时减为五分之一；联机时再除以人数 | 玩家实测[^1] |

倾陷伤害会分别计算队伍中四名角色各自的份额后相加。每名角色的份额为：

倾陷伤害 = 等级基础值 × (1 + 倾陷强度 ÷ 300 + 倾陷伤害加成) × (倾陷值上限 ÷ 3) × 防御区 × 抗性区。

| 项目 | 数值 | 依据 |
| --- | --- | --- |
| 等级基础值 | 随角色等级成长：1 级为 91，80 级为 3,603 | 游戏资料 |
| 倾陷强度 | 只提高该角色自己的份额 | 游戏文字 |
| 倾陷强度 ÷ 300 | 与属性面板显示的提升幅度相符 | 玩家实测[^1] |
| 倾陷伤害加成 | 来自达芙蒂尔的技能，以及[残虹](/zh-cn/characters/zankou/)的觉醒「花开见血」（全队 300%），与倾陷强度 ÷ 300 相加 | 游戏文字；相加关系为玩家实测[^8] |
| 倾陷值上限 ÷ 3 | 采用敌人原本的上限：达芙蒂尔的「失谐」强化暂时降低上限，会让倾陷更早触发，但不会降低此项 | 玩家实测[^1] |
| 防御区、抗性区 | 与一般伤害相同，依各角色自己的等级与属性 | 玩家实测[^1] |

| 角色等级 | 1 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 等级基础值 | 91 | 114 | 140 | 257 | 462 | 854 | 1,440 | 2,384 | 3,603 |

后台角色也会计入，已阵亡的角色则不会。1 级的异能者·零与薄荷使 9 级的无画框（倾陷值上限 45、防御力 654、灵属性抗性 16%、其他抗性 20%）倾陷时：91 × 15 × 606 ÷ 1,260 × (0.8 + 0.84) = 1,076.66，游戏中显示 1,076。[^1]

## 终结能量

多数角色的极轨终结消耗 100 或 120 点终结能量（游戏资料）。[浔](/zh-cn/characters/hotori/)的极轨终结不需要终结能量，也没有冷却时间；[真红](/zh-cn/characters/shinku/)的极轨终结改为消耗「桀骜斗志」。

| 消耗 | 角色 |
| --- | --- |
| 100 | [明音凛](/zh-cn/characters/akane-rin/)、[黑羽](/zh-cn/characters/blackbird/)、[卡厄斯](/zh-cn/characters/chaos/)、[小吱](/zh-cn/characters/chiz/)、[埃德嘉](/zh-cn/characters/edgar/)、[曳尔沐](/zh-cn/characters/elyms/)、[异能者·零](/zh-cn/characters/zero/)、[Exe](/zh-cn/characters/exe/)、[哈索尔](/zh-cn/characters/hathor/)、[伊洛伊](/zh-cn/characters/iroi/)、[九原](/zh-cn/characters/jiuyuan/)、[灵可](/zh-cn/characters/linko/)、[薄荷](/zh-cn/characters/mint/)、[娜娜莉](/zh-cn/characters/nanally/)、[翳](/zh-cn/characters/skia/) |
| 120 | [阿德勒](/zh-cn/characters/adler/)、[海月](/zh-cn/characters/aurelia/)、[白藏](/zh-cn/characters/baicang/)、[达芙蒂尔](/zh-cn/characters/daffodill/)、[法帝娅](/zh-cn/characters/fadia/)、[哈尼娅](/zh-cn/characters/haniel/)、[安魂曲](/zh-cn/characters/lacrimosa/)、[早雾](/zh-cn/characters/sakiri/)、[残虹](/zh-cn/characters/zankou/) |

有消耗的角色中，光、灵、相属性角色消耗 100 点；咒、暗、魂属性角色消耗 120 点，唯独黑羽与 Exe 为 100 点。

命中获得的终结能量 = 该次命中的基础能量 × 充能效率 × 队伍分配。[^1]

| 项目 | 数值 | 依据 |
| --- | --- | --- |
| 基础能量 | 每次命中有固定数值，不随攻击力、伤害或暴击改变；娜娜莉「柯林斯秘传技法」第一段为 1.138 | 游戏资料 |
| 不提供能量的命中 | 包括极轨终结（[法帝娅](/zh-cn/characters/fadia/)「敌神者」状态的攻击与[曳尔沐](/zh-cn/characters/elyms/)的「追忆」除外）与异能环合伤害 | 游戏资料 |
| 队伍分配 | 攻击者 100%，其余每名队友各 60%，不论队伍人数多寡 | 60% 为游戏资料；玩家实测[^1] |
| 充能效率 | 依各角色自己的数值，只提高该角色获得的能量 | 玩家实测[^1][^3] |

来自「盈蓄」的能量给予当前驻场角色；[真红](/zh-cn/characters/shinku/)在队伍中时，后台角色也获得等量能量（游戏文字）。觉醒给予的能量归该觉醒指定的角色。两者都不受充能效率影响。[^1]

## 联机与粉爪大劫案

| 情境 | 规则 | 依据 |
| --- | --- | --- |
| 1、2、3 或 4 人联机 | 敌人生命值 ×1、×1.75、×2.5、×3.25；敌人攻击力 ×1、×1.2、×1.4、×1.6；倾陷值 ×1、×2、×3、×4 | 玩家实测[^1] |
| 粉爪大劫案 | 开启剧情平衡模式：每次命中造成 10,000 × 该次命中设置的系数，多数依攻击力计算的技能以 1 级倍率为系数，因此角色数值不会影响伤害；提升技能倍率的效果以及「覆纹」与「浸染」仍会生效 | 玩家实测[^1]；系数为游戏资料 |

## 极轨终结动画

极轨终结动画播放期间，敌人的行动、计时器、增益持续时间与技能冷却都会停止；队员已经打出的动作则照常打完，刚切到后台的角色也一样。[^5][^6][^7]

[^1]: [NGA 论坛玩家分析：伤害与异能环合机制（简体中文，2026-12-23 读取）](https://bbs.nga.cn/read.php?tid=46659382)
[^2]: [零号攻略组，伤害乘区解析影片，Bilibili（简体中文，2026-06-21）](https://www.bilibili.com/video/BV13ijt6gEF4/)
[^3]: [零号攻略组，环合结算机制影片，Bilibili（简体中文，2026-06-25）](https://www.bilibili.com/video/BV1E97868EJ7/)
[^4]: [Beware the Raddish，伤害计算解说影片，YouTube（英文，2026-07-21）](https://www.youtube.com/watch?v=B6TrwDEAlSs)
[^5]: [叫我棉被，娜娜莉攻略影片，Bilibili（简体中文，2026-04-23）](https://www.bilibili.com/video/BV1ybo8BPEpx/)
[^6]: [叫我棉被、零号攻略组，安魂曲攻略影片，Bilibili（简体中文，2026-05-28）](https://www.bilibili.com/video/BV1BNGS6KEXm/)
[^7]: [叫我棉被、零号攻略组，灵可攻略影片，Bilibili（简体中文，2026-09-03）](https://www.bilibili.com/video/BV19rtS6vEg7/)
[^8]: [叫我棉被、零号攻略组，残虹攻略影片，Bilibili（简体中文，2026-08-13）](https://www.bilibili.com/video/BV1ksg76LETE/)
