# 本次升級的外部研究依據

查核日期：2026-12-01。依原始碼、正式文件與論文判斷可採用機制，未把星數、宣傳或得獎當效能保證。本技能的新增程式獨立實作，沒有整包搬入第三方登入、安裝或執行腳本。下列資料不是效能實測的替代品。

| 原始來源與實際讀取內容 | 採用的機制 | 保留的界線 |
|---|---|---|
| [Paper2Poster 論文](https://arxiv.org/html/2505.21497v2)、[專案 README](https://github.com/Paper2Poster/Paper2Poster)、[skills README](https://github.com/Paper2Poster/Paper2Poster/blob/main/skills/README.md) | 分離素材整理、規劃、渲染後修正；除了美觀，也檢查能否從海報回答研究問題 | 其基準是論文到海報，不代表多來源 TB 管線。本文採讀者問答的精神，沒有宣稱重現其 PaperQuiz 分數。skills README 的特定 SKILL.md 路徑讀取回傳 404，未把該檔內容當作已查證 |
| [Skill2Poster](https://github.com/LEON-gittech/Skill2Poster)、[builder 規則](https://github.com/LEON-gittech/Skill2Poster/blob/main/academic-poster-builder/SKILL.md)、[QA 清單](https://github.com/LEON-gittech/Skill2Poster/blob/main/academic-poster-builder/references/poster-qa-checklist.md) | 以真實原文與素材重建可編輯成品；渲染並量測溢出、字型和有效尺寸 | 不沿用固定 A0、三欄、四個數字卡，不使用生成圖片作數值或文字證據 |
| [posterskill](https://github.com/ethanweber/posterskill) 的 README 與公開工作方式 | 內容與布局分離，保存可修改布局，依預覽迭代 | 它的瀏覽器編輯器不是 Canva 功能，本技能沒有內建／驗證該編輯器；CDN React 不等於完全離線 |
| [Docling README](https://github.com/docling-project/docling/blob/main/README.md)、[批次轉換原始碼](https://github.com/docling-project/docling/blob/main/docs/examples/batch_convert.py) | 結構化擷取，分開成功／部分成功／失敗，保留解析範圍；作複雜文件的可選接入 | 沒有安裝或實測 Docling；OCR、版面與模型資源需在當次環境確認，不把它宣告為已內建依賴 |
| [DuckDB 工作負載調整官方文件](https://duckdb.org/docs/current/guides/performance/how_to_tune_workloads) | 大表用查詢／聚合而非全部塞入對話；依記憶體、暫存磁碟與實測批次規劃 | 官方亦列出 OOM 限制；沒有安裝或實測 DuckDB。本版內建的是 CSV/TSV 串流描述統計，非任意資料庫分析 |

## 綜合設計判斷

沒有足夠證據說某個現成海報 skill 能從任意 1–2 TB 混合資料自動做到完整理解、無遺漏、最佳布局且通過使用者審核。因此採分層管線：來源盤點／型別路由 → 可回查證據 → 精選內容包 → 尺寸適配 → 可編輯設計 → 事實、畫面與傳達檢查。箭頭代表工作順序，不代表每層已自動化。

目前可驗證的程式功能與外部工具候選分開記在 [實測與限制](validation.md)。新任務用代表性樣本驗證解析品質及資源，再擴展；資料量增加不會免除圖表與主張的原文核對。
