# Grill Me：來源與授權 / Sources and license

查核日期 / Checked: 2026-12-02；語氣調整 / tone update: 2026-12-11.

| 項目 / Item | 內容 / Record |
|---|---|
| 原作者 / Original author | Matt Pocock |
| 原始專案 / Upstream | [mattpocock/skills](https://github.com/mattpocock/skills) |
| 採用版本 / Base version | v1.2.0，固定 commit `2ffb184ffbb752faa664c0b204f3c9241b1428e9` |
| 入口 / Entry | [grill-me/SKILL.md](https://github.com/mattpocock/skills/blob/2ffb184ffbb752faa664c0b204f3c9241b1428e9/skills/productivity/grill-me/SKILL.md) |
| 核心 / Core | [grilling/SKILL.md](https://github.com/mattpocock/skills/blob/2ffb184ffbb752faa664c0b204f3c9241b1428e9/skills/productivity/grilling/SKILL.md) |
| 授權 / License | [MIT](https://github.com/mattpocock/skills/blob/2ffb184ffbb752faa664c0b204f3c9241b1428e9/LICENSE)，完整原文與著作權聲明隨包保留 / exact upstream notice included |
| Work 整理與維護 / Work adaptation and maintenance | junru-norple，與 ChatGPT 協作 / with ChatGPT assistance |
| 來源關係 / Relationship | 以入口及核心流程為基礎，重整為單一 Work skill / direct adaptation of the entry and core workflow |

## Work 調整 / Work adaptation

將決策樹、目前可問的問題、分輪回答及共同理解確認整理成單一流程；客觀事實由代理利用實際可用工具調查。移除固定表情格式，只有明確呼叫才啟用。

2026-12-02 的公開包以目前 Work 的 `SKILL.md` 為準，移除舊 GitHub 包額外加入、但 Work 沒有的「禁止互動式選項」限制。原作者與來源資料移至本文件，原始 MIT 著作權聲明仍完整保留。UI 檔保留目前 Work 的顯示文字及明確呼叫政策，省略未核實授權的圖示與宿主產品清單。未修改已安裝 Work，也未重跑完整訪談或重新上傳安裝。

The two upstream skills are consolidated into a Work workflow with explicit invocation, dependency-aware question rounds, tool-based fact investigation and confirmation of shared understanding. The 2026-12-02 package published the then-current Work SKILL.md byte for byte; see the 2026-12-11 update below. The older public package's additional ban on interactive question controls is removed because that rule is absent from the callable Work version. Attribution is retained here and the upstream MIT notice is preserved in full. UI metadata omits unverified icons and host product declarations. No installed skill, full interview test or fresh import is claimed.

## 2026-12-11 語氣調整 / Tone update

1. 加回上游 `grilling` 的核心語氣「Interview the user relentlessly」：description 改為「Relentlessly stress-test…」，訪談段落開頭加入「Interview the user relentlessly until you reach a genuine shared understanding.」。先前的改寫版沒有這個要求，追問強度低於原版，且此差異未曾記錄。
2. 新增結尾規則：持續追問到真正達成共同理解，不接受模糊、含糊或不表態的答案；答案有歧義時先追問，再把該決策視為已定案。
3. 提問格式：上游規定每題以 `❓ **Q1** - **<標題>**: <內容>`、下一行 `➡️ <建議答案>` 的固定模板輸出。本版保留同樣的內容項目（編號、標題、選項與取捨、建議答案），但刻意不採用固定的 emoji 排版，讓 Work 可依可用的提問介面呈現。
4. 本版 `SKILL.md` 與 `PACKAGE-MANIFEST.json` 中 `source_file_sha256` 記錄的 2026-12-02 Work 快照不同，差異僅限上述三處。維護者 Work 中的 Grill Me 將刪除舊版，改以此版重新安裝。

1. Restores the upstream `grilling` instruction to interview the user relentlessly: the description now begins "Relentlessly stress-test…" and the interview model opens with "Interview the user relentlessly until you reach a genuine shared understanding." The earlier adaptation had dropped this, making it less insistent than the original, and that difference had not been recorded.
2. Adds a closing rule to keep pressing until shared understanding is real, rejecting vague, hand-wavy or noncommittal answers and asking a sharper follow-up before treating an ambiguous decision as settled.
3. Question format: upstream requires a fixed template, `❓ **Q1** - **<title>**: <body>` followed by `➡️ <recommended answer>`. This version keeps the same content items (numbering, title, choices and trade-offs, recommended answer) but deliberately omits the fixed emoji layout so Work can use whichever question interface is available.
4. This SKILL.md differs from the 2026-12-02 Work snapshot recorded in `source_file_sha256` only by the three changes above. The maintainer's Work copy of Grill Me is to be removed and reinstalled from this version.
