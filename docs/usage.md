English | [繁體中文](usage.TW.md) · [Back to the README](../README.md)

# Usage

## Install

You need Python 3.9 or later, and Eagle running on the same computer (or on another one, see
[Eagle on another computer](#eagle-on-another-computer)).

```bash
pipx install git+https://github.com/NatLee/yande-and-konachan-to-eagle
```

[pipx](https://pipx.pypa.io/) installs command-line tools in their own environment. You get the
`yande-and-konachan-to-eagle` command, and `yk2eagle` as a short name for it. `pip install
git+https://github.com/NatLee/yande-and-konachan-to-eagle` works too.

From a checkout, the 2023 way still works:

```bash
git clone https://github.com/NatLee/yande-and-konachan-to-eagle
cd yande-and-konachan-to-eagle
pip install -r requirements.txt
python main.py --help
```

## Quick start

Open Eagle, pick a working folder, and preview what the tool would import:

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

Each line is a post ID, its rating (`s`afe, `q`uestionable, `e`xplicit), the name it gets in Eagle and the tags
it gets from your map. Happy? Drop `--dry-run`:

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

(Both outputs come from a test run against the fake site and fake Eagle in [`tests/fakes.py`](../tests/fakes.py),
so the posts and the Eagle version are made up. The progress bar redraws itself in place; only its last state
is shown.)

The first run creates `config.ini` and `map.yaml` in the current folder. Edit `map.yaml` to name the tags your
way. Run the same command again later and it carries on after the last post it handled. A fresh
`config.ini` starts at post 0, so without `--limit` the first run would work through the whole site: set
`last_download_max_id` in `config.ini` to a recent post ID if you only want what comes next.

## Examples

```bash
# Safe-for-work beach pictures, the 20 newest, into an Eagle folder called "Beach" (made if missing)
yande-and-konachan-to-eagle --target yande --search "beach rating:s" --limit 20 --folder Beach

# The best-rated landscapes instead of the newest: any search the site understands works
yande-and-konachan-to-eagle --target yande --search "landscape order:score" --limit 50

# One post again, e.g. one Eagle refused earlier
yande-and-konachan-to-eagle --target yande --search id:12345

# Separate setups per site, each with its own progress, map and history
yande-and-konachan-to-eagle --target konachan --config_path ~/eagle-import/konachan.ini --yaml_path ~/eagle-import/map.yaml
```

`--search` takes what the search box on the site takes: tags, `rating:s`, `order:score`, `id:12345`, `-tag` to
leave a tag out.

### Eagle on another computer

Calls from another device need Eagle's API token, from Eagle > Preferences > Developer. Put it in
`EAGLE_API_TOKEN` (EagleWrapper reads it from there) and point the tool at that computer:

```bash
export EAGLE_API_TOKEN=your-token-here
yande-and-konachan-to-eagle --target yande --eagle-url http://192.168.1.20:41595
```

## Options

```text
usage: yande-and-konachan-to-eagle [-h] [--config_path CONFIG_PATH] [--yaml_path YAML_PATH]
                                   [--target {yande,konachan}] [--search TAGS] [--limit N]
                                   [--folder NAME] [--dry-run] [--history-path PATH]
                                   [--eagle-url EAGLE_URL] [--version]

Yande and Konachan to Eagle

options:
  -h, --help            show this help message and exit
  --config_path CONFIG_PATH
                        Path to the config file (created with the defaults when missing)
  --yaml_path YAML_PATH
                        Path to the YAML file that maps site tags to your tags (created from the
                        example map when missing)
  --target {yande,konachan}
                        Target site for image crawling
  --search TAGS         Import the posts that match this search instead of the new ones, newest
                        first. Same syntax as the search box on the site, e.g. "landscape
                        rating:s" or "id:12345"
  --limit N             Look at N posts at most (posts already imported count too)
  --folder NAME         Put the images in this Eagle folder (name or ID; created if there is none)
  --dry-run             Only list what would be imported: Eagle is not contacted and no file is
                        written
  --history-path PATH   File that lists the posts already imported (default: imported.txt next to
                        the config file)
  --eagle-url EAGLE_URL
                        Where Eagle listens (default: http://localhost:41595, Eagle on this
                        computer). For Eagle on another computer, also set EAGLE_API_TOKEN to the
                        token from Eagle > Preferences > Developer
  --version             show program's version number and exit

Without --search, it imports every post newer than the last run (the ID is kept in the config
file). Posts already imported are skipped either way.
```

The defaults of the first three are the ones the 2023 script had: `./config.ini`, `map.yaml` and `konachan`.
