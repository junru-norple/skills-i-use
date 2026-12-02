# research-poster-studio

> 適用於 ChatGPT Work，從單篇論文到大量混合研究資料，分批整理可追溯證據，優先使用 Canva 製作、檢查及修改適合紙張尺寸的可編輯研究海報。
>
> A ChatGPT Work skill that turns papers and mixed research collections into traceable evidence and editable, size-appropriate research posters, with Canva as the preferred design tool.

[← 返回 Work 技能清單／Back to Work skills](../README.md)

[下載／Download research-poster-studio.zip](./research-poster-studio.zip)

顯示名稱／Display name：**研究海報工作室**

版本／Version：`2.0 / publication snapshot 2026-12-01`

SHA-256 (`research-poster-studio.zip`)：

```text
e5e68abbddc17ca4b9b5895995c0c613f1089fb499ce55ad000a3590f39f414d
```

---

## 繁體中文

### 關於這個 Skill

這是我為大專專題、研究成果展及跨領域課程成果製作的技能，依使用需求與多個公開研究／工具的機制比較撰寫。它處理的工作從資料盤點、數據分析、內容取捨到版面、成品檢查與修訂。

Canva 是優先工具；實際能否建立可編輯設計、設定尺寸、讀回或匯出，依當次已連接工具決定。版面依尺寸、內容與觀看距離設計，不鎖定三欄、四個數字卡或同一套色票。

### 我的用途

1. 整理單篇論文、多份報告、實驗表格、圖片與研究筆記。
2. 對大量來源建立可接續的盤點、索引、檢索與證據紀錄。
3. 從原始數據計算圖表需要的結果，保留條件、單位、反例與限制。
4. 依紙張尺寸重整內容與版面，優先交付可編輯 Canva；必要時依可用能力輔以 PPTX、HTML/SVG 或 PDF。
5. 讀回實際成品、核對事實與可讀性，依回饋修訂到使用者確認具體版本。

### 我的安裝方式

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt)，複製整份內容。
2. 貼到**你自己帳號的 ChatGPT Work 對話**並送出，要求它依照 prompt 安裝。
3. 安裝回覆應提供你自己帳號的技能連結及保存狀態；回到技能選單確認「研究海報工作室」，必要時刷新技能頁。

這個方式不要求先下載 ZIP 到自己的電腦。Work 必須具備個人技能安裝與 GitHub／網路讀取能力；遇到同名技能時會停止，不會直接更新或覆寫。只有下載檔案或回覆「已安裝」不代表正式保存。

如果目前 Work 缺少必要能力，也可下載 [`research-poster-studio.zip`](./research-poster-studio.zip)，透過帳號提供的技能匯入入口安裝。不同帳號的入口及能力可能不同；跨帳號首次安裝尚未完成實測，不把封裝檢查寫成安裝保證。

### 我的使用方式

1. 在 Work 選取「研究海報工作室」，或要求使用 `research-poster-studio`。
2. 提供可存取的資料與用途，例如研究成果展、受眾、紙張寬高及單位。
3. 說明是否必須 Canva 可編輯，以及主辦方、印刷或內容限制。
4. 檢查實際預覽或設計連結，提出修改並確認定稿版本。

範例：「使用研究海報工作室，整合這兩份已提供的資料集合，製作 A1 直式的大專成果展海報，Canva 可編輯；主要結果必須能回查來源。」

本包保留 `allow_implicit_invocation: true`。Work 只能處理當次實際可讀的附件或連接來源；輸入電腦資料夾路徑不會自動授予本機存取權。來源資料與任務資料庫應放在任務儲存位置，不放入全域技能。

大量資料先盤點、分批擷取與分析，再選取有證據的海報內容；不是把全部資料一次送進模型。Canva、模型與其他付費工具可能另有額度與費用，安裝本包不包含那些服務。

### 目前版本與驗證範圍

核心版本為 `2.0`，公開封裝快照為 2026-12-01。本次重跑 `scripts/smoke_test.py`，**18 組離線整合檢查通過**，涵蓋來源隔離、分批接續、檢索、修改／刪除失效、快照、描述統計及定稿條件。另核對核心位元組、封裝與來源文件。

包內原有 `references/validation.md` 保留先前 23 組功能情境、128 MiB／512 檔案批次、100 萬列 CSV 與兩個代理任務的紀錄。本次只重跑上述 18 組；沒有把其餘歷史測試說成重新執行。

**尚未驗證：TB 規模全量處理、Windows/macOS、Canva 建立到匯出的完整流程、OCR、語意召回率、印刷打樣及真人讀者品質。** 沒有最佳布局、零遺漏或得獎保證。Docling、DuckDB、向量搜尋與影音轉錄是可選接入方向，沒有隨此包安裝。新 ZIP 未以另一個帳號重新上傳安裝。

### Repository 中的檔案

| 檔案 | 作用 |
|---|---|
| `README.md` | 中英文用途、安裝、使用、版本、限制、檔案及來源說明。 |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | 中文與英文是同一次安裝任務；複製全文到自己的 GPT Work，要求下載並正式安裝。 |
| `research-poster-studio.zip` | 本次可上傳的 Work 技能包。 |
| `LICENSE` | 與包內相同的 MIT License。 |
| `REFERENCES.md` | 可直接在 GitHub 閱讀的來源、版本與授權界線。 |
| `PACKAGE-MANIFEST.json` | 與包內相同的逐檔雜湊及封裝差異。 |

### ZIP 中的檔案

| 檔案 | 作用 |
|---|---|
| `research-poster-studio/LICENSE` | 獨立撰寫內容的完整 MIT License。 |
| `research-poster-studio/PACKAGE-MANIFEST.json` | 套件檔案雜湊與公開封裝差異；不對自身計算雜湊。 |
| `research-poster-studio/REFERENCES.md` | 來源、作者／發布者、版本、參考關係與授權邊界。 |
| `research-poster-studio/SKILL.md` | 核心工作流程、觸發情境、證據與交付規則。 |
| `research-poster-studio/agents/openai.yaml` | 顯示名稱、簡短說明、既有預設提示及呼叫政策。 |
| `research-poster-studio/references/canva.md` | Canva 製作、讀回、修改與儲存流程。 |
| `research-poster-studio/references/data-routing.md` | 文件、數據、掃描、影音及外部解析的路由。 |
| `research-poster-studio/references/evidence.md` | 來源與主張對應、圖表、數字及引用規則。 |
| `research-poster-studio/references/large-corpus.md` | 大量資料的可接續處理、檢索與覆蓋界線。 |
| `research-poster-studio/references/layout-and-quality.md` | 尺寸適配、閱讀順序、字級、圖表與視覺品質。 |
| `research-poster-studio/references/manifest.md` | 任務、來源、主張、檢查與定稿狀態的資料格式。 |
| `research-poster-studio/references/research-basis.md` | 設計時的研究比較、採用理由與未採用項。 |
| `research-poster-studio/references/review-and-completion.md` | 事實、視覺、讀者問答與使用者驗收。 |
| `research-poster-studio/references/tools-and-portability.md` | 依實際環境選 Canva 或輔助工具，不假設跨環境能力相同。 |
| `research-poster-studio/references/validation.md` | v2.0 的既有實測範圍、結果與尚未驗證能力。 |
| `research-poster-studio/scripts/corpus.py` | 來源盤點、批次索引、字面檢索、失效管理與快照。 |
| `research-poster-studio/scripts/poster_preflight.py` | 幾何換算與任務紀錄一致性檢查。 |
| `research-poster-studio/scripts/smoke_test.py` | 18 組不接觸外部服務的離線整合檢查。 |
| `research-poster-studio/scripts/table_profile.py` | CSV/TSV 串流描述統計、缺值與取樣範圍。 |

### 來源與授權

需求與維護：**junru-norple**；與 **ChatGPT 協作撰寫**。這是依需求獨立撰寫的 Work 實作；參考概念、直接改編及第三方授權的界線依下列記錄。

本技能的流程與程式為獨立撰寫；研究參考包括 Paper2Poster、Skill2Poster、posterskill、Docling、DuckDB，以及 Typst／可編輯 PPTX 的候選方向。每項的作者或發布者、固定版本、授權、採用概念與未包含內容，完整列在 [REFERENCES.md](./REFERENCES.md)。

Paper2Poster、Docling 與 DuckDB 的已核對程式授權為 MIT；simple-research-poster 官方套件頁標示 MIT-0。其他部分候選沒有明確再散布授權，只提供來源與概念比較，不附其 Skill 原文、程式、模板、圖片或範例資料。

本包獨立內容採 [MIT License](./LICENSE)，不替第三方資料重新授權。PyMuPDF 的 AGPL／商業授權與外部服務條款另行適用。

### 主要整合與調整

1. 從單篇論文延伸到多來源與持續更新資料，加入任務清單、分批索引、檢索、版本失效及快照。
2. 將文件、數據、掃描與影音分流，區分內建處理與需要外部工具的路徑。
3. 以尺寸、受眾與證據取捨決定布局，不沿用參考專案的固定版型。
4. 將已產生草稿、已檢查、等待使用者確認與已定稿分開；畫面檢查不能由程式紀錄取代。
5. 本次公開封裝補來源、授權與雜湊清單，省略授權未明的安裝圖示及相關平台欄位；保留 v2.0 核心與歷史驗證文件。

### 隱私與安全

公開包不含私人對話、書籍或研究原件、帳號憑證、個人電腦路徑及任務資料庫。範例是一般使用示例，沒有公開個人專案內容。使用時仍須按資料授權選擇可讀來源與外部服務；安裝技能不等於同意把全部資料交給第三方。

### 免責聲明

這是獨立維護的社群技能，不是 OpenAI 或參考專案作者的官方產品，也不表示其認可或背書。技能指令與程式檢查不能保證每個模型、帳號、資料格式或任務都會成功；重要結論與交付應依實際證據驗證。

---

## English

### About This Skill

I created this skill for university projects, research exhibitions and course outcomes, informed by practical requirements and comparisons of public research and tools. It covers inventory, analysis, content selection, layout, artifact inspection and revision.

Canva is preferred, while actual editing, dimension control, read-back and export depend on the connected tools. Layout is adapted to size, content and viewing distance instead of imposing fixed columns, cards or colors.

### My Purpose

1. Organize papers, reports, experiment tables, images and research notes.
2. Maintain resumable inventory, indexing, retrieval and evidence records for larger collections.
3. Calculate chart inputs from source data while preserving units, conditions, contrary results and limitations.
4. Rework content and layout for the paper size, preferring editable Canva and using available PPTX, HTML/SVG or PDF support when necessary.
5. Inspect the actual artifact, verify evidence and readability, and revise until the user accepts a specific version.

### My Installation Method

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) and copy its full contents.
2. Paste it into a **ChatGPT Work conversation in your own account** and submit it as an installation request.
3. Check the returned personal skill link and persistence status, then confirm 研究海報工作室 in your Skills selector; refresh the Skills page if necessary.

You do not need to download the ZIP to your own computer first. Work needs personal-skill installation and GitHub/network access. The prompt stops on an existing same-named skill instead of updating or overwriting it. A downloaded file or an unsupported success statement is not a persistent installation.

If the required Work capabilities are unavailable, you can download [`research-poster-studio.zip`](./research-poster-studio.zip) and use your account's skill import entry. Availability and UI vary by account. A separate-account first installation has not been demonstrated; packaging checks are not an installation guarantee.

### My Usage

1. Select Research Poster Studio in Work or explicitly request `research-poster-studio`.
2. Supply accessible material, audience, purpose and paper dimensions with units.
3. State whether editable Canva is required and provide organizer or print constraints.
4. Review the actual preview or design link, request changes and accept a specific version.

Example: “Use Research Poster Studio to combine these two supplied research collections into an editable A1 portrait Canva poster for a university exhibition. Every main result must be traceable.”

The current implicit-invocation policy is preserved. Work can only use accessible attachments or connected sources; typing a local path does not grant computer access. Keep task data and databases outside the global skill.

Large jobs use inventory, bounded extraction and analysis before selecting evidence for design. They do not load an entire corpus into one prompt. Canva and other services may require separate accounts, quotas or payments.

### Current Version and Validation Scope

The core version is `2.0`; the publication snapshot is dated 2026-12-01. This publication reran `scripts/smoke_test.py`: **18 offline integration checks passed**, covering task isolation, batching, retrieval, stale/deleted source handling, snapshots, statistics and acceptance gates. Core bytes, package integrity and provenance were also checked.

The existing validation document retains earlier records for 23 functional scenarios, a 128 MiB/512-file batch, a million-row CSV and two agent task scenarios. Only the 18 portable checks were rerun for this publication.

**Not validated:** TB-scale complete processing, Windows/macOS, a complete Canva create-to-export workflow, OCR, semantic recall, print proofs or human reader quality. No optimal-layout, zero-omission or prize guarantee is made. Docling, DuckDB, vector search and transcription are optional routes, not bundled integrations. The ZIP was not reinstalled through a second account.

### Repository Files

| File | Purpose |
|---|---|
| `README.md` | Bilingual purpose, installation, usage, version, limitations, files and provenance. |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | One bilingual installation task to paste into your own ChatGPT Work for download and persistent installation. |
| `research-poster-studio.zip` | The uploadable Work skill package. |
| `LICENSE` | The same MIT License included in the package. |
| `REFERENCES.md` | Sources, checked revisions and licensing boundaries readable on GitHub. |
| `PACKAGE-MANIFEST.json` | The same per-file hashes and packaging differences as in the ZIP. |

### Files Inside the ZIP

| File | Purpose |
|---|---|
| `research-poster-studio/LICENSE` | Full MIT License for independently written content. |
| `research-poster-studio/PACKAGE-MANIFEST.json` | Per-file hashes and publication changes; excludes its own hash. |
| `research-poster-studio/REFERENCES.md` | Sources, credit, checked revisions, relationships and licensing boundaries. |
| `research-poster-studio/SKILL.md` | Core workflow, routing, evidence and delivery rules. |
| `research-poster-studio/agents/openai.yaml` | Display name, description, existing default prompt and invocation policy. |
| `research-poster-studio/references/canva.md` | Canva creation, read-back, revision and saving. |
| `research-poster-studio/references/data-routing.md` | Routing for documents, data, scans, media and external parsing. |
| `research-poster-studio/references/evidence.md` | Source-to-claim mapping, figures, quantities and citations. |
| `research-poster-studio/references/large-corpus.md` | Resumable corpus processing, retrieval and coverage boundaries. |
| `research-poster-studio/references/layout-and-quality.md` | Size adaptation, reading order, type, figures and visual quality. |
| `research-poster-studio/references/manifest.md` | Task, source, claim, check and acceptance data schema. |
| `research-poster-studio/references/research-basis.md` | Existing research rationale and excluded approaches. |
| `research-poster-studio/references/review-and-completion.md` | Fact, visual and reader-question checks and user acceptance. |
| `research-poster-studio/references/tools-and-portability.md` | Capability-based tool selection without assuming environment parity. |
| `research-poster-studio/references/validation.md` | Historical v2.0 validation scope, results and limitations. |
| `research-poster-studio/scripts/corpus.py` | Inventory, bounded indexing, literal retrieval, invalidation and snapshots. |
| `research-poster-studio/scripts/poster_preflight.py` | Geometry conversion and task-record consistency checks. |
| `research-poster-studio/scripts/smoke_test.py` | Eighteen offline integration checks without external services. |
| `research-poster-studio/scripts/table_profile.py` | Streaming CSV/TSV descriptive statistics, exclusions and sampling scope. |

### Sources and License

Requirements and maintenance: **junru-norple**, with **ChatGPT-assisted writing**. This is an independently written Work implementation; conceptual references, adaptations and third-party licensing boundaries are recorded below.

The workflow and scripts are independently written. Research references include Paper2Poster, Skill2Poster, posterskill, Docling, DuckDB and optional Typst/editable-PPTX approaches. [REFERENCES.md](./REFERENCES.md) records each author or publisher, pinned revision, license, adopted concept and excluded implementation.

The checked Paper2Poster, Docling and DuckDB code licenses are MIT; the official simple-research-poster package page lists MIT-0. Candidates without an explicit redistribution grant are linked for conceptual comparison only. Their original skills, code, templates, images and data are not bundled.

The [MIT License](./LICENSE) applies to this package’s independent content, not third-party materials. PyMuPDF licensing and external service terms remain separate.

### Main Integrations and Adjustments

1. Extends the workflow to multiple and changing sources with a corpus ledger, batching, retrieval, invalidation and snapshots.
2. Routes documents, data, scans and media according to implemented or externally required capabilities.
3. Chooses layout by dimensions, audience and evidence rather than adopting a reference project’s fixed template.
4. Separates drafts, inspections, user review and acceptance; record validation does not replace visual inspection.
5. Publication adds provenance, licensing and hashes and omits unverified installation icons and host metadata while preserving the v2.0 core and historical validation record.

### Privacy and Safety

The public package contains no private conversations, source books or research files, credentials, personal computer paths or task databases. Usage examples are generic. Actual tasks must respect data access and sharing authorization; installing a skill does not authorize sending all material to external services.

### Disclaimer

This is an independently maintained community skill, not an official product or endorsement from OpenAI or the referenced authors. Instructions and package checks cannot guarantee success for every model, account, input or task. Verify consequential conclusions and deliverables against actual evidence.
