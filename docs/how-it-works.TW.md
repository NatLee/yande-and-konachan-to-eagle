[English](how-it-works.md) | 繁體中文 · [回到 README](../README.TW.md)

# 運作方式

```mermaid
flowchart TB
    site["yande.re 或 konachan.com<br/>JSON API：/post.json"]
    seen{"已經在<br/>imported.txt？"}
    map["map.yaml<br/>站上的 tag → 你的 tag"]
    wrapper["EagleWrapper<br/>add_from_url()"]
    eagle["Eagle<br/>localhost:41595"]
    skip["略過"]
    history[("imported.txt")]
    config[("config.ini<br/>last_download_max_id")]

    site -->|"上次之後的新貼文，<br/>或 --search TAGS"| seen
    seen -->|否| map
    seen -->|是| skip
    map --> wrapper
    wrapper -->|"本機 HTTP API"| eagle
    eagle -.->|"收下了"| history
    site -.->|"一般執行：<br/>每篇做完就存編號"| config
```

1. 網站的 JSON API 一次給 100 篇：一般執行時是上次之後的所有新貼文，從舊到新；用 `--search` 時是搜尋結果，從新到舊。
   每兩次請求之間停 1 秒，網站忙碌或連線不穩時會自動重試。
2. 列在 `imported.txt` 裡的貼文會略過，同一張圖不會進 Eagle 兩次。
3. `map.yaml` 把站上的 tag 換成你的 tag，不在對應表裡的 tag 不會加。
4. EagleWrapper 把圖片網址、名稱、tags 和註解送到 Eagle 的本機 HTTP API，由 Eagle 自己下載檔案。

## 開發

測試會在本機的隨機 port 起一個假網站和一個假 Eagle，所以不需要網路，也不需要 Eagle。

```bash
pip install -e . pytest
pytest
```

| 檔案 | 用途 |
|---|---|
| `src/yk2eagle/cli.py` | 命令列：選項、訊息、結束代碼 |
| `src/yk2eagle/moebooru.py` | 從網站的 JSON API 讀貼文：分頁、重試、請求之間的間隔 |
| `src/yk2eagle/tag_manager.py` | 讀 `map.yaml`、對應 tag |
| `src/yk2eagle/importer.py` | 透過 EagleWrapper 把每篇交給 Eagle；`--folder`、`--dry-run`、匯入紀錄 |
| `src/yk2eagle/config.py`、`history.py` | `config.ini` 和 `imported.txt` |
| `main.py` | 從原始碼執行同一個指令 |
