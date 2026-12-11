# grill-me

> 適用於 ChatGPT Work，透過決策樹與分輪提問，在執行前壓力測試計畫、設計或想法的 Skill。
>
> A Skill for ChatGPT Work that stress-tests a plan, design, or idea through decision-tree interview rounds before action is taken.

[下載 grill-me.zip](./grill-me.zip)

SHA-256：`ef8ce610c9ade06d3679b97e52624140fc69d9069ef8d8a2b93320f3d8ffe7ca`

---

## 繁體中文

### 關於這個 Skill

這是我目前在 ChatGPT Work 中實際使用的第三方改良 Skill。

它會在執行計畫、設計或想法以前，先將尚未確定的問題整理成具有依賴關係的決策樹，並分輪詢問目前已具備回答條件的問題。

需要查找的客觀事實由 ChatGPT 負責調查；需求、優先順序、取捨及驗收標準等主觀決策則保留給使用者決定。

這是決策釐清與計畫壓力測試工具，不代表計畫一定正確、完整、無問題，但也不會在尚未確認共同理解以前直接開始執行。

### 我的用途

我主要在規劃專案、確認需求、設計系統、選擇工作流程及進行重要決策時使用這個 Skill。

它會要求 ChatGPT：

1. 將計畫、設計或想法整理成具有依賴關係的決策樹。
2. 每輪只詢問目前可以獨立回答的問題，並提供選項、取捨及建議答案。
3. 主動查找可以從對話、檔案、連接來源、檔案系統、網路或工具取得的事實。
4. 根據每輪回答更新決策樹，再詢問下一批已解除依賴的問題；遇到模糊或不表態的答案會追問到清楚為止。
5. 在所有重要分支完成後，取得使用者的明確確認才可進入後續行動。

### 我的安裝方式

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt)，複製整份內容。
2. 貼到**你自己帳號的 ChatGPT Work 對話**並送出，要求它依照 prompt 安裝。
3. 安裝回覆應提供你自己帳號的技能連結及保存狀態；回到技能選單確認「Grill Me」，必要時刷新技能頁。

這個方式不要求先下載 ZIP 到自己的電腦。Work 必須具備個人技能安裝與 GitHub／網路讀取能力；遇到同名技能時會停止，不會直接更新或覆寫。只有下載檔案或回覆「已安裝」不代表正式保存。

如果目前 Work 缺少必要能力，也可下載 [`grill-me.zip`](./grill-me.zip)，透過帳號提供的技能匯入入口安裝。不同帳號的入口及能力可能不同；跨帳號首次安裝尚未完成實測，不把封裝檢查寫成安裝保證。

### 我的使用方式

1. 在需要使用的 ChatGPT Work 對話中，透過 Skill 選單或 `@Grill Me` 明確呼叫。
2. 提供想要檢查的計畫、設計、需求或想法。
3. 回答當輪已解除依賴的問題；同一輪可一次回答多題。提問介面依目前可用工具安排，未強制禁止互動選項。
4. ChatGPT 會根據回答重新整理決策樹，並繼續詢問下一輪問題。
5. 決策樹完成後，確認或修正 ChatGPT 整理出的共同理解，再另外指示是否整理結論、撰寫計畫或開始執行。

此版本不會自動啟動。只有使用者明確呼叫後，才會開始 Grill Me 訪談流程。

### Repository 中的檔案

來源、原作者授權原文及逐檔雜湊亦可直接查閱：[REFERENCES.md](./REFERENCES.md)、[LICENSE](./LICENSE)、[PACKAGE-MANIFEST.json](./PACKAGE-MANIFEST.json)。

| 檔案 | 作用 |
| --- | --- |
| `README.md` | 說明我的用途、安裝方式、使用方式、檔案結構、來源、授權及主要修改。 |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | 中文與英文是同一次安裝任務；複製全文到自己的 GPT Work，要求下載並正式安裝。 |
| `grill-me.zip` | 可直接上傳至 ChatGPT Work 的 Skill 安裝包。 |

### ZIP 中的檔案

本次另加入 `REFERENCES.md`（來源與封裝差異）及 `PACKAGE-MANIFEST.json`（逐檔 SHA-256）。

| 檔案 | 作用 |
| --- | --- |
| `grill-me/SKILL.md` | Skill 的核心指令，定義決策樹、問題前緣、分輪訪談、事實查找及完成確認規則。 |
| `grill-me/agents/openai.yaml` | ChatGPT Work 使用的顯示名稱、簡短說明及呼叫政策。 |
| `grill-me/LICENSE` | 原始專案的完整 MIT 授權條款及原作者著作權聲明。 |

`agents/openai.yaml` 中的 `allow_implicit_invocation` 設為 `false`，代表這個 Skill 必須由使用者明確呼叫，不會自動加入對話。

### 來源與授權

| 項目 | 資訊 |
| --- | --- |
| 原作者 | Matt Pocock |
| 原始專案 | [mattpocock/skills](https://github.com/mattpocock/skills) |
| 採用的上游版本 | [v1.2.0](https://github.com/mattpocock/skills/tree/v1.2.0) |
| 固定來源 Commit | [`2ffb184ffbb752faa664c0b204f3c9241b1428e9`](https://github.com/mattpocock/skills/commit/2ffb184ffbb752faa664c0b204f3c9241b1428e9) |
| 上游入口 Skill | [`grill-me/SKILL.md`](https://github.com/mattpocock/skills/blob/v1.2.0/skills/productivity/grill-me/SKILL.md) |
| 上游核心 Skill | [`grilling/SKILL.md`](https://github.com/mattpocock/skills/blob/v1.2.0/skills/productivity/grilling/SKILL.md) |
| 授權 | [MIT License](https://github.com/mattpocock/skills/blob/v1.2.0/LICENSE) |

MIT License 允許使用、複製、修改、發布及重新散布。本安裝包保留完整的原作者著作權聲明與 MIT 授權條款。

這是依照我的 ChatGPT Work 使用需求整理的修改版本，不是原作者發布的官方安裝包，也不會自動同步上游後續變更。

### 主要修改

1. 以 Matt Pocock 的 `grill-me` 入口與 `grilling` 核心為基礎，整理為單一 Work 流程。
2. 明確呼叫才啟用，按決策依賴分輪提問，客觀事實由代理查找。
3. 2026-12-02 將完整 `SKILL.md` 對齊目前 Work，移除只存在於舊 GitHub 包的「禁止互動式選項」句子。
4. 原作者、固定來源與改編說明移至 `REFERENCES.md`，完整 MIT 著作權聲明隨包保留；不帶出未核實授權的圖示與宿主產品清單。
5. 新增逐檔雜湊，未修改已安裝 Work，也未重跑完整訪談或重新上傳匯入。
6. 2026-12-11 加回原作者 `grilling` 的「relentlessly」高強度追問語氣，並新增「持續追問到真正達成共同理解，不接受模糊、含糊或不表態的答案」的規則。提問格式維持本版的內容要求（編號、標題、選項與取捨、建議答案），刻意不採用原作者的 ❓／➡️ 固定排版模板。維護者 Work 中的 Grill Me 將刪除舊版，改以此版重新安裝。

### 隱私與安全

公開檔案及安裝包皆不包含：

* API 金鑰、密碼或其他憑證
* 私人電腦路徑
* 個人對話紀錄
* 與 ChatGPT Work 無關的設定

### 免責聲明

這是獨立整理及維護的第三方修改版本，不是 OpenAI 或 Matt Pocock 的官方專案，也不代表 OpenAI 或原作者的認可或背書。

---

## English

### About This Skill

This is a third-party Skill that I adapted and actively use in ChatGPT Work.

Before a plan, design, or idea is acted upon, it organizes unresolved questions into a decision tree with dependencies and asks, in rounds, only the questions whose prerequisites have already been settled.

ChatGPT is responsible for investigating objective facts. Subjective decisions such as requirements, priorities, trade-offs, and acceptance criteria remain under the user’s control.

This is a decision-clarification and plan stress-testing tool. It does not mean that a plan is necessarily correct, complete, or free of issues, nor will it begin taking action before shared understanding has been confirmed.

### My Purpose

I mainly use this Skill for project planning, requirement clarification, system design, workflow selection, and important decisions.

It instructs ChatGPT to:

1. Organize the plan, design, or idea into a decision tree with dependencies.
2. Ask only the currently independent questions in each round, including useful choices, trade-offs, and a recommended answer.
3. Investigate facts available from the conversation, files, connected sources, filesystem, web, or other tools.
4. Update the decision tree after each round and ask the next set of newly unblocked questions, pressing on vague or noncommittal answers until they are clear.
5. Obtain the user’s explicit confirmation after every material branch has been resolved and before taking further action.

### My Installation Method

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) and copy its full contents.
2. Paste it into a **ChatGPT Work conversation in your own account** and submit it as an installation request.
3. Check the returned personal skill link and persistence status, then confirm Grill Me in your Skills selector; refresh the Skills page if necessary.

You do not need to download the ZIP to your own computer first. Work needs personal-skill installation and GitHub/network access. The prompt stops on an existing same-named skill instead of updating or overwriting it. A downloaded file or an unsupported success statement is not a persistent installation.

If the required Work capabilities are unavailable, you can download [`grill-me.zip`](./grill-me.zip) and use your account's skill import entry. Availability and UI vary by account. A separate-account first installation has not been demonstrated; packaging checks are not an installation guarantee.

### My Usage

1. In the ChatGPT Work conversation where I need it, I explicitly invoke the Skill through the Skill selector or with `@Grill Me`.
2. I provide the plan, design, requirement, or idea that I want to examine.
3. I answer the currently unblocked questions, possibly several in one round. The current Work rules do not impose a ban on interactive question controls.
4. ChatGPT updates the decision tree from my answers and continues with the next round.
5. When the decision tree is complete, I confirm or correct ChatGPT’s summary of our shared understanding, then separately instruct it to summarize, write a plan, or begin implementation.

This version does not activate automatically. The Grill Me interview begins only after explicit invocation.

### Repository Files

Attribution, the exact upstream license and file hashes are also readable as [REFERENCES.md](./REFERENCES.md), [LICENSE](./LICENSE), and [PACKAGE-MANIFEST.json](./PACKAGE-MANIFEST.json).

| File | Purpose |
| --- | --- |
| `README.md` | Documents my purpose, installation method, usage, file structure, source, license, and main changes. |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | One bilingual installation task to paste into your own ChatGPT Work for download and persistent installation. |
| `grill-me.zip` | The Skill installation package that can be uploaded directly to ChatGPT Work. |

### Files Inside the ZIP

The archive also includes REFERENCES.md for attribution and packaging differences, and PACKAGE-MANIFEST.json for per-file SHA-256 hashes.

| File | Purpose |
| --- | --- |
| `grill-me/SKILL.md` | Contains the core instructions for the decision tree, question frontier, interview rounds, fact investigation, and completion confirmation. |
| `grill-me/agents/openai.yaml` | Defines the ChatGPT Work display name, short description and invocation policy. |
| `grill-me/LICENSE` | Contains the complete upstream MIT License and original copyright notice. |

In `agents/openai.yaml`, `allow_implicit_invocation` is set to `false`. This means the Skill must be explicitly invoked and will not be added to conversations automatically.

### Source and License

| Item | Information |
| --- | --- |
| Original author | Matt Pocock |
| Upstream project | [mattpocock/skills](https://github.com/mattpocock/skills) |
| Upstream version used | [v1.2.0](https://github.com/mattpocock/skills/tree/v1.2.0) |
| Pinned upstream commit | [`2ffb184ffbb752faa664c0b204f3c9241b1428e9`](https://github.com/mattpocock/skills/commit/2ffb184ffbb752faa664c0b204f3c9241b1428e9) |
| Upstream entry Skill | [`grill-me/SKILL.md`](https://github.com/mattpocock/skills/blob/v1.2.0/skills/productivity/grill-me/SKILL.md) |
| Upstream core Skill | [`grilling/SKILL.md`](https://github.com/mattpocock/skills/blob/v1.2.0/skills/productivity/grilling/SKILL.md) |
| License | [MIT License](https://github.com/mattpocock/skills/blob/v1.2.0/LICENSE) |

The MIT License permits use, copying, modification, publication, and redistribution. This installation package retains the complete original copyright notice and MIT License terms.

This is a modified package prepared for my ChatGPT Work usage. It is not an official package published by the original author and does not automatically track later upstream changes.

### Main Changes

1. Combines Matt Pocock’s grill-me entry and grilling core into one Work workflow.
2. Uses explicit invocation, dependency-aware question rounds and agent-led fact investigation.
3. Aligns the full SKILL.md with current Work on 2026-12-02, removing the old public package’s extra ban on interactive controls.
4. Preserves the exact MIT notice and moves attribution to REFERENCES.md; omits unverified icons and host product declarations.
5. Adds file hashes without changing the installed Work skill, rerunning a full interview, or claiming a fresh import test.
6. On 2026-12-11, restores the relentless interviewing intensity of the original `grilling` skill and adds a rule to keep pressing until shared understanding is real, without accepting vague, hand-wavy or noncommittal answers. The question format keeps this version's content requirements (numbering, title, choices and trade-offs, recommended answer) and deliberately does not adopt the original ❓/➡️ layout template. The maintainer's Work copy of Grill Me is to be removed and reinstalled from this version.

### Privacy and Safety

The public files and installation package do not contain:

* API keys, passwords, or other credentials
* Private computer paths
* Personal conversation records
* Settings unrelated to ChatGPT Work

### Disclaimer

This is an independently prepared and maintained third-party modification. It is not an official OpenAI or Matt Pocock project and is not affiliated with or endorsed by OpenAI or the original author.