-- Bambu — a production-grade, perceptually uniform colorscheme family.
-- Three flavors: Yoru (dark), Kiri (dark), Washi (light).
local palette = require("bambu.palette")
local groups = require("bambu.groups")

local M = {}

M.config = {
    flavor = "yoru",
}

--- ANSI 16-colour mapping (see docs/palette.md, section ANSI).
local ansi_dark = {
    "crust", "vermilion", "bamboo", "kintsugi", "ai_indigo", "ume", "mizu", "text",
    "overlay1", "persimmon", "moss", "sand", "mizu", "sakura", "jade", "subtext1",
}
local ansi_light = {
    "text", "vermilion", "bamboo", "kintsugi", "ai_indigo", "ume", "mizu", "base",
    "overlay1", "persimmon", "moss", "sand", "mizu", "sakura", "jade", "subtext1",
}

--- Configure the colorscheme. Call before `colorscheme bambu`.
---@param opts? { flavor?: "yoru"|"kiri"|"washi" }
function M.setup(opts)
    opts = opts or {}
    if opts.flavor then
        assert(palette.flavors[opts.flavor], "bambu: unknown flavor '" .. tostring(opts.flavor) .. "'")
        M.config.flavor = opts.flavor
    end
end

---@param flavor? string
---@return table<string, string>
function M.colors(flavor)
    local f = palette.flavors[flavor or M.config.flavor]
    if not f then
        error("bambu: unknown flavor '" .. tostring(flavor) .. "'")
    end
    return f.colors
end

--- Apply a flavor.
---@param flavor? "yoru"|"kiri"|"washi"
function M.load(flavor)
    flavor = flavor or M.config.flavor
    local f = palette.flavors[flavor]
    if not f then
        error("bambu: unknown flavor '" .. tostring(flavor) .. "'")
    end

    vim.cmd("hi clear")
    if vim.fn.exists("syntax_on") == 1 then
        vim.cmd("syntax reset")
    end
    vim.o.background = f.type
    vim.o.termguicolors = true
    vim.g.colors_name = "bambu-" .. flavor

    local c = f.colors
    local hl = vim.api.nvim_set_hl
    for name, spec in pairs(groups.get(c)) do
        hl(0, name, spec)
    end

    -- Terminal colours (16 ANSI)
    local ansi = (f.type == "light") and ansi_light or ansi_dark
    for i, tok in ipairs(ansi) do
        vim.g["terminal_color_" .. (i - 1)] = c[tok]
    end
    vim.g.terminal_color_background = c.base
    vim.g.terminal_color_foreground = c.text
end

M.flavors = palette.flavors
M.order = palette.order

return M
