# Work log

Who wrote and checked what, with which model, and how much was checked.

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
