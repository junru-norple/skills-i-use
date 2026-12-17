# 在 Windows 設定雙重 AI協作

1. 把整個 `duo` 資料夾放進 `$HOME\.agents\skills`。本版使用 Codex 桌面版隨附的 Python 和 WinGet 的 `Anthropic.ClaudeCode`。先在 Claude Code CLI 用 Claude 訂閱帳號登入，確認 `claude auth status`。指令稿只使用本機 WinGet 套件內的執行檔。
2. 持續提醒需要使用者層級的 Hook。以下 PowerShell 只產生設定片段，不寫檔。在 `$HOME\.codex\hooks.json` 將產生的物件加入 `hooks.UserPromptSubmit` 陣列。若檔案不存在，可從 `{"hooks":{"UserPromptSubmit":[]}}` 開始。保留原有設定，已有相同命令就跳過。

```powershell
$py = (Resolve-Path "$HOME\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -ErrorAction Stop).Path.Replace('\','/')
$script = (Resolve-Path "$HOME\.agents\skills\duo\scripts\duo.py" -ErrorAction Stop).Path.Replace('\','/')
$command = '"{0}" -I -X utf8 "{1}" hook' -f $py,$script
@{hooks = @(@{type = 'command'; command = $command; timeout = 5})} | ConvertTo-Json -Depth 5
```

3. 在 Codex 檢查該命令和指令稿，確認信任這條 Hook。開新對話選用 `$duo`，下一輪不提技能名稱，交付一項簡短寫作任務。檢查是否有兩次有效的 Claude 回覆。傳「關閉雙重 AI協作」後再試，應不再呼叫 Claude。

Hook 只依對話開關提醒 Codex。Claude 會收到 Codex 提供的任務摘要。提供專案路徑時也能讀取專案內容。檔名排除清單無法涵蓋所有私密資料，敏感內容請只傳去識別摘要。若要移除，先關閉使用中的對話模式，從設定移除這條命令後才移除技能。
