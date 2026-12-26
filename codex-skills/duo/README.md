# 雙重 AI協作｜duo

## 繁體中文

我用 duo 讓 Codex 和 Claude Code 一起做程式、寫作、研究與規劃。每項實質任務先請 Claude 獨立提案，Codex 完成修改和測試後，再請 Claude 對照原始要求複核成品。所有修改都由 Codex 執行。

**開啟 duo 就會把本對話後續的使用者訊息與成果分享給 Claude。** 請先確認目前工作資料夾可以分享。有不想分享的內容，先關閉 duo 再輸入。

### 需求與安裝

適用於 **Windows 11 本機 Codex**。需要可用的 `CODEX_THREAD_ID`、Codex 內建 Python 3.12 以上、已信任的 `UserPromptSubmit` Hook，以及透過 WinGet 安裝的 Claude Code（`Anthropic.ClaudeCode`）。以 Claude 訂閱帳號登入，`claude auth status` 應顯示 `loggedIn=true`、`authMethod=claude.ai`。Git 專案另需 Git。

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) 的原始文字（Raw），全選複製，貼到本機 Codex 送出。
2. Codex 會從指定的 commit 取得 [skill](./skill/) 並逐檔核對 SHA-256。已有安裝時會**直接整個覆蓋，不詢問、不備份**。倉庫的 [tests](./tests/) 不會安裝。
3. 已有正確的 Hook 就沿用。若需建立或修改 `%USERPROFILE%\.codex\hooks.json`，Codex 會先顯示變更並徵求同意。請在 Codex 檢查並信任 Hook。若找不到技能，重新啟動 Codex。詳見 [Windows 設定](./skill/references/setup.md)。

### 使用

在訊息開頭輸入 `$duo`，或從技能選單選取「雙重 AI協作」。開關只影響目前對話。後續任務不必重複輸入技能名稱。

```text
$duo
請為社區圖書館寫一則 120 字的閉館公告。週三停電，週四照常開館。請告訴讀者如何歸還書籍。
```

輸入 `$duo status` 查詢狀態。傳送 `$duo off` 或「關閉雙重 AI協作」會立即關閉並刪除本對話的 duo 資料，**包括 work 中的所有版本**。正在等待的 Claude 回覆會中止，已經送出的內容無法收回。看到「雙重 AI協作已關閉」才算確認，否則請用 `$duo status` 再查一次。若同時提示部分檔案還在使用中，代表已停止記錄和送出，但檔案還沒刪完，之後每次執行都會再清除。需要保留的成品請先另存。

### Claude 看得到什麼

- **專案與成品**。以最新一次 Hook 的 `cwd` 為準，可用 `ask --project "專案絕對路徑"` 覆寫單次呼叫。家目錄與其上層、桌面、磁碟根目錄及 duo 紀錄目錄都視為沒有專案。無專案時 Codex 將每一版成品存進 `work\`，Claude 從這裡啟動。有專案時 Claude 從專案啟動。兩種情況都只把本對話的 `work\` 加入 `--add-dir`。
- **原話及討論**。每次 `ask` 都附上啟用以來的使用者訊息、先前的 Codex 簡報及 Claude 回覆，分別以約 30,000 字元和 60,000 字元為限。超過時優先保留最新內容，較舊回合只留開頭或省略，並標明截短。
- **Git 變更**。自動附上授權目錄內的 `git diff HEAD` 與未追蹤檔名。差異超過 200,000 位元組時改附統計，請 Claude 直接讀取相關檔案。
- **權限與遮蔽**。只提供 Read、Glob、Grep、WebSearch 和 WebFetch。腳本在記錄及送出前把符合特徵的金鑰換成 `[已遮蔽]`。保留原有禁讀清單，包括 `.env`、`.git`、`.codex` 和 `.claude`。每次呼叫前再掃描專案與 work，暫時禁止讀取疑似含金鑰的檔案並列出檔名。掃描略過 `.git`、`node_modules`、虛擬環境、二進位檔與大於 1 MiB 的檔案。達 5,000 檔或 20 秒上限時會提示掃描未完成，時間只在檔案之間檢查。

掃描會辨識 PEM 私鑰、常見服務金鑰、AWS、Google、Slack 憑證和 JWT。這些類型不看欄位，單獨比對，所以放在佔位符裡也會遮蔽，並禁止讀取檔案。此外也檢查支援的密碼或金鑰欄位，例如 `password`、`api_key`。值須有引號包住，去除首尾空白後至少 8 個字元，才進一步判斷。這條欄位規則會排除可辨識的環境變數引用、函式呼叫、型別註記，以及 `<...>`、`${...}` 這類佔位符。支援的欄位裡的 `YOUR_API_KEY`、`xxxxxxxx`、`********` 等範例仍視為金鑰，送出的文字會遮蔽，含有這種範例的檔案也禁止讀取，因為腳本無法可靠分辨後面有沒有接著真密碼。傳送文字時也會遮蔽明確的 HTTP Bearer 憑證與 AWS 私密存取金鑰。

遮蔽和掃描可能漏掉機密，例如缺少服務特徵且未加引號的密碼，拆成好幾段再相接的密碼（欄位規則只看第一段），或幾把金鑰直接相連、中間沒有分隔的文字。略過掃描的檔案不一定禁止讀取。Git 差異仍會以遮蔽後的文字附上。請只在能分享相關內容的對話中開啟。

### 本機紀錄與用量

資料位於 `%USERPROFILE%\.duo\<對話ID>\`。`cwd.txt` 記錄最近工作目錄，`update.txt` 在第一次呼叫 Claude 時建立，記錄本次開啟的更新檢查結果，`messages.jsonl` 保存使用者原話，`rounds.jsonl` 保存簡報及回覆。每次從關閉轉為開啟都會建立新的資料夾，腳本以資料夾的檔案編號辨認，避免關閉前的請求在重開後才送出，或把回覆寫進重開後的紀錄。關閉時會先建立空白標記 `<對話ID>.<編號>.off`，立即停止記錄和送出，再中止正在等待的 Claude 並刪除資料夾。標記無法建立、duo 仍然開啟時，會回報「目前仍啟用」。讀不到狀態或步驟沒有全部完成時，會回報尚未確認關閉。標記是空白檔案，會一直保留，避免停住很久的舊指令恢復後影響新的對話。若其他程式正在使用裡面的檔案，Windows 可能暫時無法刪除，這時 duo 仍保持關閉，腳本會在之後每次執行時再試著清除，資料夾清除前無法重新開啟。關閉後若有其他程式又把檔案存回 `work\`，duo 不會因此開啟，那個資料夾也會在之後清除。Claude 只能直接讀取這個目錄中的 `work\`。腳本不讀 Codex 對話紀錄檔，亦不使用 `SessionEnd`。

腳本首次執行會將 `%USERPROFILE%\.codex\duo\active\` 的舊標記轉成新格式，維持開啟。轉換後的資料夾會多一個空白的 `<舊標記的檔案編號>.old`，讓轉換途中下達的關閉也能生效。每次執行會清除其他超過 7 天沒有變動的對話資料夾，也一併關閉那些對話的 duo。這些刪除只涵蓋本機的 duo 資料。

正常每項實質任務至少呼叫兩次，有修改可能需要更多次複核。每次都以新的會話要求最新的 Opus、xhigh，最多等模型 360 秒，重送附件會消耗 Claude 訂閱用量。

模型用 Claude Code 的 [`opus` 別名](https://code.claude.com/docs/en/model-config)，新版 Opus 要等 Claude Code 更新後才會用到。**每次開啟 duo 後的第一次呼叫，腳本會用 WinGet 檢查，有新版就直接更新 Claude Code**，不更新其他軟體，下載時會多等一段時間，最多 600 秒。每次開啟只檢查一次，失敗就沿用現有版本。每輪會回報目前指向的 Opus、實際參與的模型，以及是否用到最新的 Opus。判斷方式是 Claude Code 已是最新版，而且實際參與的模型就是別名指向的那一個。更新檢查沒有成功或缺少模型資料時，會說明無法確認。若組織限制可用的模型，或自行改過別名設定，別名可能指向較舊的 Opus，duo 無法察覺。不使用 Fable，因為依方案不同，它在這種呼叫方式下可能直接計入額外用量，不會先詢問。

只有 `mode=claude` 且有有效回覆才算參與。逾時、未登入或額度不足時，Codex 說明缺少的複核並獨立完成。使用者要求雙方同意的動作仍須等待。

### 來源與改編

我（[junru-norple](https://github.com/junru-norple)）將 Chase AI 的 [Council](https://github.com/chaseai-yt/claudex-loop/tree/cd1e259fdf10559630367b808aea75b548723cf8/skills/council)（`cd1e259`）改編為本機 Codex 專用技能。保留首輪簡報不先透露主持方結論、多輪討論和跨模型複核，並參考 `scripts/ask.py`、`scripts/runner.py` 呼叫 Claude、限制工具及解析回覆的做法。

我將角色固定為 Codex 主持和修改、Claude 唯讀提案與複核。每輪開新會話，由腳本附上原話、歷次簡報與回覆、Git 變更，並管理工作目錄與共享成品的存取。另加入對話開關、金鑰遮蔽、檔案掃描及到期清理。

duo 未納入 Gemini／Antigravity、Claude 主持、Codex 擔任受邀模型、多席位選擇與同系列模型替補、寫入回合、Hand-off 委派建置、完整 Loop 流程與計畫核准機制、Council Live 觀看介面、Challenge this，以及 ADR／CONTEXT 格式範本。

保留 Chase AI 的 [MIT 授權原文](./skill/LICENSE)（© 2026 Chase AI）。授權中提到的 Matt Pocock 改編部分，包括 `grill-me-codex` 與 `grill-with-docs-codex` 的第一階段、`CONTEXT-FORMAT.md` 與 `ADR-FORMAT.md`，均未收錄於 duo。

---

## English

I use duo for coding, writing, research and planning in Codex. Claude Code first proposes an independent approach. Codex makes and tests all changes, then asks Claude to check the deliverable against the original request.

**Turning on duo shares your messages and work with Claude from that point on.** Check that you can share the current folder. Turn duo off before entering anything you want to keep private.

### Requirements and installation

Use **local Codex on Windows 11** with `CODEX_THREAD_ID`, the bundled Python 3.12 or later, a trusted `UserPromptSubmit` hook and Claude Code installed through WinGet (`Anthropic.ClaudeCode`). Sign in with a Claude subscription. Run `claude auth status` and check for `loggedIn=true` and `authMethod=claude.ai`. Git projects also need Git.

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) in Raw view. Copy and send the entire prompt in local Codex.
2. Codex retrieves [skill](./skill/) from a pinned commit and verifies each SHA-256 hash. It **replaces an existing installation in full without asking or making a backup**. The [tests](./tests/) stay in the repository.
3. A correct hook stays in place. Codex shows any proposed changes to `%USERPROFILE%\.codex\hooks.json` and waits for approval before writing. Review and trust the hook in Codex. Restart Codex if the skill is missing. See [Windows setup](./skill/references/setup.md) for details.

### Use

Start a message with `$duo` or select 雙重 AI協作 from the skill picker. The switch applies only to this conversation. You can leave the skill name out of follow-up tasks.

```text
$duo
Write a short notice for our neighborhood library. A power outage will close it on Wednesday. It reopens on Thursday. Tell readers how to return books.
```

Use `$duo status` to check the switch. Sending `$duo off` or 關閉雙重 AI協作 turns duo off immediately and deletes this conversation’s local duo data, **including every version in work**. A pending Claude reply is stopped, but anything already sent cannot be withdrawn. It is only confirmed once you see that duo is off, so check `$duo status` otherwise. If it adds that some files are still in use, logging and sending have stopped, but those files are not deleted yet. The script tries again on every later run. Save a separate copy of any deliverables you want to keep.

### What Claude can see

- **Project and deliverables.** The latest hook event supplies the working directory. Use `ask --project "absolute project path"` to override it for one call. The home directory, its ancestors, the desktop, drive roots and duo storage are excluded. With no project, Codex saves each version in `work\` and Claude starts there. Otherwise Claude starts in the project. In both cases, `--add-dir` grants access only to this conversation’s `work\` subfolder.
- **Messages and discussion.** Each `ask` includes user messages since activation, plus earlier Codex briefs and Claude replies. The respective limits are about 30,000 and 60,000 characters. Recent material takes priority. The script marks omissions and retains opening excerpts of older rounds when space allows.
- **Git changes.** Each call includes `git diff HEAD` and untracked filenames within the authorized folder. Above 200,000 bytes, the script sends diff statistics and asks Claude to read the relevant files.
- **Permissions and key masking.** Only Read, Glob, Grep, WebSearch and WebFetch are available. The script replaces recognized keys with `[已遮蔽]` before logging or sending text. The original deny list remains, including `.env`, `.git`, `.codex` and `.claude`. Before each request the script scans the project and work, temporarily blocks files that appear to contain keys, and lists them for Claude. It skips `.git`, `node_modules`, virtual environments, binaries and files over 1 MiB. It flags incomplete scans at 5,000 files or 20 seconds, and checks the time only between files.

The scanner recognizes PEM private keys, common service keys, AWS, Google and Slack credentials, and JWTs. These types are matched on their own, whatever the field, so they are masked and block the file even inside a placeholder. It also checks supported password or key fields, such as `password` and `api_key`, but only quoted literals with at least eight characters after trimming whitespace. This field rule excludes the environment references, function calls and type annotations it recognizes, and placeholders such as `<...>` and `${...}`. In supported fields, examples such as `YOUR_API_KEY`, `xxxxxxxx` and `********` still count as keys. They are masked in outgoing text, and a file that contains one is blocked, because the script cannot reliably tell whether a real password follows. Outgoing text also masks explicit HTTP Bearer credentials and AWS secret access keys.

Masking and scanning can miss secrets, including unquoted passwords without a recognizable service signature, passwords joined from several strings, where the field rule only checks the first one, and keys that directly follow each other without a separator. Files skipped by the scanner may still be readable. Git diffs are attached as masked text. Use duo only when you can share the material.

### Local data and usage

Each conversation has a folder at `%USERPROFILE%\.duo\<thread-ID>\`. It holds the latest working directory in `cwd.txt`, the update check for this activation in `update.txt` (created by the first call to Claude), user messages in `messages.jsonl` and briefs and replies in `rounds.jsonl`. Each activation creates a new folder, which the script recognizes by its file number, so a request made before shutdown is not sent after reopening, and its reply cannot enter the reopened session’s log. Turning duo off first creates an empty marker, `<thread-ID>.<number>.off`, which stops logging and sending at once. It then stops a pending Claude reply and deletes the folder. If the marker cannot be created and duo is still on, it says so. If the state cannot be read or a step did not finish, duo reports that it is not confirmed off. Markers are empty files that stay in place, so a command held up for a long time cannot affect a newer activation. If Windows cannot delete files that another program is using, duo stays off, the script tries again on every later run, and duo cannot be reopened until the folder is gone. If another program saves a file in `work\` after duo was turned off, duo stays off and that folder is removed later as well. Claude can directly read only the `work\` subtree of this folder. The script never reads Codex transcripts or uses a `SessionEnd` hook.

The first run migrates markers from `%USERPROFILE%\.codex\duo\active\` and keeps those conversations active. A migrated folder also holds an empty `<file number of the old marker>.old`, so that turning duo off during the migration still works. Each run removes other conversations’ folders after more than seven days without changes, turning duo off for them. Deletion covers local duo data only.

A substantive task normally uses at least two calls. Revisions may need further reviews. Each call requests the latest Opus at xhigh effort in a fresh session and waits up to 360 seconds for the model. Repeated attachments count toward Claude subscription usage.

duo uses Claude Code's [`opus` alias](https://code.claude.com/docs/en/model-config), which reaches a new Opus release only after Claude Code is updated. **On the first call after you turn duo on, the script checks WinGet and installs a newer Claude Code if there is one.** It updates nothing else. A download adds waiting time, up to 600 seconds. It checks once per activation and keeps the installed version if the update fails. Each round reports the Opus that the alias points to, the models that took part and whether the latest Opus was used. That means Claude Code is up to date and the model behind the alias took part. If the update check did not succeed or model data is missing, duo says it cannot confirm this. If your organization limits the available models or you changed the alias setting, the alias may point to an older Opus, which duo cannot detect. duo does not use Fable, because on some plans this kind of call can bill it to usage credits without asking.

Only `mode=claude` with a valid answer counts as participation. If a call times out, authentication fails or quota runs out, Codex reports the missing review and continues alone. Actions requiring both models’ agreement remain on hold.

### Source and adaptations

I ([junru-norple](https://github.com/junru-norple)) adapted Chase AI’s [Council](https://github.com/chaseai-yt/claudex-loop/tree/cd1e259fdf10559630367b808aea75b548723cf8/skills/council) at `cd1e259` for local Codex. duo retains the independent first proposal, discussion over multiple rounds and cross-model review. The first brief withholds the host’s conclusion. The Claude invocation, tool restrictions and response handling draw on `scripts/ask.py` and `scripts/runner.py`.

I fixed the roles so Codex hosts and edits while Claude proposes and reviews with read-only access. A local script starts a fresh session each round, attaches user messages, prior briefs and replies and Git changes, and manages access to the project and shared work. I also added per-conversation activation, key masking, file scanning and automatic cleanup.

duo omits Gemini via Antigravity, Claude as host, Codex as guest, multi-seat selection and same-family fallback, write rounds, Hand-off builds, the full Loop workflow and its plan approvals, the Council Live viewer, Challenge this, and the ADR and CONTEXT templates.

The [original MIT license](./skill/LICENSE) is preserved unchanged (© 2026 Chase AI). The Matt Pocock adaptations mentioned there are absent from duo. They cover Act 1 of `grill-me-codex` and `grill-with-docs-codex`, plus `CONTEXT-FORMAT.md` and `ADR-FORMAT.md`.
