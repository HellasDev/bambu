# Contributing to Bambu

Thanks for taking the time to help! Bambu is a small, palette-driven project —
most contributions are new flavors, new integrations, or palette/tool fixes.

## Ground rules

1. **Single source of truth.** Every generated artifact (`kitty/`, `btop/`,
   `bat/`, `lsd/`, `yazi/`, `lualine/`, `docs/palette.md`, the Neovim palette
   table) is produced from `palette/bambu.json`. Never hand-edit generated
   files — edit the palette (or `scripts/generate.py`) and regenerate.
2. **Keep the hue skeleton.** The hue angles (neutrals 250°, warm washi
   70–85°, vermilion 25°, persimmon 50°, kintsugi 80°, bamboo 140°, moss 155°,
   jade 175°, mizu 210°, ai indigo 255°, fujii 295°, sakura 340°, ume 320°)
   are part of the Bambu identity. Colorblind-safe hue pairs must stay.
3. **Contrast targets are non-negotiable.** Primary text AAA (≥ 7:1), secondary
   text ≥ AA (≥ 4.5:1), accents ≥ 4.0:1 over the flavor's `base`.
4. **No pure black/white.** Use the surface/foreground ladder.
5. **OKLCH first.** Add the OKLCH value, let the script compute hex/RGB.

## Local workflow

```sh
# 1. edit palette/bambu.json (tokens, hex, rgb, oklch, contrast)
# 2. regenerate all artifacts
python3 scripts/generate.py
# 3. validate the palette
python3 scripts/validate.py
# 4. run the tests
python3 -m unittest discover -s tests -v
```

If you change `palette/bambu.json` contrast numbers, remember they are
re-verified against RGB (relative luminance) — keep them within ±0.02.

## Adding an integration

1. Add a generator function in `scripts/generate.py`
   (`gen_<tool>(pal, flavor) -> str`).
2. Register the file in `builds()`.
3. Add an installation snippet to `README.md`.
4. Run the workflow above and commit the regenerated files.

## Commits / PRs

- Keep changes focused; include screenshots where visual behavior changes.
- Make sure CI (validate + generate --check + tests + Lua syntax) is green.
