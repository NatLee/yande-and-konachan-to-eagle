English | [繁體中文](eaglewrapper.TW.md) · [Back to the README](../README.md)

# Write your own Eagle script

Everything on the Eagle side of this tool is [EagleWrapper](https://github.com/NatLee/eagle-wrapper)
([PyPI](https://pypi.org/project/EagleWrapper/)), a small Python package for Eagle's local HTTP API: the classic
V1 API, the newer Web API V2, and a reader for library folders that works while Eagle is closed. If you have
your own idea for Eagle (a downloader for another site, a tag clean-up, a backup), it is one `pip install`
away:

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

That `add_from_url` call is the one this tool makes for every post
([`importer.py`](../src/yk2eagle/importer.py)). With Eagle 4.0 Build 21 or later you also get Web API V2:
`eagle.v2.item.query('beach OR sky')`, tag merging, smart folders and AI search. The
[EagleWrapper README](https://github.com/NatLee/eagle-wrapper#readme) has the full list.
