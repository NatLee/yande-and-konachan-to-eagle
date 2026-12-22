English | [繁體中文](tags-and-files.TW.md) · [Back to the README](../README.md)

# Tags and files

## The tag map

`map.yaml` lists a site tag and the tags you want for it in Eagle. The first run copies the
[example map](../src/yk2eagle/map.example.yaml), a few dozen common tags with Chinese names, for you to extend:

```yaml
beach:
- 海邊
- 海灘
miko: 巫女服      # a single tag can skip the list
animal_ears:
- 獸耳
```

Only the tags in the map reach Eagle. The sites have many more tags than the example lists, so add the ones you
care about. The tag names are the ones on the site (look at a post's tag list).

## What lands in Eagle

| Eagle field | Value | Example |
|---|---|---|
| Name | the file name from the image address, spaces as underscores | `yande.re_12345_beach_sky.jpg` |
| Tags | your tags for the post's tags, from `map.yaml` | `海邊`, `海灘` |
| URL | the image address | `https://files.yande.re/image/…/yande.re%2012345%20beach%20sky.jpg` |
| Annotation | `AUTO_DOWNLOAD`, the time it was added, and the post's source if it has one | `AUTO_DOWNLOAD`<br>`2026-11-04 09:30:00.123456`<br>`https://example.com/art/1` |
| Folder | the `--folder` you gave, otherwise none | `Beach` |

These are the same values the 2023 script sent, so old and new imports look alike in Eagle.

## Files it keeps

| File | What is in it | Notes |
|---|---|---|
| `config.ini` (`--config_path`) | each site's address and `last_download_max_id`, the last post a plain run handled | created with the defaults when missing; saved after every post, so Ctrl+C loses nothing |
| `map.yaml` (`--yaml_path`) | your tag map | created from the example when missing |
| `imported.txt` (`--history-path`, next to the config file by default) | one `<site> <post ID>` line per post Eagle accepted | delete a line to import that post again |

`--dry-run` reads these files but never writes them.
