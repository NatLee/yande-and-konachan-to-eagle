[English](usage.md) | 繁體中文 · [回到 README](../README.TW.md)

# 使用方式

## 安裝

需要 Python 3.9 以上，而且 Eagle 要開著（在同一台電腦，或另一台電腦，見[Eagle 在另一台電腦](#eagle-在另一台電腦)）。

```bash
pipx install git+https://github.com/NatLee/yande-and-konachan-to-eagle
```

[pipx](https://pipx.pypa.io/) 會把命令列工具裝在獨立的環境裡。裝好後有 `yande-and-konachan-to-eagle` 指令，
也可以用短名 `yk2eagle`。用 `pip install git+https://github.com/NatLee/yande-and-konachan-to-eagle` 也可以。

從原始碼執行，2023 年的用法照樣能用：

```bash
git clone https://github.com/NatLee/yande-and-konachan-to-eagle
cd yande-and-konachan-to-eagle
pip install -r requirements.txt
python main.py --help
```

## 快速上手

打開 Eagle，找一個工作資料夾，先預覽會匯入什麼：

```bash
yande-and-konachan-to-eagle --target yande --dry-run --limit 5
```

```text
INFO     No config file at ./config.ini: using the defaults (dry run, nothing written).
INFO     No tag map at map.yaml: using the example map (dry run, nothing written).
INFO     Last download Max. ID: 0
#1 [s] yande.re_1_beach_sky.jpg -> 海邊, 海灘
#2 [s] yande.re_2_autumn_bicycle.jpg -> 秋天, 腳踏車
#3 [s] yande.re_3_apple.jpg -> 蘋果
#4 [s] yande.re_4_bear_forest.jpg -> 熊
#5 [s] yande.re_5_long_hair.jpg -> (no tags from the map)
Post ID 5: 100%|██████████| 5/5 [00:00<00:00, 651.75post/s]
INFO     Dry run: 5 would be added to Eagle, 0 already imported, 0 without a file. Nothing was sent to Eagle and no file was written.
```

每一行依序是貼文編號、分級（`s` 全年齡、`q` 有點擦邊、`e` 成人）、在 Eagle 裡的名稱，以及從對應表得到的 tag。
沒問題的話，拿掉 `--dry-run`：

```bash
yande-and-konachan-to-eagle --target yande --limit 5
```

```text
WARNING  Path [./config.ini] does not exist!
WARNING  Creating default config file to the specific path!
Default content of the config:
----
[yande]
site = https://yande.re
last_download_max_id = 0
[konachan]
site = https://konachan.com
last_download_max_id = 0

----

WARNING  Path [map.yaml] does not exist! Created it from the example map: edit it to give the images your own tags.
INFO     Eagle 4.0.0 (build 20260327) at http://localhost:41595
INFO     Last download Max. ID: 0
Post ID 5: 100%|██████████| 5/5 [00:00<00:00, 68.13post/s]
INFO     Done: 5 added to Eagle, 0 already imported, 0 without a file, 0 refused by Eagle.
```

（上面兩段輸出是對 [`tests/fakes.py`](../tests/fakes.py) 裡的假網站和假 Eagle 跑出來的，所以貼文和 Eagle 版本都是編的。
進度條會在原地更新，這裡只列出最後的樣子。）

第一次執行會在目前的資料夾建立 `config.ini` 和 `map.yaml`。編輯 `map.yaml`，把 tag 改成你習慣的名字。
之後再跑同一個指令，會從上次處理到的貼文接著做。新的 `config.ini` 從編號 0 開始，所以第一次執行如果不加 `--limit`，
會把整個站從頭跑一遍；只想要接下來的新圖，就把 `config.ini` 的 `last_download_max_id` 改成最近的貼文編號。

## 範例

```bash
# 全年齡的海邊圖，最新的 20 張，放進 Eagle 的「Beach」資料夾（沒有就建立）
yande-and-konachan-to-eagle --target yande --search "beach rating:s" --limit 20 --folder Beach

# 評分最高的風景圖，不是最新的：網站看得懂的搜尋都能用
yande-and-konachan-to-eagle --target yande --search "landscape order:score" --limit 50

# 再匯入一次某一篇，例如之前被 Eagle 拒收的
yande-and-konachan-to-eagle --target yande --search id:12345

# 每個站分開設定，各自有進度、對應表和匯入紀錄
yande-and-konachan-to-eagle --target konachan --config_path ~/eagle-import/konachan.ini --yaml_path ~/eagle-import/map.yaml
```

`--search` 的寫法和網站的搜尋框一樣：tag、`rating:s`、`order:score`、`id:12345`，或是用 `-tag` 排除某個 tag。

### Eagle 在另一台電腦

從其他裝置呼叫 Eagle 時，需要 Eagle 的 API 權杖（在 Eagle 的「偏好設定 › Developer」）。把權杖放進環境變數
`EAGLE_API_TOKEN`（EagleWrapper 會從這裡讀），再指定那台電腦的位址：

```bash
export EAGLE_API_TOKEN=your-token-here
yande-and-konachan-to-eagle --target yande --eagle-url http://192.168.1.20:41595
```

## 選項

```text
usage: yande-and-konachan-to-eagle [-h] [--config_path CONFIG_PATH] [--yaml_path YAML_PATH]
                                   [--target {yande,konachan}] [--search TAGS] [--limit N]
                                   [--folder NAME] [--dry-run] [--history-path PATH]
                                   [--eagle-url EAGLE_URL] [--version]
```

| 選項 | 用途 | 預設 |
|---|---|---|
| `--config_path` | 設定檔的位置，沒有就用預設值建立 | `./config.ini` |
| `--yaml_path` | tag 對應表的位置，沒有就從範例建立 | `map.yaml` |
| `--target` | 要抓哪個站：`yande` 或 `konachan` | `konachan` |
| `--search TAGS` | 改成匯入搜尋結果（從新到舊），寫法和網站的搜尋框一樣 | 不搜尋，匯入新貼文 |
| `--limit N` | 最多看 N 篇（已經匯入過的也算） | 不限 |
| `--folder NAME` | 放進這個 Eagle 資料夾（名稱或 ID，子資料夾也找；沒有就建立） | 不放資料夾 |
| `--dry-run` | 只列出會匯入什麼：不連 Eagle，也不寫任何檔案 | 關 |
| `--history-path` | 已匯入紀錄的位置 | 設定檔旁邊的 `imported.txt` |
| `--eagle-url` | Eagle 的位址；另一台電腦時也要設 `EAGLE_API_TOKEN` | `http://localhost:41595` |
| `--version` | 顯示版本 | |

前三個選項的名稱和預設值和 2023 年的版本一樣。完整說明用 `yande-and-konachan-to-eagle --help` 查看。
