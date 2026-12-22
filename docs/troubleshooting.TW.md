[English](troubleshooting.md) | 繁體中文 · [回到 README](../README.TW.md)

# 出問題時

工具會停下來，用一行字說明發生什麼事。在那之前的進度都已經存好。

| 訊息開頭 | 意思 | 怎麼辦 |
|---|---|---|
| `Eagle is not answering at http://localhost:41595` | Eagle 沒開，或在別的位址 | 打開 Eagle；或用 `--eagle-url`；或先用不需要 Eagle 的 `--dry-run` |
| `https://konachan.com turned the request away with a "check your browser" page` | 網站的機器人檢查（Cloudflare）目前不讓你的網路用程式存取。2026 年 11 月我們連 konachan.com 時就遇到 | 晚點再試，或換個網路。工具不會嘗試繞過這類檢查 |
| `... still says "too many requests" (HTTP 429)` | 網站要你放慢速度，工具等過也重試過了 | 等一陣子再跑 |
| `Cannot reach https://yande.re` | 沒有網路，或 `config.ini` 裡的 `site` 位址寫錯 | 檢查網路和位址 |
| `Eagle refused: #123`（在最後） | Eagle 沒收下那張圖，例如不支援的檔案 | 原因記在上面幾行；用 `--search id:123` 重試 |
| `Cannot read the tag map map.yaml` | YAML 寫壞了，或不是對應表的格式 | 訊息會說明哪裡不對；見 [tag 對應表](tags-and-files.TW.md#tag-對應表) |
