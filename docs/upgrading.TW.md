[English](upgrading.md) | 繁體中文 · [回到 README](../README.TW.md)

# 從 2023 年的版本升級

呼叫方式不用改：`--config_path`、`--yaml_path`、`--target` 的名稱和預設值都一樣，`python main.py` 照樣能用，
`config.ini` 會從同一個貼文編號接著做。你會注意到的差別：

- 貼文改從網站的 JSON API 拿，一次 100 篇，不再一個編號抓一次網頁。快很多，對網站的負擔也小很多；進到 Eagle 的內容和以前一樣。
- 出問題時是一行清楚的說明，不再是一大段 traceback。被 Eagle 拒收的貼文會列在最後，以前是默默不見。
- 找不到 `map.yaml` 時會從範例建立。範例搬到了 [`src/yk2eagle/map.example.yaml`](../src/yk2eagle/map.example.yaml)。
- 新選項：`--search`、`--limit`、`--folder`、`--dry-run`、`--history-path`、`--eagle-url`、`--version`，以及 `imported.txt` 匯入紀錄。
- EagleWrapper 從 1.1.1 換成 2.x，`pip install -r requirements.txt` 會一併處理。
