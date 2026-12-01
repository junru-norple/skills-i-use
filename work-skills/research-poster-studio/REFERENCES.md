# 研究海報工作室：來源與授權

查核／封裝日期：2026-12-01。技能核心版本：2.0。Check date: 2026-12-01; core version: 2.0.

## 參考來源／Sources

核心檔案 `references/research-basis.md` 保存設計時的研究摘要；以下補上公開前核對的作者／發布者、固定版本與授權邊界。這些來源是不同機制的研究參考，不代表本技能整合了它們的全部程式或可重現它們的成績。

The existing research-basis document records design research. The following audit adds credit, pinned revisions and redistribution boundaries. References do not imply that the complete referenced implementations or their benchmark results are included.

| 來源／Source | 作者或發布者／Credit | 本次核對版本／Checked revision | 關係／Relationship | 授權界線／License boundary |
|---|---|---|---|---|
| [Paper2Poster/Paper2Poster](https://github.com/Paper2Poster/Paper2Poster/blob/70fc6f7b778bc8c9bfecc22875eff66f4eb65f93/README.md) | Wei Pang、Kevin Qinghong Lin、Xiangru Jian、Xi He、Philip Torr；Paper2Poster contributors | [`70fc6f7b778b`](https://github.com/Paper2Poster/Paper2Poster/tree/70fc6f7b778bc8c9bfecc22875eff66f4eb65f93) | 分離整理、規劃與渲染後檢查；讀者問答檢查的研究參考，未重現其評測。 / Planning/rendering/reader-question concepts. | [MIT](https://github.com/Paper2Poster/Paper2Poster/blob/70fc6f7b778bc8c9bfecc22875eff66f4eb65f93/LICENSE)；未附其程式或資料。 / No code or data bundled. |
| [LEON-gittech/Skill2Poster](https://github.com/LEON-gittech/Skill2Poster/blob/011350b441780c02026291f57422210e537ff436/README.md) | LEON-gittech | [`011350b44178`](https://github.com/LEON-gittech/Skill2Poster/tree/011350b441780c02026291f57422210e537ff436) | 原始素材稽核、可編輯重建與畫面 QA；未沿用固定 A0、三欄或四個數字卡。 / Source audit and visual QA concepts. | 未找到明確授權檔；未複製其 Skill、腳本、圖像或範例。 / No license found; reference only. |
| [ethanweber/posterskill](https://github.com/ethanweber/posterskill/blob/ff2d55cba7026aa446ac8b4260aebe5cab103ade/README.md) | ethanweber | [`ff2d55cba702`](https://github.com/ethanweber/posterskill/tree/ff2d55cba7026aa446ac8b4260aebe5cab103ade) | 內容／布局分離與依預覽迭代；沒有內建其瀏覽器編輯器。 / Editable layout and preview iteration concepts. | 未找到明確授權檔；不重新散布。 / No license found; reference only. |
| [docling-project/docling](https://github.com/docling-project/docling/blob/d7d3c58a854a84ba8689605f035d496f1477c29d/README.md) | The Docling Contributors | [`d7d3c58a854a`](https://github.com/docling-project/docling/tree/d7d3c58a854a84ba8689605f035d496f1477c29d) | 複雜文件解析的可選路徑；成功／部分成功／失敗須分開記錄。 / Optional document conversion reference. | [MIT](https://github.com/docling-project/docling/blob/d7d3c58a854a84ba8689605f035d496f1477c29d/LICENSE)；未附套件、模型或資源，模型另有條款。 / Not bundled; model terms separate. |
| [duckdb/duckdb](https://github.com/duckdb/duckdb/blob/793e4b02a8a9619364bd0bce9209e8abf102bc78/README.md) | Stichting DuckDB Foundation／contributors | [`793e4b02a8a9`](https://github.com/duckdb/duckdb/tree/793e4b02a8a9619364bd0bce9209e8abf102bc78) | 大表查詢、聚合與磁碟暫存的可選路徑；沒有宣稱已內建或測過。 / Optional analytical-query route. | [MIT](https://github.com/duckdb/duckdb/blob/793e4b02a8a9619364bd0bce9209e8abf102bc78/LICENSE)；未附套件。 / Not bundled. |
| [ZLHe0/Skill-ML-Conference-Poster-Creation](https://github.com/ZLHe0/Skill-ML-Conference-Poster-Creation/blob/5b51bf6db2c5b708aa7c6612a5855cb0367cfa7c/README.md) | ZLHe0 | [`5b51bf6db2c5`](https://github.com/ZLHe0/Skill-ML-Conference-Poster-Creation/tree/5b51bf6db2c5b708aa7c6612a5855cb0367cfa7c) | PPTX 產生、預覽、修改的候選方向；未附其範本、範例海報或程式。 / Optional editable-PPTX approach. | README 只有 academic-use 說明，未找到標準再散布授權；只作參考。 / Academic-use statement only; reference only. |
| [simple-research-poster](https://typst.app/universe/package/simple-research-poster/) | Jesse Cobb、Nate Annau | `0.2.0` | 紙張、方向與欄數參數化的候選參考；未附 Typst 範本。 / Parameterized-size reference only. | MIT-0（官方套件頁）；未附程式。 / MIT-0, not bundled. |

補充一手文件／Additional primary documents:

- [Paper2Poster 論文 v2](https://arxiv.org/html/2505.21497v2)：研究方法參考，未附論文或圖表；論文材料不由本包 MIT License 涵蓋。
- [DuckDB workload tuning](https://duckdb.org/docs/current/guides/performance/how_to_tune_workloads)：記憶體、暫存磁碟與 OOM 限制的官方說明；不把參考文件等同已完成整合。
- `paper-academic-poster` 是需求討論中提及的參考名稱；未取得可核對的文件正文及授權，未將該文件內容納入發布包，也不把它標為已驗證上游。

## 實作與候選工具的區別／Implemented versus optional

本包直接提供 SQLite 來源清單、分批文字索引、字面檢索、狀態與快照、CSV/TSV 串流描述統計及海報紀錄檢查。Docling、DuckDB、OCR、向量搜尋、影音轉錄、Typst、PPTX 與 Canva 則依當次環境選擇；需要外部能力的路徑不會因安裝此技能就自動取得。

The package includes the local corpus tracker, bounded indexing, literal search, snapshots, streaming CSV/TSV profiling and poster-record checks. Optional parsers, model services, design tools and their credentials are not bundled or automatically provisioned.

## 執行時依賴

- Python 3 是程式的執行環境，沒有封裝 Python 本身。
- PDF 擷取會使用另外安裝的 [PyMuPDF／Artifex](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright)。官方說明為 AGPL 與商業授權雙軌；本包沒有附 PyMuPDF、MuPDF 或其二進位檔，也沒有以 MIT 重新授權它們。實際部署、組合與散布須遵循所用版本的條款。
- 來源文件的著作權、翻譯權及公開範圍不會因安裝此技能而改變。

- Canva、OpenAI 及其他外部服務的帳號、額度、資料處理與使用條款，依各服務規定；本包不提供它們的軟體授權或商標使用授權。

## 收錄與授權邊界

這是針對維護者需求，以 ChatGPT 協作撰寫並持續調整的 Work 技能。本次發布保存目前核心指令與程式，不把搜尋到的專案原文整包搬入。獨立撰寫內容採用本包的 MIT License；第三方軟體、文件、研究資料與商標仍遵循各自條款。

「參考流程概念」不等於取得該專案程式或文字的重新散布權。對未找到明確授權的參考來源，只提供作者／維護者、連結、已核對版本及參考關係，不附其原文、程式、圖片或範例資料，也不替其標上 MIT 或 Apache 授權。

版本欄是本次公開前實際核對的快照；歷史研究沒有保存版本時，不宣稱這就是當初閱讀的版本。

## 本次封裝調整

- 保留 `SKILL.md`、既有參考文件及程式的原始位元組。
- 公開包不帶出 Work 安裝環境附加、且未附可核對再散布授權的圖示；移除對應圖示欄位與平台清單。保留顯示名稱、既有預設提示與原有呼叫政策。
- 新增 `LICENSE`、本來源文件及 `PACKAGE-MANIFEST.json`。雜湊清單涵蓋除自身之外的套件檔案，另列來源核心檔案雜湊與封裝差異。
- 沒有把私人對話、原始研究、任務資料庫、憑證或個人環境路徑放進安裝包；沒有更改已安裝的 Work 版本。

---

## Runtime dependencies

Python and third-party packages are not bundled. The PDF path imports separately installed PyMuPDF. [Artifex's official licensing page](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright) describes AGPL and commercial licensing; this package's MIT License does not relicense PyMuPDF or MuPDF. Follow the terms applicable to the actual runtime and distribution. Source documents retain their own copyright and publication/translation permissions.

Canva and other external services retain their own account, billing, data-processing and usage terms. No service credentials, models, third-party templates or research datasets are distributed here.

## Attribution and licensing boundary

This Work skill was written and iterated with ChatGPT for the maintainer's requirements. Its independently written content is released under the included MIT License. Third-party software, documentation, research material and trademarks retain their own terms.

Conceptual inspiration does not grant redistribution rights to another project's implementation or prose. References without a verified license are linked and credited only; their original prompts, code, images and sample data are not bundled or relicensed. The pinned revisions record this publication audit, not an asserted historical development dependency.

## Packaging changes

The existing core instructions, reference files and scripts are byte-for-byte preserved. Installation-supplied icons without a verified redistribution grant, their metadata fields and the host product list are omitted. Existing invocation policy, display name and default prompt are preserved. LICENSE, this reference record and a per-file hash manifest are added. No private conversations, source documents, task databases or credentials are included. The installed Work skill is unchanged.

