# Work log

Who wrote and checked what, with which model, and how much was checked.

## 2026-12-08: unattended guide watch, 卡特亚's Elyms and Exe reviews taken

- Writer: Claude Opus 5.5 (unattended run). Sources: 卡特亚's Exe review (`BV1DyyCzTEw9`, version 1.5, 35 claims; no pinned comment, no replies by the creator) and Elyms review (`BV1Fkxo6wERc`, version 1.5, 32 claims; the pinned comment only notes the 2026-11-06 fix of Awakening 1). Read from timestamped transcripts of captions and on-screen tables by Gemini 4 Neon (medium, through agy), one 60-second chunk at a time; the writer checked every Arc table, the Exe Arc chart, every Awakening table, the cartridge cards and the team screens against full-resolution frames.
- Checked: Gemini 4 Neon (medium, through agy) watched each video and checked every drafted claim against the cited second, and the four languages against each other. Exe: 26 of 33 right, 7 fixed (the stand-in Arc is best only at high Ascension; a misread of 贷款一些未来; Ω rating's faster Frame gain; Sakiri's Ultimate in the rotation; 上三环 named; drives in general, not type IV; the execute extends the Ultimate). Elyms: 28 of 31 right, 3 fixed (Ascension 1 named for the DEF-ignore figure; Blackbird's Ultimate in the rotation; 大月卡). Omissions it listed were added where a player acts on them (Exe: the summon list, the second-round order; Elyms: the Support Skill note); the nine changed Exe claims were checked again by the same model: all right but 大月卡, which both checks read as the battle pass and the claims now say so. The step changes were confirmed by the writer against frames.
- Prose ledger: 272 units read by Gemini 4 Hydrogen (medium, through agy; Codex's login was revoked); 1 flag accepted (the creator's own reason that Resonance 6 is an estimate).

## 2026-12-02: unattended guide watch, two guides of 零号攻略组 taken

- Writer: Claude Opus 5.5 (unattended run). Sources: 零号攻略组's Shinku rerun guide (`BV1va4t6uE81`, version 1.5, 29 claims; no pinned comment, no replies by the creator) and Chaos rerun guide (`BV15AymzQEDP`, version 1.5, 26 claims; pinned comment read). Read from a timestamped transcript of captions and on-screen panels by Gemini Neon (medium, through agy); the writer checked every summary card, the Awakening and Resonance figures and both rotation charts of each video against full-resolution frames.
- Checked: Gemini Neon (medium, through agy) watched each video in full and checked every drafted claim against the cited second or comment, and the four languages against each other. Chaos: 24 right, 2 wrong (a Stain label the rotation chart prints over Chaos where the play sets off Remora, now left out; an English note that said more than the other languages), both fixed. Shinku: 29 right; three places where the video's screens and narration differ were handled (the passive's group damage stated without the figure; the summary cards' CRIT Rate > CRIT DMG named beside the narration's ≈). Advice it listed as left out was added where a player acts on it (the stand-in Arc's sub-stat, Awakening 6's pull-in, the reason for CRIT Rate among sub-stats), checked by the writer against the transcript, not by a second model.
- Not recorded as build cards: neither video's cards give passives or skill order; their content is in tip claims. The Chaos card names 月的对跖点 where the narration names his signature Arc 众人追寻之物; the claim says so.
- `援护入场` is written as an entry by Support Skill, as the site's other guide claims write it.
- Prose ledger: 235 units read by gpt-6.2-sol (Codex, medium); 4 flagged: one Shinku reason that described the video's choice of rotations was removed (28 claims remain), two flags on attribution were accepted (the table header links the creator; the bug claim must stay the creator's).
- Not committed: `src/community-guides.json`, which `build_community.py` rewrites to add `shinku` to the sidebar, is outside the paths an unattended run may change; until it is committed the Shinku guide page is reached from the section's index only.

## 2026-12-01: unattended guide watch, two guides taken

- Writer: Claude Opus 5.5 (unattended run). Sources: 大宅鱼儿's Exe guide (`BV1Y4y2zjEeH`, 17 claims plus one added after review) and 带侠虎's Shinku–Elyms Charge team guide (`BV1Js486QECh`, 12 claims plus one), read from their burned-in captions (RapidOCR at 2 fps), frames and pinned comments with pictures.
- Checked: Gemini Neon (medium, through agy) watched both videos in full and checked all 29 drafted claims against the cited second or comment, and the four languages against each other: 26 right, 3 wrong (one wording, one threshold the creator says differently from the screen, one Resonance condition misread by the creator); all three fixed. It listed advice left out; two items were added (Exe's Ultimate play, the cartridge stats of the Charge team card) and one step (Hathor's Ultimate in the loop), checked by the writer against the frames, captions and picture, not by a second model.
- Not recorded as build cards: neither picture fits the card fields (no passives or skill order on 带侠虎's card, roles 核心奶辅, 增伤副C, 延长延滞 that `build_community.py` does not render; 大宅鱼儿's 词条选择 does not say main or sub-stat). Their content is in tip claims.
- Prose ledger: 142 units read by gpt-6.2-sol (Codex, medium); 4 Korean cells flagged for a missing source were accepted (the table header links the creator).
- Second check of the three items added after review: Gemini Neon (medium, through agy) against both videos and 带侠虎's pinned picture. Exe's Ultimate play and Hathor's Ultimate in the loop are right; the cartridge sub-stats of 伊洛伊 had `攻击力%` and `攻击力` as equals where the picture ranks `攻击力%` first, fixed in every language and checked against the picture by the main agent (Claude Opus 5.5).
- zh-tw creator names: `build_community.py` converts them with OpenCC s2t (大宅魚兒, 帶俠虎).

## 2026-11-28: community section 社群攻略

- Writer: Claude Opus 5.5. Sources: the 11 character guides of 叫我棉被 (with 零号攻略组) that the owner chose on Bilibili; `pipeline/scout_guides.py read` fetched each video's description, tags, pinned comment with its picture and the creator's replies.
- Transcription: each one-image summary (9 pinned pictures) and each card frame of the 小吱 and 娜娜莉 videos (8 frames) was transcribed twice, independently, by Gemini Hydrogen (high) and Gemini Argon (medium). Every field where the two differed, and every Arc list's operators, was settled by the writer against the picture at full resolution. No case was found where both readers agreed on a wrong value (one suspected case, a main stat, was right); each reader was wrong alone at least once, mostly on the operators between Arcs (`>` read where none is printed, `/` read for an unranked list).
- Passive numbering: 天赋1 and 天赋2 checked against the Exe guide, which names both passives on screen (Gemini Hydrogen read the video; the order matches the game data 1.5.4).
- Names: every character, Arc and cartridge set resolves against the site's pages and records (`pipeline/build_community.py` stops on an unknown name); Exe and Dotted Horizon from nanoka.cc 1.5.4 (`character.json`, `weapon.json`, the four `1074.json`), cartridge sets from the four `console.json`.
- Prose ledger: the rubric change had every unit of the site read again (6,241 units, reader gpt-6.2-sol through Codex). 100 flagged: the community notes and caveats were rewritten and the team tables restructured so that each table's header names the creator; 58 flags on other pages were accepted with reasons (names-page provenance where editions differ, lone secondary sources named in the sentence, notation of empty cells), none of them a change to those pages.
- Not done: the creator's replies were read but none changes a figure; the videos' narration was not transcribed.

## 2026-11-28: 零号攻略组's Esper Cycle video on the fact pages

- Writer: Claude Opus 5.5. `systems/esper-cycles` and `systems/combat` (en, zh-tw, ja, ko; zh-cn by script) take from `BV1E97868EJ7`: reaction base damage at level 80, the Cycle Intensity factor, how the character whose stats count is fixed, Hexed and Stain scaling, Scorch and Nova stacking, gauge sources, Mental RES, energy sharing. Each figure was read by the writer from the creator's captions in the frames, not from speech recognition. The closed-test video `BV1TLoxBtEZF` is not cited (see `SOURCES.md`).
- Checked: the writer against the frames; the prose ledger for the changed units; `pnpm verify`.

## 2026-11-28: the guide videos read in full; their mechanics and gift prices on fact pages

- Transcripts: Gemini Neon (medium) through agy, one 60-second chunk at a time, for the eleven guides (captions, `[SCREEN]` text, uncaptioned speech marked). Not kept.
- Guide claims (pull, gain, rotation, reason, tip): drafted by Claude Opus 5.5 agents from the transcripts, each file passing `build_community.py --check`; every gain figure was checked against a caption or `[SCREEN]` line by the drafting agent, and the main agent spot-checked the Awakening and resonance figures of 明音凛, 黑羽 and 残虹 against the transcripts (all matched).
- Mechanics: three Claude Opus 5.5 agents wrote 機制細節 on ten character pages (en, zh-tw, ja, ko; zh-cn by script), one more agent six sentences on four system pages. gpt-6.2-sol (Codex, read-only) checked all 198 character-page bullets against the transcripts and the English bullets' numbers against zh-tw: 177 right, 18 missing a condition or stating more than the guide, 2 with a judgment, 1 English wording; an Opus agent fixed them all. The system-page sentences were checked by the main agent; one, presented as a disagreement where both statements can hold, was removed.
- Gift prices and the affection column: written by the main agent; every price row's affection matched the game data.

## 2026-12-11: Japanese voice actors kept in the Simplified pages

- Written by the main session (Claude Opus 5.5). `scripts/to-zh-cn.py` converted the whole body, so the Profile row of nine characters gave the Japanese voice actors in Simplified characters (长谷川育美, 高桥花林, 雨宫天, 长縄まりあ for 長谷川育美, 高橋花林, 雨宮天, 長縄まりあ). In a table row, a segment `日文：…` and the word 日本語 now stay as written; the script stops when a Japanese run of a zh-tw page (kana with the kanji around it, the middle dot ・ excepted) is missing from its zh-cn output (mutation-tested: without the segment rule it stops on `characters/lacrimosa.md`). The Japanese names on the nine zh-cn pages now match the English pages'.
- Checks: no new prose units (zh-cn is written by script); `pnpm verify` passed, 690 pages.
