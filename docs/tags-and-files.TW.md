[English](tags-and-files.md) | 繁體中文 · [回到 README](../README.TW.md)

# tag 和檔案

## tag 對應表

`map.yaml` 列出站上的 tag，以及你想在 Eagle 裡看到的 tag。第一次執行時會複製一份[範例對應表](../src/yk2eagle/map.example.yaml)，
裡面有幾十個常見 tag 的中文名稱，你可以往上加：

```yaml
beach:
- 海邊
- 海灘
miko: 巫女服      # 只有一個 tag 時可以不寫成清單
animal_ears:
- 獸耳
```

只有對應表裡有的 tag 會進 Eagle。網站上的 tag 比範例多很多，想要的就自己加上去。tag 名稱就是網站上的寫法（看貼文的 tag 清單）。

## 匯入到 Eagle 的內容

| Eagle 欄位 | 內容 | 例子 |
|---|---|---|
| 名稱 | 圖片網址最後的檔名，空格換成底線 | `yande.re_12345_beach_sky.jpg` |
| 標籤 | 用 `map.yaml` 換過的 tag | `海邊`、`海灘` |
| 網址 | 圖片網址 | `https://files.yande.re/image/…/yande.re%2012345%20beach%20sky.jpg` |
| 註解 | `AUTO_DOWNLOAD`、加入的時間，以及貼文的原始出處（有的話） | `AUTO_DOWNLOAD`<br>`2026-11-04 09:30:00.123456`<br>`https://example.com/art/1` |
| 資料夾 | `--folder` 指定的資料夾，沒指定就不放 | `Beach` |

這些和 2023 年的版本送的一樣，新舊匯入的圖在 Eagle 裡看起來一致。

## 會留下的檔案

| 檔案 | 內容 | 說明 |
|---|---|---|
| `config.ini`（`--config_path`） | 每個站的網址，以及 `last_download_max_id`：一般執行最後處理到的貼文 | 沒有就用預設值建立；每篇做完就存，按 Ctrl+C 也不會丟進度 |
| `map.yaml`（`--yaml_path`） | 你的 tag 對應表 | 沒有就從範例建立 |
| `imported.txt`（`--history-path`，預設在設定檔旁邊） | 每篇被 Eagle 收下的貼文一行：`<站名> <貼文編號>` | 刪掉某一行，那篇就能再匯入一次 |

`--dry-run` 會讀這些檔案，但不會寫入。
