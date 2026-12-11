# i-have-adhd

> 適用於 ChatGPT Work ，讓 ChatGPT Work 知道你有 ADHD 的 Skill，讓chatGPT的回覆更容易閱讀、開始執行及持續完成。
>
> A Skill for ChatGPT Work that lets ChatGPT know you have ADHD, so its responses are easier to read, act on, and follow through to completion.

[下載 i-have-adhd.zip](./i-have-adhd.zip)

SHA-256：`83ff279cd1b9f86432b5e50808d86f39c06ec6eab094f2146a7397289de17671`

---

## 繁體中文

### 關於這個 Skill

這是我目前在 ChatGPT Work 中實際使用的第三方改良 Skill。

它會調整 ChatGPT 的回覆呈現方式，讓回答更容易閱讀與執行。它的目的不只是縮短內容，而是降低開始任務、記住目前進度及完成多步驟工作的困難。

這是回覆格式與工作流程輔助工具，不是醫療診斷或治療工具。

### 我的用途

我主要在進行專案規劃、故障排除、學習新內容及多步驟操作時使用這個 Skill。

它會要求 ChatGPT：

1. 先給出現在可以執行的下一個動作。
2. 將多步驟工作整理成清楚的編號步驟。
3. 在後續回覆中重新說明目前進度、時間估計及已完成成果。
4. 減少無關延伸，並直接說明錯誤原因與處理方法。
5. 以一個具體的下一步結束，避免不必要的開場與客套結尾。

### 我的安裝方式

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt)，複製整份內容。
2. 貼到**你自己帳號的 ChatGPT Work 對話**並送出，要求它依照 prompt 安裝。
3. 安裝回覆應提供你自己帳號的技能連結及保存狀態；回到技能選單確認「I Have ADHD」，必要時刷新技能頁。

這個方式不要求先下載 ZIP 到自己的電腦。Work 必須具備個人技能安裝與 GitHub／網路讀取能力；遇到同名技能時會停止，不會直接更新或覆寫。只有下載檔案或回覆「已安裝」不代表正式保存。

如果目前 Work 缺少必要能力，也可下載 [`i-have-adhd.zip`](./i-have-adhd.zip)，透過帳號提供的技能匯入入口安裝。不同帳號的入口及能力可能不同；跨帳號首次安裝尚未完成實測，不把封裝檢查寫成安裝保證。

### 我的使用方式

1. 在需要使用的 ChatGPT Work 對話中，透過 Skill 選單或 `@I Have ADHD` 明確呼叫一次；模型也可能在判斷適合時自行啟用（見下方說明）。
2. 呼叫後，直接告訴 ChatGPT 目前需要處理的任務。
3. Skill 會要求後續回覆在同一個對話中持續採用 ADHD 友善格式。
4. 如需停止，可輸入 `stop adhd mode` 或 `normal mode`。

**呼叫方式與原版不同：** 原作者在 0.2.0 改為只能手動啟用（`allow_implicit_invocation: false`，並在 `SKILL.md` 設 `disable-model-invocation: true`）。我刻意保留 0.1.0 時期的 `allow_implicit_invocation: true`，讓模型可以自行判斷是否啟用；為相容新安裝的格式驗證，也省略了 `disable-model-invocation` 欄位。因此這個版本可能在你沒有明確呼叫時自動啟用，並在同一對話持續生效，直到輸入 `stop adhd mode` 或 `normal mode`。回覆正文沒有改變，需要明確指定時可使用技能選單。

### Repository 中的檔案

來源、原作者授權原文及逐檔雜湊亦可直接查閱：[REFERENCES.md](./REFERENCES.md)、[LICENSE](./LICENSE)、[PACKAGE-MANIFEST.json](./PACKAGE-MANIFEST.json)。

| 檔案                | 作用                                |
| ----------------- | --------------------------------- |
| `README.md`       | 說明我的用途、安裝方式、使用方式、檔案結構、來源、授權及主要修改。 |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | 中文與英文是同一次安裝任務；複製全文到自己的 GPT Work，要求下載並正式安裝。 |
| `i-have-adhd.zip` | 可直接上傳至 ChatGPT Work 的 Skill 安裝包。  |

### ZIP 中的檔案

本次另加入 `REFERENCES.md`（來源與封裝差異）及 `PACKAGE-MANIFEST.json`（逐檔 SHA-256）。

| 檔案                               | 作用                                     |
| -------------------------------- | -------------------------------------- |
| `i-have-adhd/SKILL.md`           | Skill 的核心指令，定義持續生效方式、ADHD 友善回覆原則及輸出規則。 |
| `i-have-adhd/agents/openai.yaml` | ChatGPT Work 使用的顯示名稱、簡短說明、預設提示及呼叫政策。   |
| `i-have-adhd/LICENSE`            | 原專案的完整 MIT 授權條款及原作者著作權聲明。              |

此公開包刻意採用 `allow_implicit_invocation: true`（沿用上游 0.1.0；上游 0.2.0 已改為 `false`），並移除格式驗證器不接受的 `disable-model-invocation` 檔頭欄位；差異見 [REFERENCES.md](./REFERENCES.md)。

### 來源與授權

| 項目      | 資訊                                                                     |
| ------- | ---------------------------------------------------------------------- |
| 原作者     | Ayoub Ghriss                                                           |
| 原始專案    | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd)            |
| 回覆正文來源 | [0.2.0](https://github.com/ayghri/i-have-adhd/blob/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d/package.json)（`7680ceb`；與 0.1.0 正文相同） |
| 檔頭 metadata 與呼叫設定來源 | [0.1.0 時期版本](https://github.com/ayghri/i-have-adhd/tree/9a7e1f5ea634c83bb66d49dbb563163fd0a854dc/skills/i-have-adhd)（`9a7e1f5`）；上游於 2026-08-06 的 [`dfb0c83`](https://github.com/ayghri/i-have-adhd/commit/dfb0c837570bc6874790cacf0df4bd4a4c257d58) 改為只能手動啟用 |
| 授權      | [MIT License](https://github.com/ayghri/i-have-adhd/blob/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d/LICENSE) |

MIT License 允許使用、複製、修改、發布及重新散布。本安裝包保留完整的原作者著作權聲明與 MIT 授權條款。

這是依照我的 ChatGPT Work 使用需求整理的修改版本，不是原作者發布的官方安裝包。

### 主要修改

1. 2026-12-02 同步目前 Work 的回覆正文，與固定上游 0.2.0 的正文相同。
2. 描述、Hermes metadata 與 `allow_implicit_invocation: true` 沿用上游 0.1.0（`9a7e1f5`），不是 0.2.0 的設定；這是我刻意保留、讓模型可自行判斷是否啟用的選擇。公開包另省略不受支援的 `disable-model-invocation` 檔頭欄位。
3. 不帶出圖示及其欄位、宿主產品清單與 Work 不使用的 Gemini 設定。
4. 保留 Ayoub Ghriss 的完整 MIT 聲明，新增固定來源連結與逐檔雜湊。
5. 這是公開包同步；未修改已安裝技能，未升級到新上游版，也未重新上傳驗證匯入。

### 隱私與安全

公開檔案及安裝包皆不包含：

* API 金鑰、密碼或其他憑證
* 私人電腦路徑
* 個人對話紀錄
* 與 ChatGPT Work 無關的設定

### 免責聲明

這是獨立整理及維護的第三方修改版本，不是 OpenAI 官方專案，也不代表 OpenAI 或原作者的認可或背書。

---

## English

### About This Skill

This is a third-party Skill that I adapted and actively use in ChatGPT Work.

It changes how ChatGPT presents responses so they are easier to read and act on. Its purpose is not merely to shorten responses, but to reduce the difficulty of starting tasks, remembering the current state, and completing multi-step work.

This is a response-formatting and workflow aid. It is not a medical diagnosis or treatment tool.

### My Purpose

I mainly use this Skill for project planning, troubleshooting, learning new material, and completing multi-step tasks.

It instructs ChatGPT to:

1. Lead with the next action that can be performed immediately.
2. Organize multi-step work into clearly numbered steps.
3. Restate the current state, time estimate, and completed progress in later responses.
4. Suppress unrelated tangents and explain errors and fixes directly.
5. End with one concrete next step while avoiding unnecessary introductions and closing pleasantries.

### My Installation Method

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) and copy its full contents.
2. Paste it into a **ChatGPT Work conversation in your own account** and submit it as an installation request.
3. Check the returned personal skill link and persistence status, then confirm I Have ADHD in your Skills selector; refresh the Skills page if necessary.

You do not need to download the ZIP to your own computer first. Work needs personal-skill installation and GitHub/network access. The prompt stops on an existing same-named skill instead of updating or overwriting it. A downloaded file or an unsupported success statement is not a persistent installation.

If the required Work capabilities are unavailable, you can download [`i-have-adhd.zip`](./i-have-adhd.zip) and use your account's skill import entry. Availability and UI vary by account. A separate-account first installation has not been demonstrated; packaging checks are not an installation guarantee.

### My Usage

1. In the ChatGPT Work conversation where I need it, I explicitly invoke the Skill through the Skill selector or with `@I Have ADHD`. The model may also activate it on its own when it judges it appropriate (see below).
2. After invoking it, I give ChatGPT the task I want to complete.
3. The Skill instructs ChatGPT to continue using the ADHD-friendly format for the remainder of the same conversation.
4. To stop it, I enter `stop adhd mode` or `normal mode`.

**Invocation differs from upstream:** the original author made the skill explicit-only in 0.2.0 (`allow_implicit_invocation: false` plus `disable-model-invocation: true` in `SKILL.md`). I deliberately keep the 0.1.0-era `allow_implicit_invocation: true` so the model can decide whether to activate it, and omit the unsupported `disable-model-invocation` key for Work installation compatibility. This version may therefore activate without explicit invocation and stay on for the rest of the conversation until `stop adhd mode` or `normal mode`. Response-rule text is unchanged. Explicit selection remains available.

### Repository Files

Attribution, the exact upstream license and file hashes are also readable as [REFERENCES.md](./REFERENCES.md), [LICENSE](./LICENSE), and [PACKAGE-MANIFEST.json](./PACKAGE-MANIFEST.json).

| File              | Purpose                                                                                              |
| ----------------- | ---------------------------------------------------------------------------------------------------- |
| `README.md`       | Documents my purpose, installation method, usage, file structure, source, license, and main changes. |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | One bilingual installation task to paste into your own ChatGPT Work for download and persistent installation. |
| `i-have-adhd.zip` | The Skill installation package that can be uploaded directly to ChatGPT Work.                        |

### Files Inside the ZIP

The archive also includes REFERENCES.md for attribution and packaging differences, and PACKAGE-MANIFEST.json for per-file SHA-256 hashes.

| File                             | Purpose                                                                                                    |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `i-have-adhd/SKILL.md`           | Contains the core instructions, persistence behavior, ADHD-friendly response principles, and output rules. |
| `i-have-adhd/agents/openai.yaml` | Defines the ChatGPT Work display name, short description, default prompt, and invocation policy.           |
| `i-have-adhd/LICENSE`            | Contains the complete upstream MIT License and original copyright notice.                                  |

The UI policy deliberately uses allow_implicit_invocation: true (from upstream 0.1.0; upstream 0.2.0 uses false). The public SKILL.md also omits the unsupported disable-model-invocation frontmatter key; see REFERENCES.md for the packaging difference.

### Source and License

| Item                  | Information                                                            |
| --------------------- | ---------------------------------------------------------------------- |
| Original author       | Ayoub Ghriss                                                           |
| Upstream project      | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd)            |
| Response-rule body source | [0.2.0](https://github.com/ayghri/i-have-adhd/blob/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d/package.json) (`7680ceb`; identical to the 0.1.0 body) |
| Frontmatter metadata and invocation source | [0.1.0-era revision](https://github.com/ayghri/i-have-adhd/tree/9a7e1f5ea634c83bb66d49dbb563163fd0a854dc/skills/i-have-adhd) (`9a7e1f5`); upstream switched to explicit-only in [`dfb0c83`](https://github.com/ayghri/i-have-adhd/commit/dfb0c837570bc6874790cacf0df4bd4a4c257d58) on 2026-08-06 |
| License               | [MIT License](https://github.com/ayghri/i-have-adhd/blob/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d/LICENSE) |

The MIT License permits use, copying, modification, publication, and redistribution. This installation package retains the complete original copyright notice and MIT License terms.

This is a modified package prepared for my ChatGPT Work usage. It is not an official installation package published by the original author.

### Main Changes

1. Synchronizes the current Work response-rule body on 2026-12-02; the body matches pinned upstream 0.2.0.
2. Keeps the description, Hermes metadata and allow_implicit_invocation: true from upstream 0.1.0 (`9a7e1f5`), not the 0.2.0 settings. This is a deliberate choice so the model can decide whether to activate the skill. Also omits the unsupported disable-model-invocation frontmatter key.
3. Omits unverified icons, their metadata, host product lists and the Work-unrelated Gemini configuration.
4. Retains Ayoub Ghriss’s complete MIT notice and adds pinned attribution and file hashes.
5. Updates the public package without changing the installed skill, upgrading upstream, or claiming a fresh import test.

### Privacy and Safety

The public files and installation package do not contain:

* API keys, passwords, or other credentials
* Private computer paths
* Personal conversation records
* Settings unrelated to ChatGPT Work

### Disclaimer

This is an independently prepared and maintained third-party modification. It is not an official OpenAI project and is not affiliated with or endorsed by OpenAI or the original author.
