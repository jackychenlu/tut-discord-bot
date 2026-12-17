# tut-discord-bot

2020 年的 Discord bot 學習專案（入/離開伺服器歡迎訊息、`cmds/` 指令模組），**已封存、不再維護**，保留作學習紀錄。

> English summary: An archived 2020 Discord bot learning project (welcome/leave messages, command modules). Unmaintained; kept for reference.

## ⚠️ 安全警示（重要）
本 repo 的 **git 歷史中曾出現真實型態的 Discord token**。目前檔案已清空、程式改為只從環境變數讀 token，但**改 repo 不能止血**：在原 token 被重置/刪除 Application 之前，請勿宣稱或假設它已安全，也不要重用該 token。清史（force-push）未執行。

## 執行（若仍想試）
```bash
pip install -r requirements.txt
cp setting.example.json setting.json   # 填頻道 ID；setting.json 已 gitignore
DISCORD_TOKEN=<your-token> python bot.py
```
Token 一律用環境變數 `DISCORD_TOKEN` 注入，不要寫進任何檔案後 commit。需在 Discord Developer Portal 開啟 Server Members 與 Message Content intents。

授權 MIT，見 [LICENSE](LICENSE)；安全回報見 [SECURITY.md](SECURITY.md)。
