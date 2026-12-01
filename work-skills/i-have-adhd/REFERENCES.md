# I Have ADHD：來源與授權 / Sources and license

查核日期 / Checked: 2026-12-02.

| 項目 / Item | 內容 / Record |
|---|---|
| 原作者 / Original author | Ayoub Ghriss |
| 原始專案 / Upstream | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) |
| 採用版本 / Base version | [0.2.0 package.json](https://github.com/ayghri/i-have-adhd/blob/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d/package.json) |
| 固定來源 / Pinned skill | [SKILL.md](https://github.com/ayghri/i-have-adhd/blob/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d/skills/i-have-adhd/SKILL.md) |
| 授權 / License | [MIT](https://github.com/ayghri/i-have-adhd/blob/7680cebf7e0ee3bdd5f7c44104baab573b6b3d5d/LICENSE)，完整原文與著作權聲明隨包保留 / exact upstream notice included |
| Work 整理與維護 / Work adaptation and maintenance | junru-norple，與 ChatGPT 協作 / with ChatGPT assistance |
| 來源關係 / Relationship | 直接改編；上游 0.2.0 與目前 Work 的正文逐位元組相同，差異在檔頭與宿主設定 / direct adaptation; body matches 0.2.0 exactly |

## 本次公開封裝 / Publication changes

1. `SKILL.md` 完整保留目前 Work 的內容，包括 `/i-have-adhd` 描述、`disable-model-invocation: true` 與 Hermes metadata。不是升級到最新上游版本。
2. `agents/openai.yaml` 保留目前 Work 的顯示文字、預設提示與 `allow_implicit_invocation: true`；省略無可核對再散布授權的圖示、圖示欄位與宿主產品清單。
3. 不附與 Work 無關的 `agents/gemini.toml`；保留原作者 MIT 條款，補上來源與逐檔雜湊。

目前 Work 的兩個呼叫設定表達不同方向：`disable-model-invocation: true` 與 `allow_implicit_invocation: true`。本次如實保留並揭露，不推定宿主優先順序，也不宣稱一定自動啟動或一定不自動啟動。使用時建議透過 Skill 選單明確選取。本次未修改已安裝技能，也沒有重新上傳新版 ZIP 驗證宿主匯入。

The full current Work SKILL.md is preserved. The upstream 0.2.0 body is identical; this is not an update to the latest upstream release. The published UI metadata retains the installed invocation policy and default prompt, while omitting unverified icons and host product declarations. The Work-unrelated Gemini configuration is excluded. The two invocation flags point in different directions, so this snapshot does not promise which one a host will honor. Explicit selection is the documented usage. No installed skill is changed and no fresh ZIP import is claimed.
