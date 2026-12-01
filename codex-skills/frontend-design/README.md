# frontend-design

## 繁體中文

讓 Codex 在製作網頁與介面時，更重視字體、配色、版面與整體風格。

適用於 **Windows 11 的本機 Codex Desktop／CLI**。這份 README 是使用說明，`INSTALL_PROMPT.txt` 是交給 Codex 的安裝指令。

### 安裝

1. 開啟 [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) 的原始文字（Raw），或下載後開啟。
2. 全選並複製內容，貼到本機 Codex 對話送出。
3. 查看 Codex 的安裝結果；安裝完成後若找不到 Skill，重新啟動 Codex。

已安裝者不必重裝。Prompt 要求 Codex 先檢查，找到既有安裝就停止。

### 使用

在 Codex 輸入框輸入 `$frontend-design`，或從 Skill 選單選取 `frontend-design`，再描述需求。

CLI 範例：

```text
$frontend-design
製作一個獨立書店的響應式首頁，包含精選書籍與活動資訊。
```

### 來源與調整

作者：Anthropic · [上游來源與選用版本](https://github.com/anthropics/skills/tree/b29e7cf65e5cb78a5ac33d582270551bc74a14eb/skills/frontend-design) · [上游授權：Apache-2.0](https://github.com/anthropics/skills/blob/b29e7cf65e5cb78a5ac33d582270551bc74a14eb/skills/frontend-design/LICENSE.txt)

安裝使用固定版本 `b29e7cf`，保留上游 `SKILL.md` 和 `LICENSE.txt` 的原始內容。Codex 的 `agents/openai.yaml` 設有 `policy.allow_implicit_invocation: false`，與我的本機手動呼叫設定一致。

已核對本機安裝的版本及手動設定。更新後的安裝 Prompt 尚未重跑。

---

## English

Helps Codex create web pages and interfaces with more deliberate typography, colors, layout, and visual style.

For **local Codex Desktop / CLI on Windows 11**. This README is the usage guide; `INSTALL_PROMPT.txt` contains the instructions to give Codex.

### Install

1. Open [INSTALL_PROMPT.txt](./INSTALL_PROMPT.txt) in Raw view, or download and open it.
2. Copy the entire contents and send them in a local Codex conversation.
3. Read the installation result. If installation succeeds but the Skill is missing, restart Codex.

The prompt instructs Codex to check first and stop if an installation exists, without reinstalling it.

### Use

Enter `$frontend-design` in Codex or select `frontend-design` from the Skill picker, then describe the task.

CLI example:

```text
$frontend-design
Build a responsive homepage for an independent bookstore,
including featured books and upcoming events.
```

### Source and adaptations

Author: Anthropic · [Upstream source and selected revision](https://github.com/anthropics/skills/tree/b29e7cf65e5cb78a5ac33d582270551bc74a14eb/skills/frontend-design) · [Upstream license: Apache-2.0](https://github.com/anthropics/skills/blob/b29e7cf65e5cb78a5ac33d582270551bc74a14eb/skills/frontend-design/LICENSE.txt)

Installation uses the pinned revision `b29e7cf` and preserves the upstream `SKILL.md` and `LICENSE.txt` byte for byte. In Codex, `agents/openai.yaml` sets `policy.allow_implicit_invocation: false`, matching my local explicit-invocation setup.

The installed revision and explicit-invocation setting have been verified locally. The revised installation prompt has yet to be rerun.
