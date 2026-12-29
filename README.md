<p align="center">
  <img src="https://raw.githubusercontent.com/HellasDev/bambu-themes/main/docs/assets/bambu-mark.svg" alt="Bambu logo" width="120">
</p>

<h1 align="center">Bambu</h1>

<p align="center">A production-grade, perceptually uniform color system for terminals, editors and TUIs — inspired by a Japanese bamboo grove at dusk.</p>

<p align="center">
  <a href="https://github.com/HellasDev/bambu-themes/actions/workflows/ci.yml"><img src="https://github.com/HellasDev/bambu-themes/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT"></a>
  <a href="docs/palette.md"><img src="https://img.shields.io/badge/palette-OKLCH-8aadf4.svg" alt="OKLCH palette"></a>
</p>

## Flavors

| Flavor | Type | Character |
|---|---|---|
| **Yoru** | dark | Deep night — near-black indigo surfaces with warm parchment text |
| **Kiri** | dark | Dim mist — lifted surfaces and softer contrast for long sessions |
| **Washi** | light | Warm washi paper — caramel beige surfaces with cool indigo-slate text |

All three flavors share the same hue skeleton, semantic token names and
contrast targets, so a theme looks like *Bambu* in every tool.

## What is inside

| Path | Contents |
|---|---|
| `nvim/` | Neovim colorscheme (`:colorscheme bambu-yoru` / `bambu-kiri` / `bambu-washi`) |
| `kitty/` | kitty terminal configs |
| `btop/` | btop themes |
| `bat/` | bat / Sublime `.tmTheme` files |
| `lsd/` | lsd (LSDeluxe) `colors.yaml` |
| `yazi/` | yazi file manager flavors |
| `lualine/` | lualine.nvim themes |
| `palette/bambu.json` | Source of truth: hex, RGB, OKLCH, contrast |
| `docs/palette.md` | Generated palette reference |
| `scripts/` | `generate.py` (build extras) and `validate.py` (OKLCH/contrast checks) |
| `tests/` | Palette unit tests |

## Installation

### Neovim

With [lazy.nvim](https://github.com/folke/lazy.nvim):

```lua
{
  "HellasDev/bambu-themes",
  -- the Neovim colorscheme lives in nvim/, add it to the runtimepath:
  dir = vim.fn.stdpath("data") .. "/lazy/bambu-themes/nvim",
  lazy = false,
  priority = 1000,
  opts = {
    flavor = "yoru", -- "yoru" | "kiri" | "washi"
  },
  config = function(_, opts)
    require("bambu").setup(opts)
    vim.cmd.colorscheme("bambu")
  end,
}
```

Manual install:

```sh
git clone https://github.com/HellasDev/bambu-themes ~/dev/bambu-themes
# add the Neovim colorscheme to your runtimepath:
#   vim.opt.rtp:prepend("~/dev/bambu-themes/nvim")
```

Then:

```vim
:colorscheme bambu-yoru
:colorscheme bambu-kiri
:colorscheme bambu-washi
```

or pick a flavor in Lua:

```lua
require("bambu").setup({ flavor = "washi" })
vim.cmd.colorscheme("bambu")
```

### kitty

```sh
cp kitty/bambu-yoru.conf ~/.config/kitty/themes/
# ~/.config/kitty/kitty.conf
include themes/bambu-yoru.conf
```

### btop

```sh
cp btop/bambu-yoru.theme ~/.config/btop/themes/
```

### bat

```sh
mkdir -p "$(bat --config-dir)/themes"
cp bat/bambu-yoru.tmTheme "$(bat --config-dir)/themes/"
bat cache --build
```

### lsd

```sh
mkdir -p ~/.config/lsd/themes
cp lsd/bambu-yoru.yaml ~/.config/lsd/themes/
# ~/.config/lsd/config.yaml
theme: bambu-yoru
```

### yazi

```sh
mkdir -p ~/.config/yazi/flavors/bambu.yazi
cp yazi/bambu-yoru.toml ~/.config/yazi/flavors/bambu.yazi/flavor.toml
# ~/.config/yazi/theme.toml
# [flavor]
# dark = "bambu"
```

### lualine

```sh
mkdir -p ~/.config/nvim/lua/lualine/themes
cp lualine/bambu-*.lua ~/.config/nvim/lua/lualine/themes/
```

```lua
require("lualine").setup({ options = { theme = "bambu-yoru" } })
```

## Palette design

- Every token is defined in **OKLCH**; `scripts/validate.py` verifies the
  OKLCH → sRGB round-trip and recomputes WCAG relative-luminance contrast.
- **Hue skeleton** (fixed across flavors): neutrals / sumi ink 250°,
  warm washi / parchment 70–85°, vermilion 25°, persimmon 50°, kintsugi 80°,
  bamboo 140°, moss 155°, jade 175°, mizu 210°, ai indigo 255°, fujii 295°,
  sakura 340°, ume 320°.
- **Contrast targets:** primary text AAA (≥ 7:1) on all three flavors;
  secondary text ≥ AA; accents ≥ 4.0:1.
- Full tables: [docs/palette.md](docs/palette.md).

## Development

```sh
python3 scripts/generate.py     # rebuild kitty/btop/bat/lsd/yazi/lualine/docs
python3 scripts/validate.py     # OKLCH → sRGB → contrast + WCAG checks
python3 -m unittest discover -s tests -v
```

CI runs the same three commands, plus a Lua syntax check of the Neovim files.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © HellasDev
