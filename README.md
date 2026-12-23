# tut-discord-bot

2020 年的 Discord bot 學習專案（入/離開伺服器歡迎訊息、`cmds/` 指令模組），**已封存、不再維護**，保留作學習紀錄。

> English summary: An archived 2020 Discord bot learning project (welcome/leave messages, command modules). Unmaintained; kept for reference.

## 執行（若仍想試）
```bash
pip install -r requirements.txt
cp setting.example.json setting.json   # 填頻道 ID；setting.json 已 gitignore
DISCORD_TOKEN=<your-token> python bot.py
```
可用的指令是 `f!ping`（延遲）和 `f!pic`（隨機貼一張 `pic/` 的圖，圖是用程式畫的）。測試不需要 token，也不會連線：`python -m unittest`。

Token 一律用環境變數 `DISCORD_TOKEN` 注入，不要寫進任何檔案後 commit。需在 Discord Developer Portal 開啟 Server Members 與 Message Content intents。

授權 MIT，見 [LICENSE](LICENSE)；安全回報見 [SECURITY.md](SECURITY.md)。
