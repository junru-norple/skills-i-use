# doc-coauthoring

> 我在 ChatGPT Work 使用的文件協作技能：背景整理、逐節撰寫與讀者檢查。
>
> A document co-authoring workflow I use in ChatGPT Work: context gathering, structured drafting and reader testing.

[← 返回 Work 技能清單／Back to Work skills](../README.md)

**收錄狀態：僅來源與使用說明；目前不提供 ZIP 或改編 Skill 原文。**

**Status: source and usage reference only; no ZIP or adapted skill text is redistributed.**

查核日期／Checked：2026-12-02

---

## 繁體中文

2026-12-02：已與當前可呼叫的 Work 來源逐檔複查；[完整比對與保留原因](../WORK-SKILLS-AUDIT.md)。

### 關於這個 Skill

這是我在 Work 使用、由 Anthropic `doc-coauthoring` 調整而來的文件協作流程。它協助整理背景、建立結構、逐節寫作及檢查讀者能否理解。

公開前逐段比較確認，目前 Work 版本保留大量上游原文，因此不能將它當成完全自行撰寫的技能或直接套用本倉庫其他包的 MIT 授權。

### 我的用途

1. 先釐清文件要讓誰理解什麼、做出什麼決定。
2. 將背景、限制與已有材料整理成可寫作的結構。
3. 分段修改計畫書、技術規格、提案或決策文件。
4. 以沒有寫作背景脈絡的讀者檢查歧義、遺漏與理解落差。

### 我的安裝方式

我已在自己的 Work 環境使用這個改編版本；**本次沒有公開安裝包，也沒有為其他帳號提供可重裝的副本**。請先查看 [上游官方來源](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/doc-coauthoring) 及其後續授權說明。

本目錄不能照其他技能的「下載 ZIP → 上傳」步驟安裝。待取得明確再散布授權後，才適合補上對應條款、修改聲明與安裝包。

### 我的使用方式

1. 在已安裝此技能的 Work 對話中，明確選取「Doc Co-Authoring」或呼叫 `doc-coauthoring`。
2. 提供文件種類、讀者、目的及已有材料。
3. 依序進行背景整理、內容撰寫與讀者檢查。
4. 根據讀者無法回答或誤解的地方修改文件。

目前 Work 設定是明確呼叫才啟用。若無獨立讀者／子代理能力，須如實說明限制，不能假稱已由新的讀者測試。

### 目前版本與驗證範圍

本次核對的上游倉庫版本為 [`e4bb5d960d87`](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba)。上游 `SKILL.md` 最後內容變更為 [`00756142ab04`](https://github.com/anthropics/skills/commit/00756142ab04c82a447693cf373c4e0c554d1005)。本次完成內容與授權現況核對，沒有重新執行文件協作的完整行為測試。

在此核對版本，該技能目錄只有 `SKILL.md`，未附獨立授權檔或檔頭授權宣告；倉庫 README 對「許多技能」的 Apache 2.0 敘述沒有明確指定這一個技能。相關 [上游 issue #2274](https://github.com/anthropics/skills/issues/2274) 目前仍開啟，2026-12-02 再次查核時仍為 0 則回覆。

這項狀態不等於判定作者永遠禁止再散布；它表示目前尚無足夠明確依據，不能以猜測補上 Apache 或 MIT。

### Repository 中的檔案

| 檔案 | 作用 |
|---|---|
| `README.md` | 用途、既有使用方式、來源、改編摘要與暫不散布原因。 |

### ZIP 中的檔案

**目前沒有 ZIP。** 未發布 `SKILL.md`、平台圖示或改編程式副本，也沒有建立指向不存在 ZIP 的下載連結。

### 來源與授權

| 項目 | 資訊 |
|---|---|
| 原始作者／發布者 | Anthropic／anthropics |
| 原始專案 | [anthropics/skills](https://github.com/anthropics/skills) |
| 技能來源 | [固定版本的 doc-coauthoring](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/doc-coauthoring) |
| 再散布授權 | 本次未能確認；不自行標成 Apache 2.0 或 MIT。 |
| 公開處理 | 僅提供原創用途說明、來源連結與事實性的改編摘要；不附上游或改編全文。 |

### 主要整合與調整

以下描述我既有 Work 版本的差異，不表示該版本已在本倉庫可下載：

1. 改為使用者明確呼叫才啟用。
2. 將 Claude 專屬名稱及工具指示對應到 Work 當次可用能力。
3. 保留背景整理、內容修改與讀者檢查的原始階段。
4. 缺少可編輯文件或獨立讀者工具時，使用對應的有限替代方式並說明範圍。

### 隱私與安全

本頁不含私人對話、文件內容、帳號、憑證、內部技能識別碼或個人環境路徑。本次沒有修改或停用我已安裝的 Work 技能，也沒有替我對上游留言或發出授權請求。

### 免責聲明

這是獨立維護的使用紀錄與來源索引，不是 Anthropic 或 OpenAI 的官方發布或背書。上游授權可能後續更新；補包前應再次核對固定版本與條款。

---

## English

2026-12-02: rechecked against the current callable Work source; see the [comparison and publication decisions](../WORK-SKILLS-AUDIT.md).

### About This Skill

This is the document co-authoring workflow I use in Work, adapted from Anthropic’s `doc-coauthoring`. It supports context gathering, structured drafting and reader checks.

A source comparison confirmed that my installed version retains substantial upstream text. It cannot be presented as wholly original or automatically covered by the MIT licenses used by other packages in this repository.

### My Purpose

1. Clarify the audience, purpose and intended decision.
2. Organize context, constraints and source material into a useful structure.
3. Revise proposals, specifications and decision documents section by section.
4. Check ambiguity and missing context with a reader who did not participate in drafting.

### My Installation Method

I already use an adapted copy in my own Work environment. **This publication does not distribute that copy or provide a reinstallable ZIP for other accounts.** Consult the [official upstream source](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/doc-coauthoring) and its licensing updates.

The download-and-upload instructions for other skills do not apply to this reference-only entry. A clear redistribution grant is needed before adding the adapted package and applicable notices.

### My Usage

1. Explicitly select Doc Co-Authoring in an environment where it is already installed.
2. Provide the document type, audience, purpose and available material.
3. Proceed through context gathering, drafting and reader testing.
4. Revise the places a reader misunderstands or cannot answer.

My Work configuration uses explicit invocation. If an isolated reader or subagent is unavailable, the limitation must be disclosed instead of claiming a fresh-reader test.

### Current Version and Validation Scope

The checked upstream revision is [`e4bb5d960d87`](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba); the last content change to this skill is [`00756142ab04`](https://github.com/anthropics/skills/commit/00756142ab04c82a447693cf373c4e0c554d1005). This publication compared content and licensing information but did not rerun the complete co-authoring workflow.

The checked skill directory contains only `SKILL.md`, without a skill-specific license file or license declaration. The repository README’s statement about “many skills” does not unambiguously name this skill. [Upstream issue #2274](https://github.com/anthropics/skills/issues/2274) remained open with no comments at the check.

This does not assert that redistribution will always be prohibited. It records an unresolved permission boundary and avoids inventing an Apache or MIT grant.

### Repository Files

| File | Purpose |
|---|---|
| `README.md` | Purpose, existing usage, source, adaptation summary and redistribution hold. |

### Files Inside the ZIP

**No ZIP is published.** No upstream or adapted skill text, platform icon or code copy is hosted, and there is no broken download link to a nonexistent archive.

### Sources and License

| Item | Information |
|---|---|
| Original author/publisher | Anthropic / anthropics |
| Upstream repository | [anthropics/skills](https://github.com/anthropics/skills) |
| Skill source | [Pinned doc-coauthoring directory](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/doc-coauthoring) |
| Redistribution license | Not established in this audit; not labeled Apache 2.0 or MIT by assumption. |
| Publication treatment | Original descriptive documentation and source links only; no upstream or adapted full text. |

### Main Integrations and Adjustments

These describe the existing Work adaptation, not a package available for download here:

1. Require explicit invocation.
2. Map host-specific names and editing instructions to available Work capabilities.
3. Preserve the three-stage workflow.
4. Disclose limited fallback paths when editable artifacts or isolated readers are unavailable.

### Privacy and Safety

This page contains no private conversations, document contents, credentials, internal skill identifiers or personal environment paths. This publication did not modify or disable the installed Work skill, contact the upstream author or submit a licensing request.

### Disclaimer

This is an independently maintained usage and provenance record, not an official release or endorsement by Anthropic or OpenAI. Recheck the applicable version and terms before distributing a future package.
