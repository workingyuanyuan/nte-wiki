---
title: 전투 공식
description: 이환에서 피해, 치명타, 붕괴, 울트에너지가 계산되는 방식이다.
aliases:
  - Combat formulas
  - 戰鬥數值
  - 战斗数值
  - 戦闘の計算式
appliesTo: 1.5 버전, 게임 데이터 1.5.4
lastVerified: 2026-12-23
caveat: 붕괴는 적이 받는 피해를 늘리지 않는다. 적을 잠시 멈추게 하고 붕괴 피해를 1회 주며, 이 피해는 파티원 4명 모두를 기준으로 계산된다.
sources:
  - title: nanoka.cc 게임 데이터 1.5.4, 영어 캐릭터 파일(기본 치명, 울트에너지 소모량, 역할 태그)
    url: https://static.nanoka.cc/nte/1.5.4/en/character/1003.json
  - title: nanoka.cc 게임 데이터 1.5.4, 중국어 캐릭터 파일
    url: https://static.nanoka.cc/nte/1.5.4/zh/character/1003.json
  - title: nanoka.cc 게임 데이터 1.5.4, 일본어 캐릭터 파일(기본 치명, 울트에너지 소모량, 역할 태그)
    url: https://static.nanoka.cc/nte/1.5.4/ja/character/1003.json
  - title: nanoka.cc 게임 데이터 1.5.4, 한국어 캐릭터 파일(기본 치명, 울트에너지 소모량, 역할 태그)
    url: https://static.nanoka.cc/nte/1.5.4/ko/character/1003.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 영어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 중국어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 일본어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 한국어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 영어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/en/monster/mon_020_BP.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 중국어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/zh/monster/mon_020_BP.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 일본어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/ja/monster/mon_020_BP.json
  - title: 'nanoka.cc 게임 데이터 1.5.4, 한국어 적 파일(레벨별 방어력과 저항, 예: 텅 빈 갑옷)'
    url: https://static.nanoka.cc/nte/1.5.4/ko/monster/mon_020_BP.json
  - title: NTE_Assets, 게임 텍스트(Localization/en, 커밋 c457cb6, 게임 버전 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/en/game.json
  - title: NTE_Assets, 게임 텍스트(Localization/zh-Hant, 커밋 c457cb6, 게임 버전 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hant/game.json
  - title: NTE_Assets, 게임 텍스트(Localization/zh-Hans, 커밋 c457cb6, 게임 버전 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/zh-Hans/game.json
  - title: NTE_Assets, 게임 텍스트(Localization/ja, 커밋 c457cb6, 게임 버전 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ja/game.json
  - title: NTE_Assets, 게임 텍스트(Localization/ko, 커밋 c457cb6, 게임 버전 1.5.4)
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/Localization/ko/game.json
  - title: 'NTE_Assets, 게임 데이터 표 DT_SkillDamageData(커밋 c457cb6, 게임 버전 1.5.4): 명중별 기본 에너지, 사이클 수치, 붕괴 값, 고정 치명 확률, 스킬 유형'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillDamageData.json
  - title: 'NTE_Assets, 게임 데이터 표 DT_GameplayAbilityCostData(커밋 c457cb6, 게임 버전 1.5.4): 울티메이트별 소모량'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_GameplayAbilityCostData.json
  - title: 'NTE_Assets, 게임 데이터 표 DT_GlobalCommonData(커밋 c457cb6, 게임 버전 1.5.4): 붕괴 피해의 레벨 기본값'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/GlobalCharacterData/DT_GlobalCommonData.json
  - title: 'NTE_Assets, 게임 데이터 표 DT_SkillTeamChargeRelationData(커밋 c457cb6, 게임 버전 1.5.4): 다른 파티원이 얻는 울트에너지 비율'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillTeamChargeRelationData.json
  - title: 'NTE_Assets, 게임 데이터 표 DT_SkillRestrainUnbalData(커밋 c457cb6, 게임 버전 1.5.4): 속성별 피해·붕괴 계수'
    url: https://github.com/Waifus-Grace/NTE_Assets/blob/c457cb6a549e5034fa2d8b7a808e8e6b49e8d00e/DataTable/Skill/DT_SkillRestrainUnbalData.json
  - title: NGA 포럼, 피해와 에스퍼 사이클 메커니즘에 관한 플레이어 분석, 간체 중국어(2026-12-23 열람)
    url: https://bbs.nga.cn/read.php?tid=46659382
  - title: 零号攻略组, 피해 배율 해설 영상, Bilibili, 간체 중국어(2026-06-21)
    url: https://www.bilibili.com/video/BV13ijt6gEF4/
  - title: 零号攻略组, 사이클 정산 방식 해설 영상, Bilibili, 간체 중국어(2026-06-25)
    url: https://www.bilibili.com/video/BV1E97868EJ7/
  - title: Beware the Raddish, 피해 계산 해설 영상, YouTube, 영어(2026-07-21)
    url: https://www.youtube.com/watch?v=B6TrwDEAlSs
  - title: 叫我棉被, 나나리 공략 영상, Bilibili, 중국어 간체(2026-04-23)
    url: https://www.bilibili.com/video/BV1ybo8BPEpx/
  - title: 叫我棉被·零号攻略组, 라크리모사 공략 영상, Bilibili, 중국어 간체(2026-05-28)
    url: https://www.bilibili.com/video/BV1BNGS6KEXm/
  - title: 叫我棉被·零号攻略组, 링코 공략 영상, Bilibili, 중국어 간체(2026-09-03)
    url: https://www.bilibili.com/video/BV19rtS6vEg7/
---

## 피해

피해 = 스킬 배율 × 기준 스탯 × 피해 보너스 × 치명 × 방어 × 저항 × 독립 배율.

한 배율 안의 보너스끼리는 더하고, 서로 다른 배율끼리는 곱한다. 화면의 숫자는 소수점 아래를 버리지만, 계산에서는 공격력을 포함해 소수가 유지된다.[^4] 피해 1회의 기본 상한은 9,999,999이다.[^1]

「게임 텍스트」는 게임에 표시되는 설명, 「게임 데이터」는 게임 파일 속 값, 「플레이어 실측」은 플레이어가 화면의 숫자에서 알아낸 관계다.

| 배율 | 작동 방식 | 근거 |
| --- | --- | --- |
| 스킬 배율 | 대부분의 스킬은 공격력에 비례하며, 일부는 HP나 방어력에 비례하고 스킬 설명에 그렇게 적혀 있다 | 게임 텍스트 |
| 기준 스탯 | 공격력 = (캐릭터 기본 공격력 + 아크 기본 공격력) × (1 + 공격력%) + 고정 공격력. HP와 방어력 = 캐릭터 기본값 × (1 + % 보너스) + 고정 보너스 | 플레이어 실측[^1] |
| 피해 보너스 | 1 + 적용되는 모든 피해 보너스(통용, 속성, 스킬 유형 등) − 공격자가 주는 피해의 감소 | 플레이어 실측[^1][^2] |
| 치명 초기값 | 모든 캐릭터는 치명 확률 5%, 치명 피해 50%에서 시작한다. 적은 둘 다 0%다 | 게임 데이터 |
| 치명 | 치명타는 피해에 1 + 치명 피해를 곱한다. 여러 번 명중했을 때의 평균은 1 + 치명 확률 × 치명 피해다 | 플레이어 실측[^1] |
| 방어 | (600 + 6 × 공격자 레벨) ÷ (목표 방어력 + 600 + 6 × 공격자 레벨) | 플레이어 실측[^1][^2] |
| 저항 | 저항이 0%에서 60%일 때 1 − 저항. 이 범위를 벗어나면 곡선이 더 완만해진다 | 플레이어 실측[^1][^2] |
| 독립 | 그 자체로 곱해지는 효과: 10% 효과 2개는 1.2가 아니라 1.1 × 1.1 = 1.21이 된다. 「스테인」, [사키리](/ko/characters/sakiri/)의 「스코치」 강화, [아들러](/ko/characters/adler/)의 바이레일 스킬이 「업」 소모로 얻는 피해 증가가 여기에 속한다. 스킬 설명에 표시되는 경우는 드물며, 표시될 때는 「최종 피해」로 적힌다 | 플레이어 실측[^1][^2] |

## 적 방어력

| 적 | 방어력 | 근거 |
| --- | --- | --- |
| 대부분의 적 | 600 + 6 × 레벨(80레벨에서 1,080) | 게임 데이터 |
| 「궤도 너머」의 적 | 540 + 6 × 레벨(90레벨에서 1,080) | 게임 데이터 |
| 오픈 월드의 텅 빈 갑옷, 「뒷골목 복서」, 「루프탑 복서」 | 같은 레벨의 다른 적의 약 2배 | 게임 데이터 |

방어력 감소나 방어 무시가 없으면 대부분의 적에 대한 방어 배율은 (100 + 공격자 레벨) ÷ (200 + 공격자 레벨 + 적 레벨)이 된다.

| 캐릭터 레벨 | 적 60레벨 | 적 70레벨 | 적 80레벨 | 적 90레벨 |
| --- | --- | --- | --- | --- |
| 60 | 50.0% | 48.5% | 47.1% | 45.7% |
| 70 | 51.5% | 50.0% | 48.6% | 47.2% |
| 80 | 52.9% | 51.4% | 50.0% | 48.6% |

「궤도 너머」의 적은 10레벨 낮은 적으로 계산된다. 80레벨 캐릭터가 90레벨 적을 때리면 피해의 50%가 남는다.

적에게 건 방어력 감소끼리는 더하고, 공격자의 방어 무시는 그것과 곱한다. 방어력 감소 20%와 방어 무시 30%가 있으면 적 방어력의 0.8 × 0.7 = 56%가 남는다.[^2]

## 약점과 저항

적의 약점 속성으로 공격하면 피해가 커지는 것은 그 속성에 대한 저항이 낮기 때문이다. 약점만의 배율은 따로 없다. 모든 속성은 7종의 붕괴 게이지에 대한 피해 계수가 똑같이 1이다(게임 데이터).

| 적 | 약점 속성 저항 | 다른 속성 저항 | 근거 |
| --- | --- | --- | --- |
| 오픈 월드에서 약점이 있는 적 | 16% | 20% | 게임 데이터 |
| 오픈 월드에서 약점이 없는 대부분의 적 | 약점 없음 | 20% | 게임 데이터 |
| 오픈 월드의 텅 빈 갑옷 | 약점 없음 | 28% | 게임 데이터 |
| 「궤도 너머」 균열의 고리 | 0% | 20% | 게임 데이터 |
| 「궤도 너머」 두 번째 이후의 Special Route | 10% | 30% | 게임 데이터 |

약점이 없는 적은 모든 속성에 대한 저항이 같다. 정신 피해 저항은 약점이 아닌 속성의 저항과 같다.

적에게 건 저항 감소와 공격자의 저항 무시는 더해지며, 둘 다 적의 저항에서 뺀다.[^2] [아들러](/ko/characters/adler/)의 저항 감소 10%는 정신 피해 저항도 낮춘다.[^1] 뺀 뒤의 저항이 배율을 정한다.

| 뺀 뒤의 저항 | 배율 | 예 | 근거 |
| --- | --- | --- | --- |
| 60% 초과 | 1 ÷ (6.25 × 저항 − 1.25) | 80%: 0.267; 100%: 0.2 | 플레이어 실측[^1] |
| 0%~60% | 1 − 저항 | 10%: 0.9; 16%: 0.84; 20%: 0.8; 30%: 0.7; 60%: 0.4 | 플레이어 실측[^1][^2] |
| 0% 미만 | 1 − 저항 ÷ (1 − 저항) | −10%: 1.091; −20%: 1.167; −50%: 1.333 | 플레이어 실측[^1][^2] |

## 피해 유형

| 피해 | 피해 보너스 | 치명 | 방어와 저항 | 근거 |
| --- | --- | --- | --- | --- |
| 스킬 명중 | 통용, 명중의 속성, 스킬 유형 | 캐릭터 자신의 값 | 방어; 그 속성의 저항 | 플레이어 실측[^1] |
| 추가 공격 | 스킬 명중과 같고, 추가 공격 피해 보너스가 더해진다 | 캐릭터 자신의 값 | 스킬 명중과 같음 | 추가 공격 보너스는 게임 텍스트; 스킬 유형은 게임 데이터 |
| 「스코치」 이외의 지속 피해 | 스킬 명중과 같고, 지속 피해 보너스가 더해진다 | 치명 확률 50% 고정 | 스킬 명중과 같음 | 플레이어 실측[^1]; 지속 피해 보너스는 게임 텍스트; 치명 확률은 게임 데이터 |
| [파디아](/ko/characters/fadia/) 울티메이트의 정신 피해 | 통용과 정신 피해 | 캐릭터 자신의 값 | 방어 없음; 정신 피해 저항 | 플레이어 실측[^3]; 치명은 게임 데이터 |
| [에스퍼 사이클](/ko/systems/esper-cycles/) 반응 | 없음 | 「스코치」만, 치명 확률 50% 고정 | 「블라썸」과 「스코치」는 스킬 명중과 같음; 「노바」는 방어 없음, 정신 피해 저항 | 플레이어 실측[^1][^3] |
| 붕괴 피해 | 붕괴 피해 보너스만 | 없음 | 방어; 각 캐릭터 속성의 저항 | 플레이어 실측[^1] |

- 추가 공격을 포함한 모든 명중은 스킬 유형 하나에 속한다(게임 데이터). [나나리](/ko/characters/nanally/)가 소환하는 「이인자」의 명중은 바이레일 스킬과 서포트 스킬 동작까지 모두 일반 공격에 속하며, 울트에너지와 사이클 수치를 주지 않고 붕괴 수치도 깎지 않는다.
- [링코](/ko/characters/linko/)의 「동기화 협공」은 서포트 스킬이며, 그 피해는 추가 공격 피해로 간주된다. 누가 공격하든 링코의 스탯과 링코의 서포트 스킬 레벨로 계산된다(게임 텍스트).
- 치명 확률이 50%로 고정된 지속 피해는 「스코치」, [라크리모사](/ko/characters/lacrimosa/)의 「악몽」, [아들러](/ko/characters/adler/) 바이레일 스킬의 지속 피해, [백장](/ko/characters/baicang/) 울티메이트의 지속 피해, [잔홍](/ko/characters/zankou/)의 지속 피해 2종이다(게임 데이터). 치명 확률을 올려도 효과가 없지만 치명 피해는 효과가 있다.
- [치즈](/ko/characters/chiz/)의 바이레일 스킬이 「황금 곡식」 수에 따라 주는 추가 피해는 치명타가 발생하지 않는다(게임 텍스트).
- 라크리모사, 아들러, 백장, 잔홍은 역할 태그 「지속 피해형」을 가진다. 매초 피해를 주는 스킬이라고 해서 그것만으로 지속 피해가 되지는 않는다.[^2] [구원](/ko/characters/jiuyuan/)의 「위험한 장미의 약속」은 지속 피해가 아니다.[^1]

## 계산 예

80레벨 [준비, 준비](/ko/systems/arcs/)를 장착한 80레벨 [나나리](/ko/characters/nanally/)가 「궤도 너머」의 Special Route에서 령속성이 약점인 90레벨 폭군베어에게 「콜린스 가문 비전 기술」 1단(일반 공격 10레벨)을 명중시킨다.[^4]

| 단계 | 계산 | 결과 |
| --- | --- | --- |
| 공격력 | (636 + 570) × (1 + 32.5%) + 366 | 1,963.95 |
| 스킬 배율 × 공격력 | 59.2% × 1,963.95 | 1,162.66 |
| 피해 보너스 | 1 + 령속성 47.5% + 통용 29% | 1.765 |
| 방어 | 1,080 ÷ (1,080 + 1,080) | 0.5 |
| 저항 | 1 − 10% | 0.9 |
| 치명타가 아닌 명중 | 1,162.66 × 1.765 × 0.5 × 0.9 | 923.44, 표시는 923 |
| 치명타, 치명 피해 64.4% | 923.44 × 1.644 | 1,518.14, 표시는 1,518 |
| 기댓값, 치명 확률 69% | 923.44 × (1 + 69% × 64.4%) | 1,333.78 |

이 치명타는 게임에서 1,518로 표시되었다. 다음 치명타는 「숲속 반딧불의 마음」 세트로 치명 피해가 8% 늘어 923.44 × 1.724 = 1,592.01이고, 게임 표시는 1,592였다. 둘 다 소수점 아래를 버리면 일치한다.[^4]

## 붕괴

적 HP 아래의 흰색 막대가 붕괴 수치이며, 공격을 받으면 줄어든다. 0이 되면 적은 붕괴 상태에 빠져 한동안 행동하지 못하고, 파티 전체를 기준으로 한 붕괴 피해를 1회 받는다(게임 텍스트). 붕괴 상태 자체는 적이 받는 다른 피해를 늘리지 않는다.[^1] 일부 적은 붕괴 상태에서 특수 효과가 있다. 의뢰 「소낙눈 뒤 첫 맑음」에서 [맑음 인형](/ko/anomalies/rain-sweeping-maid/)을 붕괴 상태에 빠뜨리면 방어력이 크게 낮아진다(게임 텍스트).

깎이는 붕괴 수치 = 명중의 붕괴 값 × (1 + 공격자의 붕괴 효율) × 적이 받는 붕괴 효율.[^1] [다포딜](/ko/characters/daffodill/)의 공명 중첩은 앞의 것을, [아들러](/ko/characters/adler/)의 「스코치」 강화는 뒤의 것을 올리므로 둘은 곱해진다.

| 출처 | 깎이는 붕괴 수치 | 근거 |
| --- | --- | --- |
| 모든 명중 | 주는 피해와 관계없이 명중마다 고정된 값. 나나리의 「콜린스 가문 비전 기술」 1단은 0.226 | 게임 데이터 |
| 극한 반격 | 대부분의 캐릭터에서 합계 2.5 | 게임 데이터 |
| 서포트 스킬 | 대부분의 캐릭터에서 합계 2.5 | 게임 데이터 |
| 적의 약점 속성과 일치하는 서포트 스킬 | 위의 값보다 많음 | 게임 텍스트 |
| 「디스코드」 | 붕괴 수치 상한의 15%. 적이 캐릭터보다 1~5레벨 높으면 절반, 5레벨 넘게 높으면 5분의 1이 된다. 협동 플레이에서는 다시 인원수로 나눈다 | 플레이어 실측[^1] |

붕괴 피해는 파티원 4명 각각에 대해 계산한 뒤 더한다. 파티원 1명의 몫은 다음과 같다.

붕괴 피해 = 레벨 기본값 × (1 + 붕괴 강도 ÷ 300 + 붕괴 피해 보너스) × (붕괴 수치 상한 ÷ 3) × 방어 × 저항.

| 항 | 값 | 근거 |
| --- | --- | --- |
| 레벨 기본값 | 캐릭터 레벨에 따라 커진다: 1레벨에서 91, 80레벨에서 3,603 | 게임 데이터 |
| 붕괴 강도 | 그 캐릭터 자신의 몫만 늘린다 | 게임 텍스트 |
| 붕괴 강도 ÷ 300 | 스탯 화면에 표시되는 증가량과 맞는다 | 플레이어 실측[^1] |
| 붕괴 피해 보너스 | 다포딜의 스킬과 [잔홍](/ko/characters/zankou/)의 각성 「꽃과 피」(파티 전체 300%)에서 나온다 | 게임 텍스트 |
| 붕괴 수치 상한 ÷ 3 | 적의 원래 상한을 쓴다. 다포딜의 「디스코드」 강화는 상한을 일시적으로 낮춰 붕괴를 앞당기지만, 이 항은 낮아지지 않는다 | 플레이어 실측[^1] |
| 방어, 저항 | 일반 피해와 같으며, 각 캐릭터 자신의 레벨과 속성을 쓴다 | 플레이어 실측[^1] |

| 캐릭터 레벨 | 1 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 레벨 기본값 | 91 | 114 | 140 | 257 | 462 | 854 | 1,440 | 2,384 | 3,603 |

필드 밖 캐릭터도 기여하며, 쓰러진 캐릭터는 기여하지 않는다. 1레벨 이능력자·제로와 민트가 9레벨 그림 없는 액자(붕괴 수치 상한 45, 방어력 654, 령속성 저항 16%, 다른 저항 20%)를 붕괴시키면 91 × 15 × 606 ÷ 1,260 × (0.8 + 0.84) = 1,076.66이고, 게임 표시는 1,076이었다.[^1]

## 울트에너지

대부분의 울티메이트는 울트에너지 100 또는 120을 소모한다(게임 데이터). [호토리](/ko/characters/hotori/)의 울티메이트는 울트에너지가 필요 없고 쿨타임도 없으며, [신쿠](/ko/characters/shinku/)의 울티메이트는 대신 「야성의 투지」를 소모한다.

| 소모량 | 캐릭터 |
| --- | --- |
| 100 | [아카네 린](/ko/characters/akane-rin/), [레이븐](/ko/characters/blackbird/), [카오스](/ko/characters/chaos/), [치즈](/ko/characters/chiz/), [에드가](/ko/characters/edgar/), [엘림](/ko/characters/elyms/), [이능력자·제로](/ko/characters/zero/), [Exe](/ko/characters/exe/), [하토르](/ko/characters/hathor/), [일로이](/ko/characters/iroi/), [구원](/ko/characters/jiuyuan/), [링코](/ko/characters/linko/), [민트](/ko/characters/mint/), [나나리](/ko/characters/nanally/), [스키아](/ko/characters/skia/) |
| 120 | [아들러](/ko/characters/adler/), [우미츠키](/ko/characters/aurelia/), [백장](/ko/characters/baicang/), [다포딜](/ko/characters/daffodill/), [파디아](/ko/characters/fadia/), [하니엘](/ko/characters/haniel/), [라크리모사](/ko/characters/lacrimosa/), [사키리](/ko/characters/sakiri/), [잔홍](/ko/characters/zankou/) |

소모량이 있는 캐릭터 중 빛속성, 령속성, 상속성 캐릭터는 100을, 주속성, 암속성, 혼속성 캐릭터는 120을 소모하며, 예외로 레이븐과 Exe는 100이다.

명중으로 얻는 울트에너지 = 명중의 기본 에너지 × 에너지 충전 효율 × 팀 배분.[^1]

| 항 | 값 | 근거 |
| --- | --- | --- |
| 기본 에너지 | 명중마다 고정된 값이며 공격력, 피해, 치명타로는 바뀌지 않는다. 나나리의 「콜린스 가문 비전 기술」 1단은 1.138 | 게임 데이터 |
| 에너지를 주지 않는 명중 | 울티메이트([파디아](/ko/characters/fadia/)의 「신의 대적자」 상태 공격과 [엘림](/ko/characters/elyms/)의 「추억」은 예외)와 에스퍼 사이클 피해 등 | 게임 데이터 |
| 팀 배분 | 공격자는 100%, 다른 파티원은 파티 인원과 관계없이 각각 60% | 60%는 게임 데이터; 플레이어 실측[^1] |
| 에너지 충전 효율 | 각 캐릭터 자신의 값이며, 그 캐릭터가 얻는 에너지만 늘린다 | 플레이어 실측[^1][^3] |

「차지」에서 얻는 에너지는 필드 내 캐릭터에게 들어가며, [신쿠](/ko/characters/shinku/)가 파티에 있으면 필드 밖 캐릭터도 같은 양을 얻는다(게임 텍스트). 각성에서 얻는 에너지는 그 각성이 지정한 캐릭터에게 들어간다. 둘 다 에너지 충전 효율의 영향을 받지 않는다.[^1]

## 협동 플레이와 「핑크퍼스를 털어라」

| 상황 | 규칙 | 근거 |
| --- | --- | --- |
| 1, 2, 3, 4명 협동 플레이 | 적 HP ×1, ×1.75, ×2.5, ×3.25; 적 공격력 ×1, ×1.2, ×1.4, ×1.6; 붕괴 수치 ×1, ×2, ×3, ×4 | 플레이어 실측[^1] |
| 「핑크퍼스를 털어라」 | 스토리 밸런스 모드가 켜진다: 각 명중은 10,000 × 그 명중에 정해진 계수의 피해를 주므로 캐릭터의 스탯은 피해를 바꾸지 않는다. 공격력에 비례하는 대부분의 스킬은 1레벨 배율이 계수다. 스킬 배율을 올리는 효과는 여전히 적용되며, 「헥스」와 「스테인」도 적용된다 | 플레이어 실측[^1]; 계수는 게임 데이터 |

## 울티메이트 연출

울티메이트 연출 중에는 적의 행동, 타이머, 버프 지속 시간, 스킬 쿨타임이 멈춘다. 파티원이 이미 시작한 동작은 끝까지 이어지며, 방금 교체되어 나간 캐릭터도 마찬가지다.[^5][^6][^7]

[^1]: [NGA 포럼, 피해와 에스퍼 사이클 메커니즘에 관한 플레이어 분석, 간체 중국어(2026-12-23 열람)](https://bbs.nga.cn/read.php?tid=46659382)
[^2]: [零号攻略组, 피해 배율 해설 영상, Bilibili, 간체 중국어(2026-06-21)](https://www.bilibili.com/video/BV13ijt6gEF4/)
[^3]: [零号攻略组, 사이클 정산 방식 해설 영상, Bilibili, 간체 중국어(2026-06-25)](https://www.bilibili.com/video/BV1E97868EJ7/)
[^4]: [Beware the Raddish, 피해 계산 해설 영상, YouTube, 영어(2026-07-21)](https://www.youtube.com/watch?v=B6TrwDEAlSs)
[^5]: [叫我棉被, 나나리 공략 영상, Bilibili, 중국어 간체(2026-04-23)](https://www.bilibili.com/video/BV1ybo8BPEpx/)
[^6]: [叫我棉被·零号攻略组, 라크리모사 공략 영상, Bilibili, 중국어 간체(2026-05-28)](https://www.bilibili.com/video/BV1BNGS6KEXm/)
[^7]: [叫我棉被·零号攻略组, 링코 공략 영상, Bilibili, 중국어 간체(2026-09-03)](https://www.bilibili.com/video/BV19rtS6vEg7/)
