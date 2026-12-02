# llm-council

> 適用於 ChatGPT Work，以 GPT 子代理完成五方獨立初審、匿名交叉評議與證據導向整合，檢查計畫、規格、課程報告及其他待審內容。
>
> A ChatGPT Work skill for five independent GPT reviews, anonymous cross-review and evidence-grounded synthesis of plans, specifications, course reports and other proposals.

[← 返回 Work 技能清單／Back to Work skills](../README.md)

[下載／Download llm-council.zip](./llm-council.zip)

顯示名稱／Display name：**LLM Council｜五方評議**

版本／Version：`Work snapshot 2026-12-01`

SHA-256 (`llm-council.zip`)：

```text
2893b44281b618c87432a21be6daea84b518e531ce78aa1a15da988fa8ccc3e3
```

---

## 繁體中文

### 關於這個 Skill

這是參考 LLM Council 方法與五種思考視角後，依照我的 Work 使用需求重新撰寫的技能。它的任務是找出會影響結果的盲點、保留已做對的設計，並提出有來源、有修正方式且能驗證的建議。

完整流程是五次獨立初審、五次新的獨立複審，再由主代理整合。五種角度不代表五家模型或五名真人專家；目前使用當次 Work 可用的 GPT 子代理。

### 我的用途

1. 檢查計畫書的目標、假設、資源、期限與失敗條件。
2. 檢查規格書的需求、依賴、邊界情況及驗收方式。
3. 依課程與領域檢查報告的證據、推論、數字、引用及可理解性。
4. 比較替代方案的收益、成本、成立條件與犧牲。
5. 對修訂稿沿用問題編號，追蹤已解決、部分解決、仍未解決與新問題。

### 我的安裝方式

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt)，複製整份內容。
2. 貼到**你自己帳號的 ChatGPT Work 對話**並送出，要求它依照 prompt 安裝。
3. 安裝回覆應提供你自己帳號的技能連結及保存狀態；回到技能選單確認「LLM Council｜五方評議」，必要時刷新技能頁。

這個方式不要求先下載 ZIP 到自己的電腦。Work 必須具備個人技能安裝與 GitHub／網路讀取能力；遇到同名技能時會停止，不會直接更新或覆寫。只有下載檔案或回覆「已安裝」不代表正式保存。

如果目前 Work 缺少必要能力，也可下載 [`llm-council.zip`](./llm-council.zip)，透過帳號提供的技能匯入入口安裝。不同帳號的入口及能力可能不同；跨帳號首次安裝尚未完成實測，不把封裝檢查寫成安裝保證。

### 我的使用方式

1. 在 Work 選取「LLM Council｜五方評議」，或要求使用 `llm-council`。
2. 提供完整文件及已知限制，例如評分規準、期限、預算或指定範圍。
3. 說明只要審查，或也要依結論修改文件。
4. 檢查回覆揭露的實際初審／複審數量、來源範圍與未決問題，再針對最重要問題修正。

範例：「用五方評議檢查這份專題規格書，找出會阻塞驗收的問題，給來源位置、具體修改與驗證方式。沒有數據的地方標成待確認。」

五個角色為挑戰者、第一原理思考者、機會探索者、外部觀察者與執行者。完整模式通常需要 10 個子代理任務加一次整合，會比一般回答耗用更多時間與額度。

本包保留 `allow_implicit_invocation: true`；一般摘要或小幅潤飾不應被自動擴張為完整評議。沒有子代理能力時，必須標示未完整完成，不能用角色扮演冒充獨立評議。

### 目前版本與驗證範圍

本包是 2026-12-01 的 Work 內容快照。核心指令及三份參考文件與 Work 來源逐位元組相同；本次通過來源技能結構、封裝雜湊、相對連結、呼叫政策與隱私字串檢查。

這次發布沒有重新執行五次初審加五次複審，也沒有把封裝檢查宣稱為評議品質測試。完整模式依賴當次環境提供原生子代理、新上下文與足夠配額；名額不足可分批，能力缺失則必須揭露。

目前不接入 Claude、Gemini 或 OpenRouter，也不包含外部模型 API 金鑰設定。多位 GPT 評議者仍可能共享偏誤；評議不能替代實驗、實測或專業認證。新 ZIP 未以另一個帳號重新上傳安裝。

### Repository 中的檔案

| 檔案 | 作用 |
|---|---|
| `README.md` | 中英文用途、安裝、使用、版本、限制、檔案及來源說明。 |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | 中文與英文是同一次安裝任務；複製全文到自己的 GPT Work，要求下載並正式安裝。 |
| `llm-council.zip` | 本次可上傳的 Work 技能包。 |
| `LICENSE` | 與包內相同的 MIT License。 |
| `REFERENCES.md` | 可直接在 GitHub 閱讀的來源、版本與授權界線。 |
| `PACKAGE-MANIFEST.json` | 與包內相同的逐檔雜湊及封裝差異。 |

### ZIP 中的檔案

| 檔案 | 作用 |
|---|---|
| `llm-council/LICENSE` | 獨立撰寫內容的完整 MIT License。 |
| `llm-council/PACKAGE-MANIFEST.json` | 套件檔案雜湊與公開封裝差異；不對自身計算雜湊。 |
| `llm-council/REFERENCES.md` | 來源、作者／發布者、版本、參考關係與授權邊界。 |
| `llm-council/SKILL.md` | 核心工作流程、觸發情境、證據與交付規則。 |
| `llm-council/agents/openai.yaml` | 顯示名稱、簡短說明、既有預設提示及呼叫政策。 |
| `llm-council/references/domain-lenses.md` | 計畫、規格與不同學術領域的審查重點。 |
| `llm-council/references/output-contract.md` | 問題定位、分級、修正、驗證及未決分歧的交付格式。 |
| `llm-council/references/roles-and-prompts.md` | 五種角色、初審與新上下文複審的提示。 |

### 來源與授權

需求與維護：**junru-norple**；與 **ChatGPT 協作撰寫**。這是依需求獨立撰寫的 Work 實作；參考概念、直接改編及第三方授權的界線依下列記錄。

方法源流包括 [Andrej Karpathy 的 LLM Council](https://github.com/karpathy/llm-council)、[aiwithremy 發布、README 署名 Ole Lehmann 的五顧問版本](https://github.com/aiwithremy/claude-skills-llm-council)，以及曾比較的 [tonypalmisano Codex 版本](https://github.com/tonypalmisano/codex-skills-llm-council)。

上述三個專案在本次核對版本均未找到明確授權檔，因此只標示概念參考，不附其原始提示、程式或範例。本包的繁體中文工作規則、證據要求、領域清單及提示是獨立撰寫內容，採 [MIT License](./LICENSE)。具體固定版本、參考關係與未採用項列在 [REFERENCES.md](./REFERENCES.md)。

### 主要整合與調整

1. 以目前可用的 GPT 原生子代理執行，兩輪都要求新的獨立上下文；不硬編碼模型版本。
2. 給每位評議者可讀原文與相同限制，避免只給主代理的結論。
3. 匿名複審回到證據判斷，不依票數選贏家，不強迫每位製造缺點。
4. 加入來源定位、影響分級、修正與驗證，以及不同領域報告的檢查方式。
5. 本次公開封裝補來源、授權與雜湊清單，省略授權未明的安裝圖示及相關平台欄位；沒有改寫目前核心流程。

### 隱私與安全

公開包不含私人對話、書籍或研究原件、帳號憑證、個人電腦路徑及任務資料庫。範例是一般使用示例，沒有公開個人專案內容。使用時仍須按資料授權選擇可讀來源與外部服務；安裝技能不等於同意把全部資料交給第三方。

### 免責聲明

這是獨立維護的社群技能，不是 OpenAI 或參考專案作者的官方產品，也不表示其認可或背書。技能指令與程式檢查不能保證每個模型、帳號、資料格式或任務都會成功；重要結論與交付應依實際證據驗證。

---

## English

### About This Skill

This independently written Work skill draws on the council method and five thinking perspectives. It identifies consequential blind spots, preserves sound decisions and proposes changes that have evidence and a verification method.

A complete run consists of five initial reviews, five fresh-context cross-reviews and synthesis by the main agent. These are five perspectives, not five model vendors or human experts. The current implementation uses the GPT subagents available in the session.

### My Purpose

1. Review a plan’s goals, assumptions, resources, schedule and failure conditions.
2. Check specifications for requirements, dependencies, edge cases and acceptance criteria.
3. Review reports using appropriate disciplinary criteria for evidence, reasoning and clarity.
4. Compare alternatives with their costs, conditions and trade-offs.
5. Track resolved, partly resolved, unresolved and new findings across revisions.

### My Installation Method

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) and copy its full contents.
2. Paste it into a **ChatGPT Work conversation in your own account** and submit it as an installation request.
3. Check the returned personal skill link and persistence status, then confirm LLM Council｜五方評議 in your Skills selector; refresh the Skills page if necessary.

You do not need to download the ZIP to your own computer first. Work needs personal-skill installation and GitHub/network access. The prompt stops on an existing same-named skill instead of updating or overwriting it. A downloaded file or an unsupported success statement is not a persistent installation.

If the required Work capabilities are unavailable, you can download [`llm-council.zip`](./llm-council.zip) and use your account's skill import entry. Availability and UI vary by account. A separate-account first installation has not been demonstrated; packaging checks are not an installation guarantee.

### My Usage

1. Select the council skill or explicitly request `llm-council`.
2. Provide the actual document and relevant constraints or grading criteria.
3. Specify whether the task is review only or includes revision.
4. Check the disclosed review counts, source coverage and unresolved issues before acting on the highest-impact finding.

Example: “Review this project specification with the council. Identify acceptance blockers with source locations, concrete edits and verification methods. Mark missing evidence as unresolved.”

The five lenses are Challenger, First Principles Thinker, Opportunity Explorer, Outside Reader and Executor. A full run normally uses ten subagent tasks plus synthesis and costs more time and quota than one response.

The existing implicit-invocation policy is preserved, but ordinary summaries and minor edits should not become full council runs. If subagents are unavailable, an incomplete or single-agent review must be labeled honestly.

### Current Version and Validation Scope

This is the Work snapshot dated 2026-12-01. The core instructions and three reference documents are byte-identical to the Work source. Structure, hashes, relative links, invocation policy and privacy checks passed.

This publication did not rerun the complete five-plus-five review or claim a new review-quality result. Full execution depends on native subagents, fresh contexts and sufficient quota in the actual session. Limited concurrency can be handled in batches; missing capability must be disclosed.

No Claude, Gemini or OpenRouter integration or API key setup is included. GPT reviewers may share biases, and agreement is not experimental validation or professional certification. The ZIP was not reinstalled through a second account.

### Repository Files

| File | Purpose |
|---|---|
| `README.md` | Bilingual purpose, installation, usage, version, limitations, files and provenance. |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | One bilingual installation task to paste into your own ChatGPT Work for download and persistent installation. |
| `llm-council.zip` | The uploadable Work skill package. |
| `LICENSE` | The same MIT License included in the package. |
| `REFERENCES.md` | Sources, checked revisions and licensing boundaries readable on GitHub. |
| `PACKAGE-MANIFEST.json` | The same per-file hashes and packaging differences as in the ZIP. |

### Files Inside the ZIP

| File | Purpose |
|---|---|
| `llm-council/LICENSE` | Full MIT License for independently written content. |
| `llm-council/PACKAGE-MANIFEST.json` | Per-file hashes and publication changes; excludes its own hash. |
| `llm-council/REFERENCES.md` | Sources, credit, checked revisions, relationships and licensing boundaries. |
| `llm-council/SKILL.md` | Core workflow, routing, evidence and delivery rules. |
| `llm-council/agents/openai.yaml` | Display name, description, existing default prompt and invocation policy. |
| `llm-council/references/domain-lenses.md` | Checks for plans, specifications and different disciplines. |
| `llm-council/references/output-contract.md` | Findings, priorities, fixes, verification and unresolved disagreements. |
| `llm-council/references/roles-and-prompts.md` | Five lenses and prompts for initial and fresh-context cross-review. |

### Sources and License

Requirements and maintenance: **junru-norple**, with **ChatGPT-assisted writing**. This is an independently written Work implementation; conceptual references, adaptations and third-party licensing boundaries are recorded below.

The conceptual lineage includes [Andrej Karpathy’s LLM Council](https://github.com/karpathy/llm-council), [the five-advisor skill published by aiwithremy and credited to Ole Lehmann](https://github.com/aiwithremy/claude-skills-llm-council), and [tonypalmisano’s Codex adaptation](https://github.com/tonypalmisano/codex-skills-llm-council).

No explicit license file was found in those three checked revisions. They are credited as conceptual references; their prompts, code and examples are not bundled. The independently written Work rules, evidence requirements, domain checks and prompts use the [MIT License](./LICENSE). Pinned revisions and boundaries are in [REFERENCES.md](./REFERENCES.md).

### Main Integrations and Adjustments

1. Uses available native GPT subagents with fresh contexts in both rounds and no hardcoded model version.
2. Supplies original evidence and common constraints rather than only the main agent’s conclusions.
3. Evaluates anonymous reviews by evidence, without majority voting or manufactured defects.
4. Adds source locations, impact priorities, concrete fixes, verification and domain-sensitive checks.
5. Publication adds provenance, licensing and hashes and omits unverified installation icons and host metadata; the current core workflow is unchanged.

### Privacy and Safety

The public package contains no private conversations, source books or research files, credentials, personal computer paths or task databases. Usage examples are generic. Actual tasks must respect data access and sharing authorization; installing a skill does not authorize sending all material to external services.

### Disclaimer

This is an independently maintained community skill, not an official product or endorsement from OpenAI or the referenced authors. Instructions and package checks cannot guarantee success for every model, account, input or task. Verify consequential conclusions and deliverables against actual evidence.
