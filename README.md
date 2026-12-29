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

<p align="center">
  <img src="docs/previews/bambu-yoru.svg" alt="Bambu Yoru preview" width="32%">
  <img src="docs/previews/bambu-kiri.svg" alt="Bambu Kiri preview" width="32%">
  <img src="docs/previews/bambu-washi.svg" alt="Bambu Washi preview" width="32%">
</p>

<p align="center"><a href="https://hellasdev.github.io/bambu-themes/"><strong>Live showcase →</strong></a> · <a href="docs/palette.md">Palette reference</a></p>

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
| `alacritty/` | Alacritty TOML colors |
| `foot/` | foot terminal colors |
| `ghostty/` | Ghostty color lines |
| `wezterm/` | WezTerm Lua color table |
| `tmux/` | tmux status / borders / messages |
| `fish/` | fish shell theme |
| `fzf/` | fzf `FZF_DEFAULT_OPTS` colors |
| `delta/` | git-delta gitconfig |
| `eza/` | eza (LSDeluxe) `EZA_COLORS` |
| `starship/` | starship palette |
| `palette/bambu.json` | Source of truth: hex, RGB, OKLCH, contrast |
| `docs/palette.md` | Generated palette reference |
| `scripts/` | `generate.py` (build extras) and `validate.py` (OKLCH/contrast checks) |
| `tests/` | Palette unit tests |
| `docs/previews/` | Generated SVG previews (used above) |
| `docs/showcase.html` | Stand-alone live showcase page |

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

### alacritty / foot / ghostty / wezterm

| Tool | File | Where |
|---|---|---|
| Alacritty | `alacritty/bambu-yoru.toml` | `~/.config/alacritty/themes/bambu-yoru.toml` → `general.import` |
| foot | `foot/bambu-yoru.ini` | include from `~/.config/foot/foot.ini` (`include=` line) |
| Ghostty | `ghostty/bambu-yoru` | `~/.config/ghostty/config` (copy lines) |
| WezTerm | `wezterm/bambu-yoru.lua` | `color_schemes` entry or `config.colors = require(...)` |

### tmux / fish / fzf

```sh
# tmux — source the file for your flavor
echo 'source-file ~/dev/bambu-themes/tmux/bambu-yoru.conf' >> ~/.tmux.conf

# fish
cp fish/bambu-yoru.theme ~/.config/fish/themes/

# fzf — source in your shell rc
echo 'source ~/dev/bambu-themes/fzf/bambu-yoru.sh' >> ~/.bashrc
```

### delta / eza / starship

```sh
# git-delta
git config --include ~/.config/git/bambu-yoru.gitconfig

# eza — source the env file in your shell rc
echo 'source ~/dev/bambu-themes/eza/bambu-yoru.sh' >> ~/.bashrc

# starship — append the palette definition and set palette = "bambu_yoru"
cat starship/bambu-yoru.toml >> ~/.config/starship.toml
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
