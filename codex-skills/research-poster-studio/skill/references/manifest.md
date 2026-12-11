# 最小機械檢查紀錄

只有有助於長任務、版本或交付核對才建立 JSON；短任務可用同等文字紀錄。腳本不要求多一輪使用者操作。

範例：
    {
      "version": "v1",
      "status": "draft",
      "page": {"width_mm": 594, "height_mm": 841},
      "sources": [{"id": "s1", "locator": "report.pdf p.12 fig.4"}],
      "claims": [{"id": "c1", "text": "待核對主張", "status": "unresolved", "source_ids": ["s1"], "displayed": false}],
      "assets": [{"id": "a1", "kind": "raster", "pixel_width": 1800, "pixel_height": 1200, "width_mm": 180, "height_mm": 120}],
      "checks": {"evidence": "not_checked", "visual": "not_checked", "dimensions": "not_checked", "editability": "not_checked", "delivery": "not_checked"},
      "required_checks": ["evidence", "visual", "dimensions", "editability", "delivery"],
      "required_deliverables": ["editable_design", "print_pdf"],
      "deliverables": {},
      "user_approval": {"accepted": false, "version": null},
      "saved": false
    }

locator 必須是真實位置、頁碼、圖號、儲存格或網址。另記 OCR/衝突核對狀態。verified、qualified 需來源；qualified 需非空 qualification 且在海報保留該限制。

assets 可用 raster、vector、text。點陣圖記像素及實際放置大小；腳本只算有效 PPI，低於 150 給提示，不是一律禁止或足以保證合格的門檻。依內容與印刷商要求另判斷。

deliverables 對應實際檔案或有效設計連結。腳本只檢查非空，不驗證連結、檔案或私有工具；不可造假。

用 observed_page（width_mm、height_mm）記正規化的實際頁面寬高。不要把含出血 MediaBox 誤當 trim；必要時核對 TrimBox 與印刷規格。

只有真實檢查通過才設 pass。self_checked、awaiting_user_review、accepted 必須有必要 checks 與交付；accepted 額外要求同版本使用者確認及 saved: true。確定不適用的 check 可移出 required_checks，不能為通過程式而移除必要要求。

大量資料任務加 `corpus`：task_id、scan_state、coverage_note（宣告範圍、未讀／排除、各解析缺口）、material_gaps 陣列（每項 status 為 open/resolved/disclosed_limitation，及 resolution）。Ready 狀態要求盤點 complete、非空 coverage_note、沒有 open material gap，並且 `checks.source_freshness` 真實 pass；不要求所有不相關資料全文讀完。若不可存取的來源可能改變主結論，不能把它改為不重要而通過，應降級結論或處理阻塞。

加 `reader_questions` 陣列，每項有 question、poster_answer、poster_location。Ready 至少 3 題，答案及位置來自已渲染海報；有 3 個非空字串不代表自動驗證可讀性。預檢僅查紀錄一致性。
