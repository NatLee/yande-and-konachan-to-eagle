[English](eaglewrapper.md) | 繁體中文 · [回到 README](../README.TW.md)

# 自己寫 Eagle 腳本

工具裡所有和 Eagle 溝通的部分，都是 [EagleWrapper](https://github.com/NatLee/eagle-wrapper)
（[PyPI](https://pypi.org/project/EagleWrapper/)）。它是呼叫 Eagle 本機 HTTP API 的 Python 套件：支援傳統的 V1 API、
新的 Web API V2，還能在 Eagle 沒開時直接讀圖庫資料夾。如果你也有想用 Eagle 做的事（抓別的網站、整理 tag、備份），
一行 `pip install` 就能開始：

```bash
pip install eaglewrapper
```

```python
from eaglewrapper import Eagle, EagleAPIError, EagleConnectionError

eagle = Eagle(raise_errors=True)  # Eagle on this computer, http://localhost:41595
try:
    folder = eagle.create_folder('From Python')
    eagle.add_from_url('https://example.com/cat.jpg', 'cat.jpg', ['貓', '動物'],
                       website='https://example.com/cat', annotation='added from Python',
                       folder_id=folder['id'])
    print('Added to', folder['name'])
except EagleConnectionError:
    print('Is Eagle open?')
except EagleAPIError as e:
    print('Eagle said no:', e.message)
```

這個工具處理每篇貼文時，呼叫的就是這個 `add_from_url`（[`importer.py`](../src/yk2eagle/importer.py)）。
Eagle 4.0 Build 21 以後還能用 Web API V2：`eagle.v2.item.query('beach OR sky')` 全文搜尋、合併 tag、智慧型資料夾、AI 搜尋。
完整功能見 [EagleWrapper 的 README](https://github.com/NatLee/eagle-wrapper#readme)。
