# LLM Council｜五方評議：來源與授權

查核／封裝日期：2026-12-01。Check date: 2026-12-01.

## 參考脈絡／Reference history

本技能承認 LLM Council 方法與五視角設計的來源；不是宣稱這些概念由本倉庫首創。公開的三個參考專案並未在本次核對版本提供明確授權檔，因此本包只發布為 Work 獨立撰寫的繁體中文指令、領域檢查與提示，不附其英文 Skill、程式或示例。

The council method and five-perspective design are credited below. These reference repositories had no explicit license file at the checked revisions. This package contains independently written Work instructions and review prompts, not copies or line-by-line translations of their skill text or applications.

| 來源／Source | 作者或發布者／Credit | 本次核對版本／Checked revision | 關係／Relationship | 授權界線／License boundary |
|---|---|---|---|---|
| [karpathy/llm-council](https://github.com/karpathy/llm-council/blob/92e1fccb1bdcf1bab7221aa9ed90f9dc72529131/README.md) | Andrej Karpathy | [`92e1fccb1bdc`](https://github.com/karpathy/llm-council/tree/92e1fccb1bdcf1bab7221aa9ed90f9dc72529131) | 獨立初答、匿名互評、整合的流程概念；本包不含其 Web app 或 OpenRouter 程式。 / Conceptual review phases only. | 固定版本未找到明確授權檔；只作概念參考。 / No explicit license found; reference only. |
| [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council/blob/55ee36e89e0f3f780099ac50332fbb3ec8d14738/README.md) | README 署名 Ole Lehmann；由 aiwithremy 發布 | [`55ee36e89e0f`](https://github.com/aiwithremy/claude-skills-llm-council/tree/55ee36e89e0f3f780099ac50332fbb3ec8d14738) | 五個思考視角與兩階段評議的概念參考；沒有搬入其提示原文、範例或 Claude 安裝內容。 / Five-perspective concept, not copied prompts. | 固定版本未找到明確授權檔；不重新散布。 / No explicit license found; not redistributed. |
| [tonypalmisano/codex-skills-llm-council](https://github.com/tonypalmisano/codex-skills-llm-council/blob/d470a9769baef6b595b2729b224eacbc9e0c3a0d/README.md) | tonypalmisano；其 README 回指 Ole Lehmann／aiwithremy | [`d470a9769bae`](https://github.com/tonypalmisano/codex-skills-llm-council/tree/d470a9769baef6b595b2729b224eacbc9e0c3a0d) | 曾比較的 Codex 實作方向；本包為 Work 的獨立規則與提示。 / Compared adaptation, not a bundled dependency. | 固定版本未找到明確授權檔；不重新散布。 / No explicit license found; not redistributed. |

## 本版重新設計／Independent Work design

- 原文與定位索引先於結論；五位初審者與五位複審者各用新的上下文。
- 重寫五個角色的責任與限制：不假設必有致命缺陷、不忽略代價、不偽造讀者訪談、不以票數代替證據。
- 加入計畫、規格、科學／工程、社會科學及人文課程報告的不同檢查方式。
- 對每個發現要求來源、影響、修正與驗證；保留少數意見和未決缺口。
- 原生子代理不可用時報告不完整，不能把同一模型的角色扮演說成十個獨立任務；沒有外部模型呼叫程式。

The Work-specific implementation adds source locators, fresh contexts for both rounds, evidence-based issue tracking, domain-sensitive checks, bounded scope and honest incomplete-run reporting. It does not assume every proposal is defective, encourage ignoring costs, or substitute voting for verification. It contains no external model gateway, web application or API key setup.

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

## Attribution and licensing boundary

This Work skill was written and iterated with ChatGPT for the maintainer's requirements. Its independently written content is released under the included MIT License. Third-party software, documentation, research material and trademarks retain their own terms.

Conceptual inspiration does not grant redistribution rights to another project's implementation or prose. References without a verified license are linked and credited only; their original prompts, code, images and sample data are not bundled or relicensed. The pinned revisions record this publication audit, not an asserted historical development dependency.

## Packaging changes

The existing core instructions, reference files and scripts are byte-for-byte preserved. Installation-supplied icons without a verified redistribution grant, their metadata fields and the host product list are omitted. Existing invocation policy, display name and default prompt are preserved. LICENSE, this reference record and a per-file hash manifest are added. No private conversations, source documents, task databases or credentials are included. The installed Work skill is unchanged.

