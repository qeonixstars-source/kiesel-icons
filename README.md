# Kiesel Icons 1.4.0
2971 soft icons on a 24x24 grid, each one filled and not filled, covering all Lucide names plus many additions.

## [➜ Alle Icons mit ID ansehen](ICONS.md)

![Overview](lists/overview.png)

- `icons.html` searchable table of all icons and IDs, works offline: download it and open it in a browser
- `svg/` filled icons, `outline/` the same IDs not filled. One path per icon, `fill="currentColor"`
- `android/` (`kiesel_...`) and `android-outline/` (`kiesel_outline_...`) VectorDrawables (Android 7+)
- `lists/` image lists per category and `all-lists.pdf`
- `manifest.json` names, categories and tags
- `kit/` the Python source that generates everything
- `png/` is not stored here; `python3 kit/pack.py` creates it

Working on the icons (people and AI agents): read [AGENTS.md](AGENTS.md).

Names, tags and the structure of many icons are derived from Lucide (ISC license, see LICENSE-LUCIDE.txt). Keep that notice when you distribute the pack.
