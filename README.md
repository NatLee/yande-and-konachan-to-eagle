<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/NatLee/yande-and-konachan-to-eagle/main/docs/images/hero-dark.png">
    <img src="https://raw.githubusercontent.com/NatLee/yande-and-konachan-to-eagle/main/docs/images/hero-light.png" alt="yande-and-konachan-to-eagle: posts come from the yande.re or konachan.com JSON API, map.yaml turns their tags into your tags (beach becomes 海邊 and 海灘), and EagleWrapper's add_from_url puts them in Eagle with the name, tags and an AUTO_DOWNLOAD note. config.ini remembers the last post ID and imported.txt skips posts already imported.">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/NatLee/yande-and-konachan-to-eagle/actions/workflows/test.yml"><img src="https://github.com/NatLee/yande-and-konachan-to-eagle/actions/workflows/test.yml/badge.svg" alt="Test"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2FNatLee%2Fyande-and-konachan-to-eagle%2Fmain%2Fpyproject.toml" alt="Python versions"></a>
  <a href="https://pypi.org/project/EagleWrapper/"><img src="https://img.shields.io/pypi/v/EagleWrapper?label=built%20with%20EagleWrapper" alt="Built with EagleWrapper"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/NatLee/yande-and-konachan-to-eagle" alt="License: MIT"></a>
</p>

[English](README.md) | [繁體中文](README.TW.md)

Collect images from [yande.re](https://yande.re) and [konachan.com](https://konachan.com) in [Eagle](https://eagle.cool/), the image organiser, without the tag chaos. The tool asks the site for new posts, or for a search you give it, turns the site's English tags into your own tags, and hands each image to Eagle, which downloads it into your library.

- **Your tags, not theirs**: a small YAML map decides what each tag is called, and leaves out the rest.
- **Picks up where it stopped**: run it again later and it carries on after the last post.
- **No duplicates**: posts already imported are skipped.
- **Search like on the site**: tags, `rating:s`, `order:score`, one single post.
- **Look before you import**: `--dry-run` lists everything and touches nothing.
- **Easy on the sites**: 100 posts per request, with a pause in between.

> Heads-up: both sites host adult content. A plain run imports every rating, as it always has. To stay
> safe-for-work, search with `rating:s`, as in the last command of the quick start.

## Quick start

You need Python 3.9 or later, [pipx](https://pipx.pypa.io/), and Eagle running on the same computer.

```bash
pipx install git+https://github.com/NatLee/yande-and-konachan-to-eagle
```

Pick a working folder, then:

```bash
# See what would be imported; Eagle is not contacted
yande-and-konachan-to-eagle --target yande --dry-run --limit 5

# Import those five posts
yande-and-konachan-to-eagle --target yande --limit 5

# Safe-for-work beach pictures, the 20 newest, into an Eagle folder called "Beach"
yande-and-konachan-to-eagle --target yande --search "beach rating:s" --limit 20 --folder Beach
```

The first run creates `config.ini` and `map.yaml` in the current folder. Edit `map.yaml` to name the tags your way:

```yaml
beach:
- 海邊
- 海灘
animal_ears:
- 獸耳
```

**Mind the first run without `--limit`:** a fresh `config.ini` starts at post 0, so it would work through the whole site. Set `last_download_max_id` to a recent post ID if you only want what comes next.

## Documentation

| Document | What's in it |
|---|---|
| [Usage](docs/usage.md) | Installing from a checkout, a full first run, more examples, Eagle on another computer, every option |
| [Tags and files](docs/tags-and-files.md) | The tag map, what lands in Eagle, the files the tool keeps |
| [Troubleshooting](docs/troubleshooting.md) | What each message means and what to do |
| [How it works](docs/how-it-works.md) | The path from a post to Eagle, tests and code layout |
| [Upgrading from the 2023 version](docs/upgrading.md) | Nothing to change, and what you will notice |
| [Write your own Eagle script](docs/eaglewrapper.md) | A complete example with EagleWrapper |

## Built with EagleWrapper

Everything on the Eagle side of this tool is [EagleWrapper](https://github.com/NatLee/eagle-wrapper), a small Python package for Eagle's local HTTP API. If you have your own idea for Eagle (a downloader for another site, a tag clean-up, a backup), [start from this example](docs/eaglewrapper.md).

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

## License

[MIT](LICENSE)
