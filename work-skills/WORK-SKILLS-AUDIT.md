# Work skills 比對與公開收錄複查

查核日期：**2026-12-02（Asia/Taipei）**。對照起點：[原 GitHub 版本 6542eec](https://github.com/junru-norple/skills-i-use/commit/6542eecacda321859cd1197d2a5cd1ceeb312ef8)。

**結果：目前可呼叫的個人 Work skills 共 7 個；6 個公開安裝包已對齊核心內容，1 個因授權未明而繼續暫緩。** 本次只更新公開收錄，沒有改動已安裝技能。

## 1. 逐項比對

| Skill | 更新前發現 | 本次結果 |
|---|---|---|
| [I Have ADHD](./i-have-adhd/) | 正文相同，但公開包的呼叫設定、檔頭與 metadata 不同 | 完整 SKILL.md 對齊 Work；保留目前 UI 呼叫政策。已核對上游 0.2.0 正文與 MIT 原文，補固定 commit 與來源文件。 |
| [Doc Co-Authoring](./doc-coauthoring/) | 已有說明頁；沒有公開包 | 持續暫緩原文與 ZIP。2026-12-02 再查上游目錄仍只有 SKILL.md，沒有可核實再散布授權；issue #2274 仍開啟、0 則回覆。 |
| [Grill Me](./grill-me/) | 舊公開包多出禁止互動選項的規則，Work 沒有 | 移除該額外限制；完整 SKILL.md 對齊 Work，保留 Matt Pocock 的 MIT 聲明與固定來源。 |
| [OKR](./okr/) | 核心相同；GitHub 驗證紀錄較完整；包內圖示沒有可核對再散布授權 | 移除圖示及 UI 圖示欄位；保留公開版驗證內容，另加封裝補註並保存舊執行檔快照。 |
| [閱讀、翻譯與深度理解](./read-long-books/) | 核心、references 與程式相同 | 原包不變；補明需求維護者及 ChatGPT 協作來源。 |
| [LLM Council｜五方評議](./llm-council/) | 核心及 references 相同 | 原包不變；保留概念來源、作者與獨立實作界線，補明維護者。 |
| [研究海報工作室](./research-poster-studio/) | v2.0 核心、references 與程式相同 | 原包不變；保留來源、作者、授權與驗證限制，補明維護者。 |

「閱讀、翻譯與深度理解」與舊稱「長書翻譯與濃縮」是同一個 skill，不重複計數。

## 2. 作者、來源與授權

| Skill | 來源類型與作者／維護者 | 公開處理 |
|---|---|---|
| I Have ADHD | Ayoub Ghriss；[ayghri/i-have-adhd 0.2.0](https://github.com/ayghri/i-have-adhd/tree/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d) 的直接改編；junru-norple 與 ChatGPT 協作整理 Work 設定 | 保留原作者完整 MIT License。正文與該固定版本相同，不宣稱已升級到最新上游。 |
| Grill Me | Matt Pocock；[mattpocock/skills v1.2.0](https://github.com/mattpocock/skills/tree/2ffb184ffbb752faa664c0b204f3c9241b1428e9) 的入口與核心流程改編；junru-norple 與 ChatGPT 協作整理 | 保留完整 MIT License；來源及修改列於 REFERENCES.md。 |
| Doc Co-Authoring | Anthropic／anthropics；保留大量上游文字的改編 | 僅原創用途描述與來源連結；不公開改編全文或 ZIP，不自行套用 MIT／Apache。 |
| OKR | junru-norple 的需求與維護，ChatGPT 協作撰寫；多個公開 OKR／skill 專案作設計研究 | 獨立撰寫內容使用原有 MIT；歷史參考來源及各自授權保留，未附第三方 skill 全文。 |
| 閱讀、翻譯與深度理解 | 依 junru-norple 需求，由 ChatGPT 協作撰寫及演進的客製 skill | 獨立內容 MIT；PyMuPDF 等執行時依賴另有條款，未打包其函式庫。 |
| LLM Council | junru-norple 與 ChatGPT 協作撰寫；Karpathy、Ole Lehmann／aiwithremy、tonypalmisano 作概念參考 | 獨立 Work 指令 MIT；參考專案缺明確授權的實作、原文與範例均不打包。 |
| 研究海報工作室 | junru-norple 與 ChatGPT 協作撰寫；Paper2Poster、Skill2Poster、posterskill 等作方法研究 | 獨立實作 MIT；固定來源、作者與採納概念見 REFERENCES.md，不把外部素材或工具一併重新授權。 |

本次沒有發現另一個需要新增、卻缺少可追溯來源的個人 skill。**找到作者與網址不等於取得再散布授權。** 直接改編須有可核對的授權；自行撰寫的實作也不能以「參考」名義打包無授權的第三方原文。

Doc Co-Authoring 依據：[固定來源目錄](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/doc-coauthoring)、[上游授權詢問 #2274](https://github.com/anthropics/skills/issues/2274)。本次只讀取公開資料，沒有留言、寄信或替維護者提出授權要求。

## 3. 為什麼公開包與安裝目錄仍有差異？

1. **圖示與平台設定：**目前 6 個公開包均不包含來源授權未核實的安裝圖示；UI 檔省略圖示欄位及宿主產品清單。保留實際呼叫政策。I Have ADHD 另省略 Work 不使用的 Gemini 設定。
2. **公開來源文件：**公開包增加 LICENSE、REFERENCES.md 與逐檔雜湊；這些是收錄說明，不是額外的任務指令。
3. **OKR 歷史證據：**GitHub 比安裝目錄多出後續 C07 複測紀錄。保留完整紀錄，不以較舊副本覆蓋。舊 runtime snapshot 原樣保存，新快照只核對新版公開包；未把歷史測試寫成重新執行。
4. **I Have ADHD 旗標：**目前 Work 同時有 `disable-model-invocation: true` 與 `allow_implicit_invocation: true`。公開包如實保存並揭露，沒有自行改寫宿主優先順序；不能據此保證實際自動啟動行為，使用時明確選取。

所有 6 個公開包的完整 SKILL.md 均與目前 Work 逐位元組相同。現有 references、scripts 與工作模板也保持一致；額外公開來源文件與 OKR 的較新驗證紀錄另外標示。

## 4. 範圍與驗證

1. 讀取目前雲端個人 skill 正文，確認 7 份均與 Work 來源檔相同；下載基準 GitHub 的全部 30 個檔案，逐一驗證 Git blob 雜湊，再拆開 6 個 ZIP 比對。
2. 複查所有 6 個 ZIP 的完整性、路徑、SKILL.md、UI 呼叫政策、逐檔雜湊、授權／來源文件、README 下載雜湊與相對連結；確認未包含私人對話、憑證、個人環境路徑或平台技能全文。
3. 這是**內容同步、來源審核與封裝驗證**。沒有重新執行 C07、十次 Council 子代理、海報整合測試、翻譯品質測試或新帳號上傳安裝。README 中原有行為測試按歷史日期保留，不冒稱為本次重跑。
4. 已安裝 Work 及 codex-skills 內容未修改。本次目錄可見 7 個個人 skill、6 個內建 skill、73 個外掛流程，去除重複列出的個人 skill 後為 86 個可見項目。目錄可見不表示外部服務已連線或已端對端驗證；這些平台／外掛指令不重新發布。

目前可見的 6 個內建技能為 imagegen、openai-docs、documents、pdf、Presentations、Spreadsheets。它們由平台提供，不列作這個公開個人技能集合的缺漏。此清單是本次對話的可見快照，不保證涵蓋帳號在所有環境中的全部能力。

逐檔結果及 ZIP SHA-256 見 [WORK-SKILLS-SNAPSHOT.json](./WORK-SKILLS-SNAPSHOT.json)；每個公開包另有 PACKAGE-MANIFEST.json。

## English

Checked on **2026-12-02 (Asia/Taipei)** against the linked baseline commit. Seven personal Work skills are currently readable and callable: six redistributable packages and one license hold.

I Have ADHD and Grill Me were aligned with the current complete Work SKILL.md. Their original authors, pinned upstream revisions and exact MIT notices are retained. I Have ADHD's two differing invocation flags are explicitly disclosed without guessing host precedence. The OKR package removes an unverified platform icon, retains its richer public validation history, archives the previous runtime hash snapshot and records the metadata-only packaging change. The other three packages already matched their Work core files and remain unchanged.

Each README retains its bilingual structure and explains authorship, source relationships, licensing, usage and validation limits. Independently written Work implementations credit junru-norple's requirements and maintenance and ChatGPT-assisted writing. Conceptual references do not grant rights to redistribute another project's text or code. Doc Co-Authoring still lacks a verified redistribution grant at the checked revision; issue #2274 remains open with zero comments. Its adapted text and ZIP are withheld.

All six public SKILL.md files, existing reference rules, scripts and templates match current Work byte for byte. UI packaging differences and extra provenance/validation files are recorded separately. The audit checks archive integrity, paths, hashes, source/licensing records, links and private-data exclusions. It does not claim new behavior evaluations, fresh-account ZIP import, model comparisons or external-service validation. Installed Work skills and codex-skills are unchanged. Built-in and plugin workflows are counted only as visible catalog entries and their instructions are not redistributed.
