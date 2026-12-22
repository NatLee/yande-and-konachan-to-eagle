English | [繁體中文](how-it-works.TW.md) · [Back to the README](../README.md)

# How it works

```mermaid
flowchart TB
    site["yande.re or konachan.com<br/>JSON API: /post.json"]
    seen{"Already in<br/>imported.txt?"}
    map["map.yaml<br/>site tags → your tags"]
    wrapper["EagleWrapper<br/>add_from_url()"]
    eagle["Eagle<br/>localhost:41595"]
    skip["Skipped"]
    history[("imported.txt")]
    config[("config.ini<br/>last_download_max_id")]

    site -->|"new posts since last time,<br/>or --search TAGS"| seen
    seen -->|no| map
    seen -->|yes| skip
    map --> wrapper
    wrapper -->|"local HTTP API"| eagle
    eagle -.->|"accepted"| history
    site -.->|"plain run: ID saved<br/>after each post"| config
```

1. The site's JSON API sends 100 posts per request: everything newer than the last run, oldest first, or the
   results of `--search`, newest first. There is a one-second pause between requests, and busy or flaky answers
   are retried.
2. Posts listed in `imported.txt` are skipped, so nothing lands in Eagle twice.
3. `map.yaml` turns the site tags into yours. Tags that are not in the map are left out.
4. EagleWrapper sends the image address, name, tags and a note to Eagle's local HTTP API. Eagle downloads the
   file itself.

## Development

The tests run a fake site and a fake Eagle on local ports, so they need neither the internet nor Eagle.

```bash
pip install -e . pytest
pytest
```

| File | What it does |
|---|---|
| `src/yk2eagle/cli.py` | the command line: options, messages, exit codes |
| `src/yk2eagle/moebooru.py` | reads posts from the site's JSON API: paging, retries, the pause between requests |
| `src/yk2eagle/tag_manager.py` | reads `map.yaml` and maps the tags |
| `src/yk2eagle/importer.py` | hands each post to Eagle through EagleWrapper; `--folder`, `--dry-run`, the history |
| `src/yk2eagle/config.py`, `history.py` | `config.ini` and `imported.txt` |
| `main.py` | runs the same command from a checkout |
