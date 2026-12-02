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

1. `SKILL.md` 保留目前 Work 的回覆正文、`/i-have-adhd` 描述與 Hermes metadata；公開包省略目前 Work 格式驗證器不接受的 `disable-model-invocation` 檔頭欄位。不是升級到最新上游版本。
2. `agents/openai.yaml` 保留目前 Work 的顯示文字、預設提示與 `allow_implicit_invocation: true`；省略無可核對再散布授權的圖示、圖示欄位與宿主產品清單。
3. 不附與 Work 無關的 `agents/gemini.toml`；保留原作者 MIT 條款，補上來源與逐檔雜湊。

2026-12-02 相容性修正：新安裝使用的格式驗證器不接受 `disable-model-invocation`。公開包僅移除這個檔頭欄位，正文、原作者 MIT 授權與 UI 的 `allow_implicit_invocation: true` 保持不變。使用者可透過技能選單明確選取；本次沒有更動維護者已安裝的技能，也沒有宣稱完成另一個帳號的首次安裝。

The public package preserves the current Work response rules, the /i-have-adhd description and Hermes metadata. It removes only the unsupported disable-model-invocation frontmatter key so the package conforms to the current Work format validator. The upstream 0.2.0 body, exact MIT notice and UI allow_implicit_invocation: true policy remain unchanged. This is not an upstream upgrade or a change to the maintainer's installed skill. A separate-account first installation has not been demonstrated.
