# Changelog

All notable changes to Bambu are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] — 2026-12-30

### Added

- Three flavors: **Yoru** (dark), **Kiri** (dark), **Washi** (light).
- Single source of truth in `palette/bambu.json` (hex, RGB, OKLCH, contrast).
- Neovim colorscheme (`:colorscheme bambu`, `bambu-yoru`, `bambu-kiri`,
  `bambu-washi`) with treesitter, LSP, diagnostics, diff, telescope/noice/lazy
  basics.
- Integrations: kitty, btop, bat (`.tmTheme`), lsd, yazi, lualine,
  alacritty, foot, ghostty, wezterm, tmux, fish, fzf, delta, eza, starship.
- Generated SVG previews (`docs/previews/`) and a stand-alone live showcase
  (`docs/showcase.html`).
- Vim help documentation (`:help bambu`) and Lua style config (`stylua.toml`).
- Community files: `CODE_OF_CONDUCT.md`, `SECURITY.md`, dependabot, issue/PR
  templates.
- Generator (`scripts/generate.py`) and validator (`scripts/validate.py`) with
  OKLCH → sRGB round-trip + WCAG contrast checks.
- Unit tests, CI workflow, issue/PR templates and full palette documentation.

### Notes

- Washi was rebuilt from scratch around base `#caae88` (OKLCH 0.765 0.060 75)
  with warm 75° surfaces and cool 250° indigo-slate foregrounds.
- Primary text is WCAG AAA on all three flavors (13.61:1 / 12.08:1 / 7.53:1).
