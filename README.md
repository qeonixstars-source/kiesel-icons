# Kiesel Icons 1.3.1
2951 solid, soft icons on a 24x24 grid, covering all Lucide names plus many additions.

## [➜ Alle Icons mit ID ansehen](ICONS.md)

![Overview](lists/overview.png)

- `icons.html` searchable table of all icons and IDs, works offline: download it and open it in a browser
- `svg/` one path per icon, `fill="currentColor"`
- `android/` VectorDrawables, prefixed `kiesel_` (Android 7+)
- `lists/` image lists per category and `all-lists.pdf`
- `manifest.json` names, categories and tags
- `kit/` the Python source that generates everything
- `png/` is not stored here; `python3 kit/pack.py` creates it

Working on the icons (people and AI agents): read [AGENTS.md](AGENTS.md).

Names, tags and the structure of many icons are derived from Lucide (ISC license, see LICENSE-LUCIDE.txt). Keep that notice when you distribute the pack.
