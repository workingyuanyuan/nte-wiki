---
title: 戰鬥數值
description: 《異環》如何計算傷害、暴擊、傾陷與終結能量。
aliases:
  - Combat formulas
  - 战斗数值
  - 戦闘の計算式
  - 전투 공식
appliesTo: 1.5 版，遊戲資料 1.5.4
lastVerified: 2026-12-23
caveat: 傾陷不會讓敵人承受更高傷害，而是使敵人暫時無法行動並觸發一次傾陷傷害，由全隊四名角色共同計算。
sources:
  - title: nanoka.cc 遊戲資料 1.5.4，角色檔案（英文：基礎暴擊、終結能量消耗、角色標籤）
    url: https://static.nanoka.cc/nte/1.5.4/en/character/1003.json
  - title: nanoka.cc 遊戲資料 1.5.4，角色檔案（中文）
    url: https://static.nanoka.cc/nte/1.5.4/zh/character/1003.json
  - title: nanoka.cc 遊戲資料 1.5.4，角色檔案（日文：基礎暴擊、終結能量消耗、角色標籤）
    url: https://static.nanoka.cc/nte/1.5.4/ja/character/1003.json
  - title: nanoka.cc 遊戲資料 1.5.4，角色檔案（韓文：基礎暴擊、終結能量消耗、角色標籤）
    url: https://static.nanoka.cc/nte/1.5.4/ko/character/1003.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（英文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（中文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（日文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（韓文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（英文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（中文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（日文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: nanoka.cc 遊戲資料 1.5.4，敵人檔案（韓文：各等級的防禦力與抗性，例：空鎧甲）
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
  - title: NTE_Assets，遊戲文字（Localization/en，commit c457cb6，遊戲版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/en/game.json
  - title: NTE_Assets，遊戲文字（Localization/zh-Hant，commit c457cb6，遊戲版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hant/game.json
  - title: NTE_Assets，遊戲文字（Localization/zh-Hans，commit c457cb6，遊戲版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hans/game.json
  - title: NTE_Assets，遊戲文字（Localization/ja，commit c457cb6，遊戲版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ja/game.json
  - title: NTE_Assets，遊戲文字（Localization/ko，commit c457cb6，遊戲版本 1.5.4）
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ko/game.json
  - title: NTE_Assets，遊戲資料表 DT_SkillDamageData（commit c457cb6，遊戲版本 1.5.4）：每次命中的基礎能量、環合值、傾陷值、固定暴擊率與技能類型
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillDamageData.json
  - title: NTE_Assets，遊戲資料表 DT_GameplayAbilityCostData（commit c457cb6，遊戲版本 1.5.4）：各極軌終結的消耗
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_GameplayAbilityCostData.json
  - title: NTE_Assets，遊戲資料表 DT_GlobalCommonData（commit c457cb6，遊戲版本 1.5.4）：傾陷傷害的等級基礎值
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/GlobalCharacterData/DT_GlobalCommonData.json
  - title: NTE_Assets，遊戲資料表 DT_SkillTeamChargeRelationData（commit c457cb6，遊戲版本 1.5.4）：其餘隊友獲得的終結能量比例
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillTeamChargeRelationData.json
  - title: NTE_Assets，遊戲資料表 DT_SkillRestrainUnbalData（commit c457cb6，遊戲版本 1.5.4）：各屬性的傷害與傾陷係數
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillRestrainUnbalData.json
  - title: NGA 論壇玩家分析：傷害與異能環合機制（簡體中文，2026-12-23 讀取）
    url: https://bbs.nga.cn/read.php?tid=46659382
  - title: 零號攻略組，傷害乘區解析影片，Bilibili（簡體中文，2026-06-21）
    url: https://www.bilibili.com/video/BV13ijt6gEF4/
  - title: 零號攻略組，環合結算機制影片，Bilibili（簡體中文，2026-06-25）
    url: https://www.bilibili.com/video/BV1E97868EJ7/
  - title: Beware the Raddish，傷害計算解說影片，YouTube（英文，2026-07-21）
    url: https://www.youtube.com/watch?v=B6TrwDEAlSs
  - title: 叫我棉被，娜娜莉攻略影片，Bilibili（簡體中文，2026-04-23）
    url: https://www.bilibili.com/video/BV1ybo8BPEpx/
  - title: 叫我棉被、零號攻略組，安魂曲攻略影片，Bilibili（簡體中文，2026-05-28）
    url: https://www.bilibili.com/video/BV1BNGS6KEXm/
  - title: 叫我棉被、零號攻略組，靈可攻略影片，Bilibili（簡體中文，2026-09-03）
    url: https://www.bilibili.com/video/BV19rtS6vEg7/
  - title: 叫我棉被、零號攻略組，殘虹攻略影片，Bilibili（簡體中文，2026-08-13）
    url: https://www.bilibili.com/video/BV1ksg76LETE/
---

## 傷害

傷害 = 倍率 × 對應屬性 × 增傷區 × 暴擊區 × 防禦區 × 抗性區 × 獨立乘區。

同一乘區內的加成相加，不同乘區之間相乘。畫面上的數字無條件捨去小數，計算時則保留小數，攻擊力也是如此。[^4]單次傷害預設上限為 9,999,999。[^1]

「遊戲文字」是遊戲內顯示的說明；「遊戲資料」是遊戲檔案中的數值；「玩家實測」是玩家由畫面上的數字推得的關係。

| 乘區 | 計算方式 | 依據 |
| --- | --- | --- |
| 倍率 | 多數技能依攻擊力計算；部分依生命值或防禦力計算，技能說明會註明 | 遊戲文字 |
| 對應屬性 | 攻擊力 = (角色基礎攻擊力 + 弧盤基礎攻擊力) × (1 + 攻擊力百分比) + 固定攻擊力。生命值與防禦力 = 角色基礎值 × (1 + 百分比加成) + 固定加成 | 玩家實測[^1] |
| 增傷區 | 1 + 所有適用的傷害加成（通用增傷、屬性增傷、技能類型增傷等）− 攻擊者造成傷害的降低 | 玩家實測[^1][^2] |
| 初始暴擊 | 每名角色基礎暴擊率為 5%、基礎暴擊傷害為 50%；敵人兩者皆為 0% | 遊戲資料 |
| 暴擊區 | 暴擊時傷害乘以 1 + 暴擊傷害。多次命中的平均為 1 + 暴擊率 × 暴擊傷害 | 玩家實測[^1] |
| 防禦區 | (600 + 6 × 攻擊者等級) ÷ (目標防禦力 + 600 + 6 × 攻擊者等級) | 玩家實測[^1][^2] |
| 抗性區 | 抗性為 0% 至 60% 時為 1 − 抗性；超出此範圍時曲線較平緩 | 玩家實測[^1][^2] |
| 獨立乘區 | 各自獨立相乘的效果：兩個 10% 效果合計為 1.1 × 1.1 = 1.21，而非 1.2。「浸染」是其一；「最終傷害」是另一個，[早霧](/zh-tw/characters/sakiri/)的「濁燃」強化與[阿德勒](/zh-tw/characters/adler/)變軌技能消耗「業」的增傷都屬於它，彼此相加。[^1]技能說明很少標明增傷屬於「最終傷害」 | 玩家實測[^1][^2]；名稱為遊戲文字 |

## 敵人防禦力

| 敵人 | 防禦力 | 依據 |
| --- | --- | --- |
| 多數敵人 | 600 + 6 × 敵人等級（80 級為 1,080） | 遊戲資料 |
| 「軌外之境」的敵人 | 540 + 6 × 敵人等級（90 級為 1,080） | 遊戲資料 |
| 開放世界的空鎧甲、「後街拳王」與「天台拳王」 | 約為同等級其他敵人的兩倍 | 遊戲資料 |

沒有防禦力降低或無視防禦力時，攻擊多數敵人的防禦區等於 (100 + 攻擊者等級) ÷ (200 + 攻擊者等級 + 敵人等級)：

| 角色等級 | 敵人 60 級 | 敵人 70 級 | 敵人 80 級 | 敵人 90 級 |
| --- | --- | --- | --- | --- |
| 60 | 50.0% | 48.5% | 47.1% | 45.7% |
| 70 | 51.5% | 50.0% | 48.6% | 47.2% |
| 80 | 52.9% | 51.4% | 50.0% | 48.6% |

在「軌外之境」中，敵人視同低 10 級：80 級角色攻擊 90 級敵人時，防禦區讓傷害剩下 50%。

敵人身上的防禦力降低效果相加，再與攻擊者的無視防禦力相乘。20% 防禦力降低與 30% 無視防禦力疊加後，敵人剩餘 0.8 × 0.7 = 56% 防禦力。[^2]

## 弱點與抗性

以敵人的弱點屬性攻擊會造成更高傷害，是因為敵人對該屬性的抗性較低。弱點沒有另外的乘區：每種屬性對七種傾陷條的傷害係數都是 1（遊戲資料）。

| 敵人 | 對弱點屬性的抗性 | 對其他屬性的抗性 | 依據 |
| --- | --- | --- | --- |
| 開放世界有弱點的敵人 | 16% | 20% | 遊戲資料 |
| 開放世界沒有弱點的多數敵人 | 無弱點 | 20% | 遊戲資料 |
| 開放世界的空鎧甲 | 無弱點 | 28% | 遊戲資料 |
| 「軌外之境」節理環線 | 0% | 20% | 遊戲資料 |
| 「軌外之境」第二條起的特別路線 | 10% | 30% | 遊戲資料 |

沒有弱點的敵人對每種屬性的抗性相同。心靈傷害抗性與非弱點屬性的抗性相同。

敵人身上的抗性降低與攻擊者的無視抗性相加，兩者都從敵人的抗性中扣除。[^2][阿德勒](/zh-tw/characters/adler/)的 10% 抗性降低也會降低心靈傷害抗性。[^1]扣除後的抗性決定抗性區：

| 扣除後的抗性 | 抗性區 | 例子 | 依據 |
| --- | --- | --- | --- |
| 高於 60% | 1 ÷ (6.25 × 抗性 − 1.25) | 80%：0.267；100%：0.2 | 玩家實測[^1] |
| 0% 至 60% | 1 − 抗性 | 10%：0.9；16%：0.84；20%：0.8；30%：0.7；60%：0.4 | 玩家實測[^1][^2] |
| 低於 0% | 1 − 抗性 ÷ (1 − 抗性) | −10%：1.091；−20%：1.167；−50%：1.333 | 玩家實測[^1][^2] |

## 傷害類別

| 傷害 | 增傷區 | 暴擊區 | 防禦區與抗性區 | 依據 |
| --- | --- | --- | --- | --- |
| 技能命中 | 通用增傷、該次命中的屬性增傷與技能類型增傷 | 依角色 | 防禦區；對該屬性的抗性 | 玩家實測[^1] |
| 追加攻擊 | 與技能命中相同，另加追加攻擊傷害加成 | 依角色 | 與技能命中相同 | 追加攻擊加成為遊戲文字；技能類型為遊戲資料 |
| 「濁燃」以外的持續傷害 | 與技能命中相同，另加持續傷害加成 | 暴擊率固定 50% | 與技能命中相同 | 玩家實測[^1]；持續傷害加成為遊戲文字；暴擊率為遊戲資料 |
| [法帝婭](/zh-tw/characters/fadia/)極軌終結的心靈傷害 | 通用增傷與心靈傷害增強 | 依角色 | 無防禦區；心靈傷害抗性 | 玩家實測[^3]；暴擊區為遊戲資料 |
| [異能環合](/zh-tw/systems/esper-cycles/)反應 | 無 | 僅「濁燃」，暴擊率固定 50% | 「創生」、「濁燃」與技能命中相同；「黯星」無防禦區，依心靈傷害抗性 | 玩家實測[^1][^3] |
| 傾陷傷害 | 僅傾陷傷害加成 | 無 | 防禦區；對各角色自身屬性的抗性 | 玩家實測[^1] |

- 每次命中都屬於一種技能類型，追加攻擊也是（遊戲資料）。[娜娜莉](/zh-tw/characters/nanally/)召喚的「副手」所有命中都屬於普通攻擊，連副手的變軌技能與援護技招式也不例外，且不提供終結能量、環合值，也不扣除傾陷值。
- [靈可](/zh-tw/characters/linko/)的「同頻合擊」是援護技，傷害視為追加攻擊傷害；不論由誰出手，都依靈可的面板與靈可的援護技等級計算（遊戲文字）。
- 暴擊率固定 50% 的持續傷害有：「濁燃」、[安魂曲](/zh-tw/characters/lacrimosa/)的「惡夢」、[阿德勒](/zh-tw/characters/adler/)變軌技能的持續傷害、[白藏](/zh-tw/characters/baicang/)極軌終結的持續傷害，以及[殘虹](/zh-tw/characters/zankou/)的兩種持續傷害（遊戲資料）。提高暴擊率對這些傷害沒有收益，提高暴擊傷害則有。
- [小吱](/zh-tw/characters/chiz/)的變軌技能依「金谷」數造成的額外傷害不可暴擊，但「金谷市場」期間第一次「谷價結算」必定暴擊（遊戲文字）。這部分以每個「金谷」的傷害 × 「金谷」數取代倍率 × 對應屬性，攻擊力不會提高它。[^1]
- 安魂曲、阿德勒、白藏與殘虹帶有「持續傷害」角色標籤。技能每秒造成傷害本身不代表它屬於持續傷害：[^2][九原](/zh-tw/characters/jiuyuan/)的「致命玫約」就不是持續傷害。[^1]

## 計算實例

80 級的[娜娜莉](/zh-tw/characters/nanally/)裝備 80 級的[預備備](/zh-tw/systems/arcs/)，在「軌外之境」的特別路線，以「柯林斯秘傳技法」第一段（普通攻擊 10 級）命中弱點為靈屬性的 90 級桀桀熊。[^4]

| 步驟 | 計算 | 結果 |
| --- | --- | --- |
| 攻擊力 | (636 + 570) × (1 + 32.5%) + 366 | 1,963.95 |
| 倍率 × 攻擊力 | 59.2% × 1,963.95 | 1,162.66 |
| 增傷區 | 1 + 靈屬性 47.5% + 通用 29% | 1.765 |
| 防禦區 | 1,080 ÷ (1,080 + 1,080) | 0.5 |
| 抗性區 | 1 − 10% | 0.9 |
| 未暴擊 | 1,162.66 × 1.765 × 0.5 × 0.9 | 923.44，顯示為 923 |
| 暴擊，暴擊傷害 64.4% | 923.44 × 1.644 | 1,518.14，顯示為 1,518 |
| 期望值，暴擊率 69% | 923.44 × (1 + 69% × 64.4%) | 1,333.78 |

這次暴擊在遊戲中顯示 1,518。下一次暴擊時，「森林螢火之心」套裝使暴擊傷害提高 8%：923.44 × 1.724 = 1,592.01，遊戲中顯示 1,592。兩者捨去小數後都與算式相符。[^4]

## 傾陷

敵人血條下方的白色條即為傾陷值，受到攻擊時會被扣除。歸零時敵人進入傾陷狀態，暫時無法行動，並受到一次與全隊角色相關的傾陷傷害（遊戲文字）。傾陷狀態本身不會提高敵人受到的其他傷害。[^1]部分敵人的傾陷狀態有特殊效果：在委託「驟雪初霽」中，使[掃晴娘](/zh-tw/anomalies/rain-sweeping-maid/)進入傾陷狀態後，其防禦力會大幅降低（遊戲文字）。

扣除的傾陷值 = 該次命中的傾陷值 × (1 + 攻擊者的傾陷效率加成) × 敵人承受的傾陷效率。[^1][達芙蒂爾](/zh-tw/characters/daffodill/)的「同振」層數提高前者，[阿德勒](/zh-tw/characters/adler/)的「濁燃」強化提高後者，因此兩者相乘。

| 來源 | 扣除的傾陷值 | 依據 |
| --- | --- | --- |
| 任何命中 | 每次命中有固定數值，與造成的傷害無關；娜娜莉「柯林斯秘傳技法」第一段為 0.226 | 遊戲資料 |
| 極限反擊 | 多數角色合計 2.5 | 遊戲資料 |
| 援護技 | 多數角色合計 2.5 | 遊戲資料 |
| 屬性符合敵人弱點的援護技 | 高於上列數值 | 遊戲文字 |
| 「失諧」 | 傾陷值上限的 15%。敵人比角色高 1 至 5 級時減為一半，高出超過 5 級時減為五分之一；連線時再除以人數 | 玩家實測[^1] |

傾陷傷害會分別計算隊伍中四名角色各自的份額後相加。每名角色的份額為：

傾陷傷害 = 等級基礎值 × (1 + 傾陷強度 ÷ 300 + 傾陷傷害加成) × (傾陷值上限 ÷ 3) × 防禦區 × 抗性區。

| 項目 | 數值 | 依據 |
| --- | --- | --- |
| 等級基礎值 | 隨角色等級成長：1 級為 91，80 級為 3,603 | 遊戲資料 |
| 傾陷強度 | 只提高該角色自己的份額 | 遊戲文字 |
| 傾陷強度 ÷ 300 | 與屬性面板顯示的提升幅度相符 | 玩家實測[^1] |
| 傾陷傷害加成 | 來自達芙蒂爾的技能，以及[殘虹](/zh-tw/characters/zankou/)的覺醒「花開見血」（全隊 300%），與傾陷強度 ÷ 300 相加 | 遊戲文字；相加關係為玩家實測[^8] |
| 傾陷值上限 ÷ 3 | 採用敵人原本的上限：達芙蒂爾的「失諧」強化暫時降低上限，會讓傾陷更早觸發，但不會降低此項 | 玩家實測[^1] |
| 防禦區、抗性區 | 與一般傷害相同，依各角色自己的等級與屬性 | 玩家實測[^1] |

| 角色等級 | 1 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 等級基礎值 | 91 | 114 | 140 | 257 | 462 | 854 | 1,440 | 2,384 | 3,603 |

後台角色也會計入，已陣亡的角色則不會。1 級的異能者·零與薄荷使 9 級的無畫框（傾陷值上限 45、防禦力 654、靈屬性抗性 16%、其他抗性 20%）傾陷時：91 × 15 × 606 ÷ 1,260 × (0.8 + 0.84) = 1,076.66，遊戲中顯示 1,076。[^1]

## 終結能量

多數角色的極軌終結消耗 100 或 120 點終結能量（遊戲資料）。[潯](/zh-tw/characters/hotori/)的極軌終結不需要終結能量，也沒有冷卻時間；[真紅](/zh-tw/characters/shinku/)的極軌終結改為消耗「桀驁鬥志」。

| 消耗 | 角色 |
| --- | --- |
| 100 | [明音凜](/zh-tw/characters/akane-rin/)、[黑羽](/zh-tw/characters/blackbird/)、[卡厄斯](/zh-tw/characters/chaos/)、[小吱](/zh-tw/characters/chiz/)、[埃德嘉](/zh-tw/characters/edgar/)、[曳爾沐](/zh-tw/characters/elyms/)、[異能者·零](/zh-tw/characters/zero/)、[Exe](/zh-tw/characters/exe/)、[哈索爾](/zh-tw/characters/hathor/)、[伊洛伊](/zh-tw/characters/iroi/)、[九原](/zh-tw/characters/jiuyuan/)、[靈可](/zh-tw/characters/linko/)、[薄荷](/zh-tw/characters/mint/)、[娜娜莉](/zh-tw/characters/nanally/)、[翳](/zh-tw/characters/skia/) |
| 120 | [阿德勒](/zh-tw/characters/adler/)、[海月](/zh-tw/characters/aurelia/)、[白藏](/zh-tw/characters/baicang/)、[達芙蒂爾](/zh-tw/characters/daffodill/)、[法帝婭](/zh-tw/characters/fadia/)、[哈尼婭](/zh-tw/characters/haniel/)、[安魂曲](/zh-tw/characters/lacrimosa/)、[早霧](/zh-tw/characters/sakiri/)、[殘虹](/zh-tw/characters/zankou/) |

有消耗的角色中，光、靈、相屬性角色消耗 100 點；咒、暗、魂屬性角色消耗 120 點，唯獨黑羽與 Exe 為 100 點。

命中獲得的終結能量 = 該次命中的基礎能量 × 充能效率 × 隊伍分配。[^1]

| 項目 | 數值 | 依據 |
| --- | --- | --- |
| 基礎能量 | 每次命中有固定數值，不隨攻擊力、傷害或暴擊改變；娜娜莉「柯林斯秘傳技法」第一段為 1.138 | 遊戲資料 |
| 不提供能量的命中 | 包括極軌終結（[法帝婭](/zh-tw/characters/fadia/)「敵神者」狀態的攻擊與[曳爾沐](/zh-tw/characters/elyms/)的「追憶」除外）與異能環合傷害 | 遊戲資料 |
| 隊伍分配 | 攻擊者 100%，其餘每名隊友各 60%，不論隊伍人數多寡 | 60% 為遊戲資料；玩家實測[^1] |
| 充能效率 | 依各角色自己的數值，只提高該角色獲得的能量 | 玩家實測[^1][^3] |

來自「盈蓄」的能量給予當前駐場角色；[真紅](/zh-tw/characters/shinku/)在隊伍中時，後台角色也獲得等量能量（遊戲文字）。覺醒給予的能量歸該覺醒指定的角色。兩者都不受充能效率影響。[^1]

## 連線與粉爪大劫案

| 情境 | 規則 | 依據 |
| --- | --- | --- |
| 1、2、3 或 4 人連線 | 敵人生命值 ×1、×1.75、×2.5、×3.25；敵人攻擊力 ×1、×1.2、×1.4、×1.6；傾陷值 ×1、×2、×3、×4 | 玩家實測[^1] |
| 粉爪大劫案 | 開啟劇情平衡模式：每次命中造成 10,000 × 該次命中設定的係數，多數依攻擊力計算的技能以 1 級倍率為係數，因此角色數值不會影響傷害；提升技能倍率的效果以及「覆紋」與「浸染」仍會生效 | 玩家實測[^1]；係數為遊戲資料 |

## 極軌終結動畫

極軌終結動畫播放期間，敵人的行動、計時器、增益持續時間與技能冷卻都會停止；隊員已經打出的動作則照常打完，剛切到後台的角色也一樣。[^5][^6][^7]

[^1]: [NGA 論壇玩家分析：傷害與異能環合機制（簡體中文，2026-12-23 讀取）](https://bbs.nga.cn/read.php?tid=46659382)
[^2]: [零號攻略組，傷害乘區解析影片，Bilibili（簡體中文，2026-06-21）](https://www.bilibili.com/video/BV13ijt6gEF4/)
[^3]: [零號攻略組，環合結算機制影片，Bilibili（簡體中文，2026-06-25）](https://www.bilibili.com/video/BV1E97868EJ7/)
[^4]: [Beware the Raddish，傷害計算解說影片，YouTube（英文，2026-07-21）](https://www.youtube.com/watch?v=B6TrwDEAlSs)
[^5]: [叫我棉被，娜娜莉攻略影片，Bilibili（簡體中文，2026-04-23）](https://www.bilibili.com/video/BV1ybo8BPEpx/)
[^6]: [叫我棉被、零號攻略組，安魂曲攻略影片，Bilibili（簡體中文，2026-05-28）](https://www.bilibili.com/video/BV1BNGS6KEXm/)
[^7]: [叫我棉被、零號攻略組，靈可攻略影片，Bilibili（簡體中文，2026-09-03）](https://www.bilibili.com/video/BV19rtS6vEg7/)
[^8]: [叫我棉被、零號攻略組，殘虹攻略影片，Bilibili（簡體中文，2026-08-13）](https://www.bilibili.com/video/BV1ksg76LETE/)
