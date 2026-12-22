<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/NatLee/yande-and-konachan-to-eagle/main/docs/images/hero-dark.png">
    <img src="https://raw.githubusercontent.com/NatLee/yande-and-konachan-to-eagle/main/docs/images/hero-light.png" alt="yande-and-konachan-to-eagle：從 yande.re 或 konachan.com 的 JSON API 拿到貼文，map.yaml 把站上的 tag 換成你的 tag（beach 變成 海邊、海灘），再由 EagleWrapper 的 add_from_url 連同名稱、tags 和 AUTO_DOWNLOAD 註解放進 Eagle。config.ini 記住上次的貼文編號，imported.txt 讓匯入過的貼文不再重複。">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/NatLee/yande-and-konachan-to-eagle/actions/workflows/test.yml"><img src="https://github.com/NatLee/yande-and-konachan-to-eagle/actions/workflows/test.yml/badge.svg" alt="Test"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2FNatLee%2Fyande-and-konachan-to-eagle%2Fmain%2Fpyproject.toml" alt="Python 版本"></a>
  <a href="https://pypi.org/project/EagleWrapper/"><img src="https://img.shields.io/pypi/v/EagleWrapper?label=built%20with%20EagleWrapper" alt="使用 EagleWrapper 製作"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/NatLee/yande-and-konachan-to-eagle" alt="授權：MIT"></a>
</p>

[English](README.md) | [繁體中文](README.TW.md)

把 [yande.re](https://yande.re) 和 [konachan.com](https://konachan.com) 上的圖收進圖片管理軟體 [Eagle](https://eagle.cool/)，而且 tag 是你自己取的名字。工具會向網站要新的貼文（或你指定的搜尋結果），把站上的英文 tag 換成你的 tag，再把每張圖交給 Eagle，由 Eagle 下載進你的圖庫。

- **用你的 tag**：一份小小的 YAML 對應表決定每個 tag 叫什麼，表裡沒有的就不加。
- **接著上次做**：之後再跑一次，會從上次處理到的貼文繼續。
- **不會重複**：匯入過的貼文會略過。
- **和網站一樣搜尋**：tag、`rating:s`、`order:score`，或只抓某一篇。
- **先看再匯入**：`--dry-run` 只列出結果，什麼都不動。
- **不給網站添麻煩**：一次請求拿 100 篇，中間會停一下。

> 注意：這兩個站都有成人內容。不加條件直接執行時，會匯入所有分級，和以前一樣。只想要全年齡的圖，
> 搜尋時加上 `rating:s`，就像快速上手的最後一個指令。

## 快速上手

需要 Python 3.9 以上和 [pipx](https://pipx.pypa.io/)，而且 Eagle 要在同一台電腦開著。

```bash
pipx install git+https://github.com/NatLee/yande-and-konachan-to-eagle
```

找一個工作資料夾，然後：

```bash
# 先看會匯入什麼，不會連 Eagle
yande-and-konachan-to-eagle --target yande --dry-run --limit 5

# 匯入這五篇
yande-and-konachan-to-eagle --target yande --limit 5

# 全年齡的海邊圖，最新的 20 張，放進 Eagle 的「Beach」資料夾
yande-and-konachan-to-eagle --target yande --search "beach rating:s" --limit 20 --folder Beach
```

第一次執行會在目前的資料夾建立 `config.ini` 和 `map.yaml`。編輯 `map.yaml`，把 tag 改成你習慣的名字：

```yaml
beach:
- 海邊
- 海灘
animal_ears:
- 獸耳
```

**第一次執行記得加 `--limit`。** 新的 `config.ini` 從編號 0 開始，不加的話會把整個站從頭跑一遍。只想要接下來的新圖，就把 `last_download_max_id` 改成最近的貼文編號。

## 文件

| 文件 | 內容 |
|---|---|
| [使用方式](docs/usage.TW.md) | 從原始碼執行、第一次執行的完整過程、更多範例、Eagle 在另一台電腦、所有選項 |
| [tag 和檔案](docs/tags-and-files.TW.md) | tag 對應表、匯入到 Eagle 的內容、工具會留下的檔案 |
| [出問題時](docs/troubleshooting.TW.md) | 每個訊息的意思和處理方式 |
| [運作方式](docs/how-it-works.TW.md) | 一篇貼文怎麼進到 Eagle、測試和程式結構 |
| [從 2023 年的版本升級](docs/upgrading.TW.md) | 呼叫方式不用改，以及你會注意到的差別 |
| [自己寫 Eagle 腳本](docs/eaglewrapper.TW.md) | 用 EagleWrapper 的完整範例 |

## 這個工具是用 EagleWrapper 做的

工具裡所有和 Eagle 溝通的部分，都是 [EagleWrapper](https://github.com/NatLee/eagle-wrapper)，一個呼叫 Eagle 本機 HTTP API 的 Python 套件。如果你也有想用 Eagle 做的事（抓別的網站、整理 tag、備份），可以[從這個範例開始](docs/eaglewrapper.TW.md)。

## Contributor

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tbody>
    <tr>
      <td align="center"><a href="https://github.com/NatLee"><img src="https://avatars.githubusercontent.com/u/10178964?v=3?s=100" width="100px;" alt="Nat Lee"/><br /><sub><b>Nat Lee</b></sub></a></td>
    </tr>
  </tbody>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->

## 授權

[MIT](LICENSE)
