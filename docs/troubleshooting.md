English | [繁體中文](troubleshooting.TW.md) · [Back to the README](../README.md)

# Troubleshooting

The tool stops with one line that says what happened. The progress up to that point is saved.

| Message starts with | What it means | What to do |
|---|---|---|
| `Eagle is not answering at http://localhost:41595` | Eagle is closed, or listens elsewhere | open Eagle; or use `--eagle-url`; or try `--dry-run`, which needs no Eagle |
| `https://konachan.com turned the request away with a "check your browser" page` | the site's bot check (Cloudflare) does not let scripts in from your network right now. konachan.com did this to us in November 2026 | try later or from another network. The tool does not try to get around such checks |
| `... still says "too many requests" (HTTP 429)` | the site wants you to slow down, even after the tool waited and retried | wait a while, then run again |
| `Cannot reach https://yande.re` | no connection, or a wrong `site` address in `config.ini` | check the connection and the address |
| `Eagle refused: #123` (at the end) | Eagle did not take that image, e.g. an unsupported file | the reason is logged above it; retry with `--search id:123` |
| `Cannot read the tag map map.yaml` | the YAML is broken or not a map | the message says what is wrong; see [The tag map](tags-and-files.md#the-tag-map) |
