# read-long-books

> 適用於 ChatGPT Work，整合長短內容的翻譯、濃縮、機制教學、來源查證與主動補充，讓結論可以回查並看出證據界線。
>
> A ChatGPT Work skill for faithful translation, layered reading, concrete explanations, source checks and proactive teaching with traceable evidence.

[← 返回 Work 技能清單／Back to Work skills](../README.md)

[下載／Download read-long-books.zip](./read-long-books.zip)

顯示名稱／Display name：**閱讀、翻譯與深度理解**

版本／Version：`Work snapshot 2026-12-01`

SHA-256 (`read-long-books.zip`)：

```text
92a113ae73b4527a955c4a48411fcd4479f0b587ed0b4d082bac0741eb9e4d18
```

---

## 繁體中文

### 關於這個 Skill

這是我針對自己的閱讀與學習需求，透過 ChatGPT 協作撰寫並持續調整的技能。它由原本的「長書翻譯與濃縮」整合升級而來；技術名稱保留 `read-long-books`。

目標是讓我理解內容、點回原文核對，並知道哪些是作者的結果、哪些是推論、哪些還不能下結論。它也會主動補上理解所需的前置知識與來源已提到的解法，不只被動回答下一個問題。

### 我的用途

1. 將書籍、論文、報告或短文翻成自然的臺灣繁體中文。
2. 從長文件建立選讀地圖、章節導讀或濃縮內容，保留條件與限制。
3. 具體解釋技術機制、圖表與公式，指出我的理解哪裡需要修正。
4. 核對重要數字、引用、比較條件及結論，補上相關且會影響理解的資訊。
5. 在長任務中分開記錄已擷取、已讀、已翻譯、已整理與已核對的範圍。

### 我的安裝方式

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt)，複製整份內容。
2. 貼到**你自己帳號的 ChatGPT Work 對話**並送出，要求它依照 prompt 安裝。
3. 安裝回覆應提供你自己帳號的技能連結及保存狀態；回到技能選單確認「閱讀、翻譯與深度理解」，必要時刷新技能頁。

這個方式不要求先下載 ZIP 到自己的電腦。Work 必須具備個人技能安裝與 GitHub／網路讀取能力；遇到同名技能時會停止，不會直接更新或覆寫。只有下載檔案或回覆「已安裝」不代表正式保存。

如果目前 Work 缺少必要能力，也可下載 [`read-long-books.zip`](./read-long-books.zip)，透過帳號提供的技能匯入入口安裝。不同帳號的入口及能力可能不同；跨帳號首次安裝尚未完成實測，不把封裝檢查寫成安裝保證。

### 我的使用方式

1. 在 Work 的技能選單選取「閱讀、翻譯與深度理解」，或明確要求使用 `read-long-books`。
2. 提供可讀的文件、圖片、網址或文字，說明要翻譯、濃縮、精讀或查證。
3. 若要完整翻譯，直接說「完整翻譯這個範圍」；若只需摘要，說明篇幅與受眾。
4. 接續長文件時，使用同一來源及已保存的進度，核對尚未完成的位置。

範例：「使用閱讀、翻譯與深度理解，整理這篇論文的方法與限制，指出圖 3 能支持與不能支持的結論，並補充作者後續提出的改善方法。」

本包保留 `allow_implicit_invocation: true`，宿主可依任務選用；需要明確指定時仍應使用技能選單。這不表示能跨對話自行取得文件或在回合結束後持續背景工作。

### 目前版本與驗證範圍

本包是 2026-12-01 的 Work 內容快照，不另外宣稱新的核心版本。核心指令、參考文件及 `pdf_packets.py` 與當前 Work 來源逐位元組相同。

本次在 Linux／Python 3.12.14／PyMuPDF 1.26.6 完成 6 項合成 PDF 檢查：三頁索引與書籤區間、來源雜湊、待閱讀狀態、限定頁面分包、錯誤頁碼拒絕，以及既有輸出保護。另檢查封裝、檔案雜湊、相對連結與隱私字串。

這些檢查不等於翻譯品質、OCR、任意版面或整本書理解已通過。PDF 輔助程式需要另有 PyMuPDF；沒有該套件時只能改用當次可用的文件工具。新 ZIP 未以另一個帳號重新上傳安裝。

### Repository 中的檔案

| 檔案 | 作用 |
|---|---|
| `README.md` | 中英文用途、安裝、使用、版本、限制、檔案及來源說明。 |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | 中文與英文是同一次安裝任務；複製全文到自己的 GPT Work，要求下載並正式安裝。 |
| `read-long-books.zip` | 本次可上傳的 Work 技能包。 |
| `LICENSE` | 與包內相同的 MIT License。 |
| `REFERENCES.md` | 可直接在 GitHub 閱讀的來源、版本與授權界線。 |
| `PACKAGE-MANIFEST.json` | 與包內相同的逐檔雜湊及封裝差異。 |

### ZIP 中的檔案

| 檔案 | 作用 |
|---|---|
| `read-long-books/LICENSE` | 獨立撰寫內容的完整 MIT License。 |
| `read-long-books/PACKAGE-MANIFEST.json` | 套件檔案雜湊與公開封裝差異；不對自身計算雜湊。 |
| `read-long-books/REFERENCES.md` | 來源、作者／發布者、版本、參考關係與授權邊界。 |
| `read-long-books/SKILL.md` | 核心工作流程、觸發情境、證據與交付規則。 |
| `read-long-books/agents/openai.yaml` | 顯示名稱、簡短說明、既有預設提示及呼叫政策。 |
| `read-long-books/references/evidence-and-teaching.md` | 來源查證、原理教學、理解修正與主動補充。 |
| `read-long-books/references/output-contracts.md` | 完整翻譯、濃縮、導讀與查證的輸出規則。 |
| `read-long-books/references/processing.md` | 長文件擷取、OCR 缺口、分批與進度保存。 |
| `read-long-books/scripts/pdf_packets.py` | PDF 頁面索引、來源雜湊與限定頁數分包；需要 PyMuPDF。 |

### 來源與授權

需求與維護：**junru-norple**；與 **ChatGPT 協作撰寫**。這是依需求獨立撰寫的 Work 實作；參考概念、直接改編及第三方授權的界線依下列記錄。

這個技能不是某個同名第三方技能的直接移植。現有建立紀錄是針對我的需求客製撰寫，之後合併長書處理與深度理解要求；沒有找到可據以宣稱直接採用的第三方技能原文。

獨立撰寫內容採 [MIT License](./LICENSE)。[完整來源與依賴說明](./REFERENCES.md) 記錄設計沿革與 PyMuPDF 的授權邊界。PyMuPDF／MuPDF 採 AGPL 或商業授權，沒有包含在 ZIP，也不受本包 MIT 授權取代。

### 主要整合與調整

1. 整合長書翻譯、濃縮、短問答、機制說明與來源查證，不要求每次手動選工作模式。
2. 明確區分完整翻譯與濃縮導讀；簡短翻譯不強制套長文件流程。
3. 加入證據定位、數值條件、推論界線與主動補充。
4. 保留分批處理、來源雜湊及可接續進度，避免把擷取完成當作閱讀完成。
5. 本次公開封裝只補授權、來源與雜湊清單，省略無法確認再散布權的安裝圖示及相關平台欄位；核心行為未修改。

### 隱私與安全

公開包不含私人對話、書籍或研究原件、帳號憑證、個人電腦路徑及任務資料庫。範例是一般使用示例，沒有公開個人專案內容。使用時仍須按資料授權選擇可讀來源與外部服務；安裝技能不等於同意把全部資料交給第三方。

### 免責聲明

這是獨立維護的社群技能，不是 OpenAI 或參考專案作者的官方產品，也不表示其認可或背書。技能指令與程式檢查不能保證每個模型、帳號、資料格式或任務都會成功；重要結論與交付應依實際證據驗證。

---

## English

### About This Skill

This is a custom skill written and iterated with ChatGPT for my reading and learning needs. It evolved from my long-book translation and condensation workflow and retains the technical name `read-long-books`.

It aims to make material understandable and traceable while distinguishing source findings, interpretations and unresolved questions. It proactively explains necessary prerequisites and directly relevant follow-up solutions.

### My Purpose

1. Translate books, papers, reports or short passages into natural Traditional Chinese.
2. Build reading maps and layered digests without dropping decisive conditions.
3. Explain mechanisms, figures and equations and correct specific misunderstandings.
4. Check quantities, citations, comparisons and conclusions, including consequential follow-up information.
5. Track extraction, reading, translation, synthesis and verification separately during long tasks.

### My Installation Method

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) and copy its full contents.
2. Paste it into a **ChatGPT Work conversation in your own account** and submit it as an installation request.
3. Check the returned personal skill link and persistence status, then confirm 閱讀、翻譯與深度理解 in your Skills selector; refresh the Skills page if necessary.

You do not need to download the ZIP to your own computer first. Work needs personal-skill installation and GitHub/network access. The prompt stops on an existing same-named skill instead of updating or overwriting it. A downloaded file or an unsupported success statement is not a persistent installation.

If the required Work capabilities are unavailable, you can download [`read-long-books.zip`](./read-long-books.zip) and use your account's skill import entry. Availability and UI vary by account. A separate-account first installation has not been demonstrated; packaging checks are not an installation guarantee.

### My Usage

1. Select the skill in Work or explicitly ask to use `read-long-books`.
2. Provide accessible material and specify translation, condensation, guided reading or verification.
3. State the exact scope for a complete translation; specify audience and length for a digest.
4. Resume long tasks using the same verified source and saved progress.

Example: “Use read-long-books to explain this paper’s method and limitations, identify what Figure 3 does and does not establish, and include follow-up remedies discussed by the authors.”

The package preserves `allow_implicit_invocation: true`; a supporting host may select it by task. Explicit selection is available. It does not create cross-conversation file access or background processing.

### Current Version and Validation Scope

This is a Work content snapshot dated 2026-12-01, not a newly claimed core release. The core instructions, references and PDF helper are byte-identical to the current Work source.

On Linux with Python 3.12.14 and PyMuPDF 1.26.6, six synthetic PDF checks passed: indexing/bookmark ranges, source fingerprint, pending reading state, bounded page retrieval, invalid-range rejection and existing-output protection. Packaging, hashes, relative links and privacy patterns were also checked.

These checks do not establish translation quality, OCR support or complete book comprehension. The PDF helper requires separately installed PyMuPDF or a suitable alternative tool. This publication ZIP was not reinstalled through a second account.

### Repository Files

| File | Purpose |
|---|---|
| `README.md` | Bilingual purpose, installation, usage, version, limitations, files and provenance. |
| [`INSTALL_PROMPT.txt`](./INSTALL_PROMPT.txt) | One bilingual installation task to paste into your own ChatGPT Work for download and persistent installation. |
| `read-long-books.zip` | The uploadable Work skill package. |
| `LICENSE` | The same MIT License included in the package. |
| `REFERENCES.md` | Sources, checked revisions and licensing boundaries readable on GitHub. |
| `PACKAGE-MANIFEST.json` | The same per-file hashes and packaging differences as in the ZIP. |

### Files Inside the ZIP

| File | Purpose |
|---|---|
| `read-long-books/LICENSE` | Full MIT License for independently written content. |
| `read-long-books/PACKAGE-MANIFEST.json` | Per-file hashes and publication changes; excludes its own hash. |
| `read-long-books/REFERENCES.md` | Sources, credit, checked revisions, relationships and licensing boundaries. |
| `read-long-books/SKILL.md` | Core workflow, routing, evidence and delivery rules. |
| `read-long-books/agents/openai.yaml` | Display name, description, existing default prompt and invocation policy. |
| `read-long-books/references/evidence-and-teaching.md` | Evidence checking, explanations, corrections and proactive teaching. |
| `read-long-books/references/output-contracts.md` | Output requirements for translation, digests, reading and verification. |
| `read-long-books/references/processing.md` | Long-document extraction, OCR gaps, batching and checkpoints. |
| `read-long-books/scripts/pdf_packets.py` | PDF indexing, fingerprints and bounded packets; requires PyMuPDF. |

### Sources and License

Requirements and maintenance: **junru-norple**, with **ChatGPT-assisted writing**. This is an independently written Work implementation; conceptual references, adaptations and third-party licensing boundaries are recorded below.

The available creation record describes a custom implementation for my requirements, later combining long-document processing and deeper teaching. No specific third-party skill was identified as a copied upstream.

Independently written content is released under the [MIT License](./LICENSE). [REFERENCES.md](./REFERENCES.md) records the design history and dependency boundaries. PyMuPDF/MuPDF use AGPL or commercial licensing; they are not bundled or relicensed by this package.

### Main Integrations and Adjustments

1. Combines long-book translation, condensation, focused questions, mechanisms and verification.
2. Separates faithful translation from abridged reading and keeps short tasks proportionate.
3. Adds evidence locations, quantitative conditions, uncertainty boundaries and proactive teaching.
4. Retains batch processing, source fingerprints and resumable progress without equating extraction with reading.
5. This publication only adds licensing, provenance and hashes, and omits unverified installation icons and related host metadata. Core behavior is unchanged.

### Privacy and Safety

The public package contains no private conversations, source books or research files, credentials, personal computer paths or task databases. Usage examples are generic. Actual tasks must respect data access and sharing authorization; installing a skill does not authorize sending all material to external services.

### Disclaimer

This is an independently maintained community skill, not an official product or endorsement from OpenAI or the referenced authors. Instructions and package checks cannot guarantee success for every model, account, input or task. Verify consequential conclusions and deliverables against actual evidence.
