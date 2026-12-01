# 研究海報工作室 2.0｜Research Poster Studio 2.0

## 繁體中文

把論文、專題報告、研究數據、訪談與圖片整理成可回查的證據，並製作可修改的研究海報。優先在 Canva 製作，依可用工具也可採用 PPTX、HTML、SVG 或 PDF。

適用於 **Windows 11 的本機 Codex Desktop／CLI**。`INSTALL_PROMPT.txt` 會從固定的 2.0 版本取得完整技能。

### 安裝

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) 的原始文字（Raw），或下載後開啟。
2. 全選並複製內容，貼到本機 Codex 對話送出。Codex 會核對 2.0 安裝檔案的雜湊並安裝到使用者技能目錄。
3. 查看安裝結果。若安裝成功但找不到 Skill，重新啟動 Codex。

### 使用

在 Codex 輸入框輸入 `$research-poster-studio`，或在 Skill 選單選取「研究海報工作室」。指定資料、海報尺寸及交付格式。預設設定也允許 Codex 在相關任務自動選用。

```text
$research-poster-studio
用我附上的報告與統計表製作 A1 直式研究海報。優先用 Canva，核對圖表和原始資料，並保留可修改的版本。
```

離線檢查工具使用 Python。Canva 製作及匯出需要當次對話有對應工具與權限。

### 來源與調整

作者 [junru-norple](https://github.com/junru-norple) 與 ChatGPT 討論後設計及製作。版本 2.0 以 [MIT 授權](https://github.com/junru-norple/skills-i-use/blob/901bc6682afb79b7b338b980fab7d49aa3289875/codex-skills/research-poster-studio/skill/LICENSE)公開。可查看[固定版本的完整技能](https://github.com/junru-norple/skills-i-use/tree/901bc6682afb79b7b338b980fab7d49aa3289875/codex-skills/research-poster-studio/skill)。

流程參考 [Paper2Poster](https://github.com/Paper2Poster/Paper2Poster)、[Skill2Poster](https://github.com/LEON-gittech/Skill2Poster) 和 [posterskill](https://github.com/ethanweber/posterskill)。本版新增程式獨立實作。Docling、DuckDB 等評估過的工具及採用理由見[研究來源與採納理由](https://github.com/junru-norple/skills-i-use/blob/901bc6682afb79b7b338b980fab7d49aa3289875/codex-skills/research-poster-studio/skill/references/research-basis.md)。

公開包沿用本機 2.0 的相容性調整。離線測試會在清理暫存資料前關閉 SQLite 連線，並以 UTF-8 啟動測試子程序。Codex 設定移除了本機不支援的 `api` 產品值。

---

## English

Organizes papers, project reports, research data, interviews, and images into traceable evidence and produces an editable research poster. Canva is the preferred workspace. Available tools can also support PPTX, HTML, SVG, or PDF outputs.

For **local Codex Desktop / CLI on Windows 11**. `INSTALL_PROMPT.txt` installs the skill from the pinned 2.0 revision.

### Install

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) in Raw view, or download and open it.
2. Copy and send the entire prompt in a local Codex conversation. Codex will verify the 2.0 installation files against their hashes and install the skill in the user skills directory.
3. Read the installation result. If the skill is missing after a successful installation, restart Codex.

### Use

Enter `$research-poster-studio` in Codex or select 研究海報工作室 from the Skill picker. Provide the source materials, poster size, and output format. The default configuration also allows Codex to select the skill for matching tasks.

```text
$research-poster-studio
Make an A1 portrait research poster from the attached report and data table. Prefer Canva, verify the figures against the source data, and keep an editable version.
```

The offline checks use Python. Canva editing and export depend on the tools and permissions available in the conversation.

### Source and adaptations

Designed and built by [junru-norple](https://github.com/junru-norple) through discussions with ChatGPT. Version 2.0 is released under the [MIT License](https://github.com/junru-norple/skills-i-use/blob/901bc6682afb79b7b338b980fab7d49aa3289875/codex-skills/research-poster-studio/skill/LICENSE). The [full skill package](https://github.com/junru-norple/skills-i-use/tree/901bc6682afb79b7b338b980fab7d49aa3289875/codex-skills/research-poster-studio/skill) is available at the pinned revision.

The workflow draws on [Paper2Poster](https://github.com/Paper2Poster/Paper2Poster), [Skill2Poster](https://github.com/LEON-gittech/Skill2Poster), and [posterskill](https://github.com/ethanweber/posterskill). The new scripts were independently implemented. See the [research references](https://github.com/junru-norple/skills-i-use/blob/901bc6682afb79b7b338b980fab7d49aa3289875/codex-skills/research-poster-studio/skill/references/research-basis.md) for the role of Docling, DuckDB, and other references.

The published package includes the compatibility adjustments in the local 2.0 installation. The offline tests close SQLite connections before temporary files are removed and launch subprocesses in UTF-8 mode. The Codex configuration omits the `api` product value unsupported by the local loader.
