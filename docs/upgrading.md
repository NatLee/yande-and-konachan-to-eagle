English | [繁體中文](upgrading.TW.md) · [Back to the README](../README.md)

# Upgrading from the 2023 version

Nothing to change in how you call it: `--config_path`, `--yaml_path` and `--target` keep their names and
defaults, `python main.py` still works, and your `config.ini` carries on from the same post ID. What you will
notice:

- Posts come from the site's JSON API, 100 per request, instead of one web page per post ID. It is much faster
  and much lighter on the site, and the items in Eagle look the same as before.
- Problems end in one clear line instead of a traceback. A post Eagle refuses is listed at the end, where it
  used to be dropped without a word.
- A missing `map.yaml` is created from the example. The example now lives in
  [`src/yk2eagle/map.example.yaml`](../src/yk2eagle/map.example.yaml).
- New: `--search`, `--limit`, `--folder`, `--dry-run`, `--history-path`, `--eagle-url` and `--version`, and the
  `imported.txt` history.
- EagleWrapper 2.x instead of 1.1.1. `pip install -r requirements.txt` takes care of it.
