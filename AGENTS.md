# Instructions for AI agents (Claude, Antigravity, others)

Kiesel is a solid, soft icon set on a 24x24 grid. Every file in `svg/`, `outline/`, `android/`, `android-outline/`, `lists/`, `png/` `docs/` and the files `icons.html` and `ICONS.md` is GENERATED. Never edit those by hand: change the Python source in `kit/` and rebuild.

## Build
```
pip install -r kit/requirements.txt     # cairosvg also needs the system library cairo
python3 kit/pack.py                     # rebuilds everything, takes a few minutes
python3 kit/show.py bell sparkle        # writes preview.png to look at single icons
```
`pack.py` must print `<count> []`. Anything inside the brackets is an icon that failed a check (live area, structure, curve accuracy). The only allowed duplicate is `signal-zero` / `wifi-zero`.

## Where things live (later files override earlier ones)
| File | Content |
|---|---|
| `lib.py` | geometry helpers: `poly`, `path`, `box`, `c`, `line`, `arc`, `U`nion, `soft`, `fit`, SVG export |
| `masters.py` | the 30 original icons, drawn from `reference/original.jpg`. Do not change unless the owner asks |
| `ext.py` | badge glyphs (`g_plus`, `g_star`, `g_spark` ...), folders, users, images |
| `engine.py`, `build.py` | rules that turn a Lucide icon from `vendor/lucide` into a Kiesel shape |
| `over.py`, `align.py`, `simple.py` | hand-drawn corrections in the dict `OV` |
| `fresh.py` | letter A (`AA`), notebook, notepad and hand-drawn not filled versions in the dict `OUTLINE` |
| `touch.py` | 1.5 redraws (`OV`, `NEW`, `OUTLINE`) and `tidy()`, the last clean-up step for every icon except the original masters |
| `polish.py` | 1.6 redraws from the review of every icon; `late(N)` holds not filled versions of own icons |
| `lint.py` | `python3 kit/lint.py svg` or `outline`: lists crumbs, pinholes, hairlines and clogged gaps |
| `outline.py` | `variant(name)`: the not filled version of any icon, built automatically unless `OUTLINE` has one |
| `new.py` | icons that do not exist in Lucide: `add(category, name, tags, geometry)`; badge variants in the table `MX` |
| `pack.py` | export and checks |
| `table.py`, `browse.py` | build `icons.html` and the tables in `ICONS.md` / `docs/`, run at the end of `pack.py` |

To fix an icon, set `OV['name'] = geometry` at the end of `align.py`. To add one, call `add(...)` in `new.py` above the line `HAND=len(N)`.

## Style rules
1. `svg/`: solid shapes, few parts, ideally one clear cut per icon. `outline/`: same shape as a line of about 1.95 (1.55 for slim parts); small badges stay solid.
2. Soft corners; containers are squircles (`box`), not plain rounded rectangles.
3. Details are real transparent cut-outs, about 1.9-2.4 wide. Free-standing bars are 2-3 wide.
4. Small corner symbols get a negative outline that follows their shape (`place_badge`, `halo`), never a round bite.
5. "-off" icons use `off()`.
6. One path, `fill="currentColor"`, no strokes, everything inside 1-23 of the 24 grid.
7. No slivers, crumbs or hairlines. Always LOOK at the rendered icon at a large size and at 24px before committing.
8. Draw original shapes. Do not trace icons from other packs.

## Working together
- Pull before you start. Work on a branch, keep commits small, and say which icons changed.
- Commit source and generated files together. Bump `version` in `pack.py` and the README.
- Keep `LICENSE-LUCIDE.txt`. Never commit tokens or credentials.
