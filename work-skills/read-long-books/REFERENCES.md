# 閱讀、翻譯與深度理解：來源與授權

查核／封裝日期：2026-12-01。Check date: 2026-12-01.

## 設計來源

此技能由原本的「長書翻譯與濃縮」客製流程持續演進，後續整合來源核對、機制教學、結論界線與主動補充。現有建立紀錄顯示它是針對維護者需求撰寫；沒有找到某個被直接複製或移植的第三方同名技能。這是現有紀錄的界線，不以缺少紀錄替未知來源作絕對保證。

`pdf_packets.py` 是此技能的 PDF 頁面索引與分包輔助程式；其功能是擷取與定位，不是翻譯模型、OCR 或自動理解引擎。工具使用 PyMuPDF API，但不把該函式庫程式碼包含在本包中。

## 執行時依賴

- Python 3 是程式的執行環境，沒有封裝 Python 本身。
- PDF 擷取會使用另外安裝的 [PyMuPDF／Artifex](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright)。官方說明為 AGPL 與商業授權雙軌；本包沒有附 PyMuPDF、MuPDF 或其二進位檔，也沒有以 MIT 重新授權它們。實際部署、組合與散布須遵循所用版本的條款。
- 來源文件的著作權、翻譯權及公開範圍不會因安裝此技能而改變。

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

# Sources and license

## Design history

This skill evolved from the maintainer's custom long-book translation and condensation workflow. It later incorporated evidence checking, concrete explanations, uncertainty boundaries and proactive teaching. The available creation record describes a custom implementation; no specific third-party skill was identified as a copied or ported upstream. This statement is limited to the available record.

The original `pdf_packets.py` helper indexes PDF pages and retrieves bounded packets. It does not perform translation, OCR or comprehension.

## Runtime dependencies

Python and third-party packages are not bundled. The PDF path imports separately installed PyMuPDF. [Artifex's official licensing page](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright) describes AGPL and commercial licensing; this package's MIT License does not relicense PyMuPDF or MuPDF. Follow the terms applicable to the actual runtime and distribution. Source documents retain their own copyright and publication/translation permissions.

## Attribution and licensing boundary

This Work skill was written and iterated with ChatGPT for the maintainer's requirements. Its independently written content is released under the included MIT License. Third-party software, documentation, research material and trademarks retain their own terms.

Conceptual inspiration does not grant redistribution rights to another project's implementation or prose. References without a verified license are linked and credited only; their original prompts, code, images and sample data are not bundled or relicensed. The pinned revisions record this publication audit, not an asserted historical development dependency.

## Packaging changes

The existing core instructions, reference files and scripts are byte-for-byte preserved. Installation-supplied icons without a verified redistribution grant, their metadata fields and the host product list are omitted. Existing invocation policy, display name and default prompt are preserved. LICENSE, this reference record and a per-file hash manifest are added. No private conversations, source documents, task databases or credentials are included. The installed Work skill is unchanged.

