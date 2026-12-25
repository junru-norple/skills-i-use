# 在 Windows 設定雙重 AI協作

## 準備環境

使用 Windows 11 本機 Codex，確認終端機有 `CODEX_THREAD_ID`、Codex 內建 Python 3.12 以上及透過 WinGet 安裝的 `Anthropic.ClaudeCode`。在 Claude Code 以訂閱帳號登入。腳本只使用下列執行檔。Git 用於提供專案變更。

```powershell
$py = "$HOME\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
$claude = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Anthropic.ClaudeCode_Microsoft.Winget.Source_8wekyb3d8bbwe\claude.exe"
[bool]$env:CODEX_THREAD_ID
& $py -I -X utf8 --version
& $claude auth status | ConvertFrom-Json | Select-Object loggedIn,authMethod
```

預期結果為 `True`、Python 版本、`loggedIn=True` 和 `authMethod=claude.ai`。詳細參數見 [Claude Code CLI](https://code.claude.com/docs/en/cli-reference)。

腳本用 `opus` 別名取得最新的 Opus。別名指向哪一版由 Claude Code 的版本決定，而 [WinGet 版預設不會自動更新](https://code.claude.com/docs/en/setup)，所以每次開啟 duo 後的第一次 `ask` 會執行 `winget upgrade --id Anthropic.ClaudeCode --exact --source winget --silent --disable-interactivity`。其他 Claude Code 視窗正在執行時，更新可能失敗，duo 會沿用現有版本並回報無法確認是否為最新的 Opus。每次開啟只檢查一次，要重新檢查就關閉再開啟。若組織限制可用的模型，或自行設定過 `ANTHROPIC_DEFAULT_OPUS_MODEL`，[別名可能指向較舊的 Opus](https://code.claude.com/docs/en/model-config)，duo 無法察覺。

## 安裝及 Hook

將倉庫的 `codex-skills/duo/skill/` **內容**安裝到 `%USERPROFILE%\.agents\skills\duo\`，讓 `SKILL.md` 位於最上層。更新時整個覆蓋該技能，不詢問、不備份。不要安裝 `tests/`。

以下 PowerShell 只產生 [UserPromptSubmit](https://developers.openai.com/codex/hooks/) 設定片段，不會寫入檔案。

```powershell
$py = (Resolve-Path "$HOME\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" -ErrorAction Stop).Path.Replace('\','/')
$script = (Resolve-Path "$HOME\.agents\skills\duo\scripts\duo.py" -ErrorAction Stop).Path.Replace('\','/')
$command = '"{0}" -I -X utf8 "{1}" hook' -f $py,$script
@{hooks = @(@{type = 'command'; command = $command; timeout = 5})} | ConvertTo-Json -Depth 5
```

檢查 `%USERPROFILE%\.codex\hooks.json` 的 `hooks.UserPromptSubmit` 陣列。有一條相符的 duo 命令就保留。若缺少、內容不同或重複，先顯示確切的 JSON 變更，取得使用者同意才建立或修改。保留其他設定。檔案不存在時可從 `{"hooks":{"UserPromptSubmit":[]}}` 開始。不設定 SessionEnd。在 Codex 檢查命令與腳本，確認信任 Hook。找不到技能時重新啟動 Codex。

## 讀取範圍與驗證

- 新對話用 `$duo` 開啟。另送一則有獨特小細節的寫作要求，確認提案與複核各有一次有效 `mode=claude`，且 Claude 看得到原話及成品。純開關不呼叫模型。
- 驗證原話傳遞時，選一個全新的公開測試字串，只在使用者原話中給出。明確要求 Claude 在首輪回覆逐字引用一次，並要求 Codex 在每次簡報只描述引用要求，成品也不放該字串。關閉前逐筆檢查 `rounds.jsonl` 的 `brief` 均無該字串，且首筆 `answer` 有完整字串。之後自動附上的先前回覆仍屬於 `answer`。
- `$duo status` 可查本對話的 `project` 和 `work`。Hook 在每則訊息更新工作目錄，家目錄、家目錄的上層、桌面、磁碟根目錄及 duo 紀錄目錄不作為專案。手動覆寫使用 `ask --project "專案絕對路徑"`。
- 第一次執行會把 `%USERPROFILE%\.codex\duo\active\<對話ID>` 的舊標記轉換到 `%USERPROFILE%\.duo\<對話ID>\`，保持啟用。新目錄含 `cwd.txt`、`messages.jsonl`、`rounds.jsonl` 及 `work\`，第一次 `ask` 會再建立 `update.txt`。在這個目錄內，Claude 只可直接讀取 `work\`。腳本遮蔽金鑰後附上原話與先前回合。無專案時 Claude 從 work 啟動，Codex 先把每版成品存進 work。`.codex` 仍禁止讀取。
- 關閉再開會建立新的資料夾。每個指令開始時先記下資料夾的檔案編號，編號不同就不記錄、不送出，也不刪除新的檔案。舊版對話保留既有紀錄，其中的 `session_id.txt` 不再使用。`update.txt` 記錄本次啟用的更新檢查結果。同時有多個 `ask` 時，只有第一個會檢查更新。
- 遮蔽與有上限的掃描可能漏掉機密。開啟前請確認目前資料夾與後續訊息都能交給 Claude。需要保留的成品請另存，再傳「關閉雙重 AI協作」或 `$duo off`。確認本對話資料夾已刪除，下一項任務不再呼叫 Claude。關閉時會在 `%USERPROFILE%\.duo\` 留下空白標記 `<對話ID>.<編號>.off`，會一直保留，避免停住很久的舊指令影響重開後的對話。若 `off` 的 `active` 為 `false` 且有 `notice`，代表檔案仍在使用中，標記會讓 duo 保持關閉，之後每次執行都會再試著清除，資料夾清除前無法重新開啟。若 `active` 為 `null`，代表還不能確認已關閉，例如同一個對話的另一個 duo 程序占用鎖定檔超過 3 秒，或檔案暫時無法讀取或清除。請用 `status` 確認 `active` 為 `false`。若為 `true`，代表可能又被重新開啟，先問使用者，不要自行重複關閉，以免刪掉新的成品。`%USERPROFILE%\.duo\lock` 是空的鎖定檔，用來避免同一個對話的多個 duo 程序同時讀寫，不同對話互不等待。腳本每次執行會清理其他超過 7 天未變動的對話。
- 若要移除，先在啟用的對話中關閉協作。顯示 Hook 移除內容並獲同意後，只移除 duo 的命令，再移除技能。
