# ChatGPT Work Skills

[← 返回倉庫首頁｜Back to Repository Home](../README.md)

## 繁體中文

這個資料夾收錄我目前實際在 ChatGPT Work 中使用的 Agent Skills。

每個 Skill 都會放在獨立的子資料夾中，並提供：

* Skill 的用途
* 我的安裝方式
* 我的實際使用方式
* 原始來源與授權資訊
* 修改內容與原版差異（如果有）

第三方 Skill 必須先確認來源與授權允許公開及重新散布，才會加入這個資料夾。

### 目前收錄狀態（2026-12-02）

本次確認 **7 個個人 Work 技能可讀取及呼叫：6 個提供公開安裝包，1 個因授權未明而僅保留來源說明**。已比對雲端技能內容、目前 Work 檔案與 GitHub ZIP 內實際內容。

| Skill | 公開收錄狀態 |
|---|---|
| [I Have ADHD](./i-have-adhd/) | 已同步目前 Work 的核心及呼叫設定；補固定上游版本、授權與雜湊。兩個呼叫旗標方向不同，已如實揭露。 |
| [Doc Co-Authoring](./doc-coauthoring/) | 僅來源與使用說明；上游授權未明，暫不散布改編包。 |
| [Grill Me](./grill-me/) | 已同步目前 Work，移除舊公開包額外的「禁止互動式選項」限制；保留 Matt Pocock／MIT 署名。 |
| [OKR](./okr/) | 核心相同；移除未核實授權的圖示，保留較完整的歷史驗證紀錄與舊快照。 |
| [閱讀、翻譯與深度理解](./read-long-books/) | 核心、參考文件與程式相同；原安裝包保留，補明需求維護者與協作來源。 |
| [LLM Council｜五方評議](./llm-council/) | 核心與參考文件相同；原包保留，概念參考與獨立實作的界線已說明。 |
| [研究海報工作室](./research-poster-studio/) | v2.0 核心、參考文件與程式相同；原包保留，研究來源與驗證限制保留。 |

六個公開包的完整 `SKILL.md` 均與目前 Work 相同。UI 封裝省略未核實授權的圖示及宿主產品清單，個別差異記在 README 與雜湊清單。**已安裝 Work 技能與桌面 Codex 均未修改。**

完整比對、作者與授權判定、逐檔差異及未執行的測試，見 [WORK-SKILLS-AUDIT.md](./WORK-SKILLS-AUDIT.md)；機器可核對的結果見 [WORK-SKILLS-SNAPSHOT.json](./WORK-SKILLS-SNAPSHOT.json)。平台內建技能與外掛流程不作為個人技能的缺漏，也未重新散布其指令內容。

## English

This directory contains the Agent Skills I currently use in ChatGPT Work.

Each Skill will be placed in its own subdirectory and will provide:

* The purpose of the Skill
* How I install it
* How I use it in practice
* Its original source and license information
* Changes made and differences from the original version, if any

A third-party Skill will only be added to this directory after confirming that its source and license permit public publication and redistribution.


### Current Entries (2026-12-02)

**Seven personal Work skills are readable and callable in this conversation: six public packages and one license hold.** Cloud skill text, current Work files and the actual GitHub ZIP contents were compared.

| Skill | Publication status |
|---|---|
| [I Have ADHD](./i-have-adhd/) | Aligned with current Work core and invocation settings; pinned upstream, MIT notice and hashes added. Differing invocation flags are disclosed. |
| [Doc Co-Authoring](./doc-coauthoring/) | Reference only; adapted package withheld pending clear upstream licensing. |
| [Grill Me](./grill-me/) | Aligned with Work; removed the old package's extra ban on interactive controls; Matt Pocock and MIT attribution retained. |
| [OKR](./okr/) | Core matches; unverified icon removed; richer historical validation and prior hash snapshot preserved. |
| [Reading, Translation and Deep Understanding](./read-long-books/) | Core, references and script match; package retained and authorship clarified. |
| [LLM Council](./llm-council/) | Core and references match; package retained with conceptual sources and independent implementation boundaries. |
| [Research Poster Studio](./research-poster-studio/) | v2.0 core, references and scripts match; package, research sources and validation limits retained. |

All six public SKILL.md files match current Work byte for byte. UI packaging omits unverified icons and host product lists; each README and manifest records the differences. **Installed Work skills and desktop Codex are unchanged.**

See [WORK-SKILLS-AUDIT.md](./WORK-SKILLS-AUDIT.md) for comparison decisions, attribution, licensing and validation limits, and [WORK-SKILLS-SNAPSHOT.json](./WORK-SKILLS-SNAPSHOT.json) for machine-readable hashes. Built-in and plugin workflows are outside the personal-skill publication set; their instructions are not redistributed.
