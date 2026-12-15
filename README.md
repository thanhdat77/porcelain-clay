<p align="center">
  <img src="assets/banner.svg" alt="Porcelain & Clay — a warm light color scheme" width="100%" />
</p>

<p align="center">
  <a href="#preview">Preview</a> ·
  <a href="#palette">Palette</a> ·
  <a href="#syntax--ui">Syntax &amp; UI</a> ·
  <a href="#integrations">Integrations</a> ·
  <a href="docs/style-guide.md">Style guide</a>
</p>

**Warm porcelain. Fired terracotta. Smoky ceramic glazes.**

A light color scheme for code, terminals, and the desktop. **Warm canvas, cool code:** porcelain surfaces and terracotta UI focus balanced by teal keywords, cobalt functions, smoky-blue types, celadon strings, and plum literals.

**One light palette. No dark variant yet.** Start with the preview below before installing anything.

## Design philosophy

> Warm as porcelain, cool as glaze, with terracotta used sparingly.

Porcelain & Clay balances warm ceramic surfaces with cooler colors in the content you see most. The canvas stays soft and warm; blue, teal, and celadon give code and interface details a calmer counterweight. Terracotta draws the eye to focus and identity instead of coloring everything. Red is reserved primarily for errors and destructive states.

**The more often a color appears, the quieter and cooler it should feel.** Warm accents become more meaningful when used with restraint. This is a guiding principle across integrations, not a guarantee that every existing port has already been remapped.

## Preview

![Illustrative code, selection, statusline, diagnostics, diff text, and all 16 ANSI colors](assets/showcase.svg)

*Palette-driven illustration, not an application screenshot. The code colors follow the semantic roles; the statusline is illustrative. Actual rendering depends on syntax parsers, plugins, font, and transparency settings. Diff rows here demonstrate foreground colors, not Neovim's tinted diff backgrounds.*

### Nested `{}`, `[]`, and `()` — current vs rainbow

![The same deeply nested code with current single-color brackets on the left and proposed rainbow brackets on the right](assets/nested-brackets.svg)

- **Left: current theme.** All bracket levels use `#575049`; indentation and matching-pair highlighting help navigation.
- **Right: proposed rainbow treatment.** Six nesting levels cycle through Cobalt, Teal, Celadon, Plum, Smoky Glaze, and Deep Cobalt. Each opening bracket and its matching closing bracket share a color.
- Object, array, and function-call nesting are shown together. Brackets inside strings remain string-colored and do not change nesting depth.
- This compares **bracket colors only**, not full JavaScript syntax highlighting. Rainbow is **not enabled** by the theme or these images; it would need a separate bracket-highlighting integration.

[Open the nested-code comparison at full size](assets/nested-brackets.svg).

### What is shown here?

| Visual example | Preview |
| --- | --- |
| Functions, types, keywords, strings, numbers, comments | Main code illustration |
| Deeply nested objects, arrays, function calls, matching pairs | Side-by-side bracket comparison |
| Text selection and statusline | Main code illustration |
| Added/removed lines and error/warning/info/hint text | Main illustration, lower panels |
| Surface hierarchy and named colors | Palette card below |
| All 16 normal/bright ANSI slots | Main illustration and palette card |

These are the visual examples currently available, not screenshots of every supported plugin or application.

### Is this your kind of theme?

| You may like it if… | You may prefer something else if… |
| --- | --- |
| You want a warm light canvas rather than pure white | You primarily code in a dark room |
| You like charcoal text and readable, quieter comments | You want low-contrast pastel text |
| You prefer earthy accents to neon colors | You want highly saturated rainbow syntax |
| You want the same palette across editor and terminals | You need an existing dark/light pair |

## Palette

![Named UI swatches and normal/bright terminal colors](assets/palette-card.svg)

### Surfaces & identity

| Role | Color | Where you see it |
| --- | --- | --- |
| Porcelain | `#FAFAF7` | Main editor and terminal canvas |
| Cream Porcelain | `#F2EFE9` | Panels, status bars, cursor line |
| Light Clay | `#E5DFD5` | Raised surfaces, menus, subtle structure |
| Warm Selection | `#E8DFD3` | Selected text and active rows |
| Terracotta | `#9E5A3C` | Cursor, focus, prompts — not numeric literals |
| Beige Clay | `#B59B80` | Decorative borders and dividers, not body text |
| Smoky Glaze | `#546E7A` | Types and secondary accents |
| Charcoal Clay | `#2E2A26` | Main text and identifiers |
| Kiln Ash | `#575049` | Secondary labels, punctuation, operators |
| Warm Stone | `#7A7066` | Comments, line numbers, dimmed labels |

### Terminal ANSI

“Bright” means **deeper and clearer on a light background**, not a pastel version that disappears against porcelain. ANSI white is intentionally dark enough to remain visible.

| Color | Normal slot / hex | Bright slot / hex |
| --- | --- | --- |
| Black | `0` · `#2E2A26` | `8` · `#7A7066` |
| Red | `1` · `#B84A39` | `9` · `#A13828` |
| Green | `2` · `#4E7A5B` | `10` · `#3B6B49` |
| Yellow | `3` · `#946728` | `11` · `#805519` |
| Blue | `4` · `#3B668C` | `12` · `#2A547A` |
| Magenta | `5` · `#8C5675` | `13` · `#7A3F61` |
| Cyan | `6` · `#367373` | `14` · `#266161` |
| White | `7` · `#575049` | `15` · `#2E2A26` |

## Syntax & UI

The illustration above shows these roles in context. GitHub's own fenced-code highlighting does **not** render this theme, so the image—not the code block below—is the color reference.

| Example | Role | Color |
| --- | --- | --- |
| `if`, `return`, `function` | Keywords | Deep Teal · `#266161` |
| `fire()` | Functions | Cobalt Glaze · `#3B668C` |
| `Vessel` | Types | Smoky Glaze · `#546E7A` |
| `"smoky celadon"` | Strings | Celadon Leaf · `#4E7A5B` |
| `1280`, `true` | Numbers and constants | Deep Plum · `#7A3F61` |
| Function arguments | Parameters | Fired Ochre · `#805519` |
| Modules and built-ins | Built-in roles | Teal Glaze · `#367373` |
| `-- a quiet note` | Comments | Warm Stone · `#7A7066` |
| Error / removed | Diagnostics and git | Cinnabar Clay · `#B84A39` |
| Warning / changed | Diagnostics and git | Raw Ochre · `#946728` |
| Success / added | Diagnostics and git | Celadon Leaf · `#4E7A5B` |

The Neovim port also defines selection/search colors, tinted diff backgrounds, undercurl diagnostics, popup menus, and plugin highlight groups. See the [style guide](docs/style-guide.md) for role conventions and [sample Rust source](samples/ceramic.rs) for a larger code sample.

### Contrast, without the marketing

Calculated using WCAG sRGB relative luminance, against the **opaque** `#FAFAF7` canvas:

| Foreground | Contrast | Normal-size text |
| --- | --- | --- |
| Charcoal text | **13.61:1** | AAA |
| Kiln Ash secondary text | **7.58:1** | AAA |
| Warm Stone comments | **4.63:1** | AA |
| Terracotta accent | **5.04:1** | AA |
| Smoky Glaze | **5.16:1** | AA |
| Beige Clay decoration | **2.52:1** | Not suitable for body text |

Charcoal on the selection background is **10.80:1**. These are specific color-pair measurements, not an accessibility certification for every app or every state. Transparency, dimming, and alternative panel backgrounds change contrast; comments on darker surfaces may fall below AA.

## Integrations

| Integration | Files / location | Availability |
| --- | --- | --- |
| Neovim | Companion `../porcelain-clay.nvim` repository | Local plugin; separate from this hub |
| Omarchy | [omarchy-porcelain-clay-theme](https://github.com/thanhdat77/omarchy-porcelain-clay-theme) | Existing public desktop theme |
| Herdr | [Theme tokens](ports/herdr/porcelain-clay.toml) · [instructions](ports/herdr) | Generated configuration |
| Herdr Desktop | [JSON palette](ports/herdr/herdr-app.json) | Payload provided; standalone import not verified |
| Ghostty | [Theme file](ports/ghostty/porcelain-clay) · [instructions](ports/ghostty) | Generated configuration |
| Foot | [INI theme](ports/foot/porcelain-clay.ini) · [instructions](ports/foot) | Generated configuration |
| Alacritty | [TOML theme](ports/alacritty/porcelain-clay.toml) · [instructions](ports/alacritty) | Generated configuration |
| Kitty | [Theme file](ports/kitty/porcelain-clay.conf) · [instructions](ports/kitty) | Generated configuration |

> This hub is an initial preview, not a tagged release. The Neovim companion is still local and has not been published. Generated terminal configs are not a claim that every application has been visually tested.

### Try Neovim locally

With the companion repository at `~/Projects/porcelain-clay.nvim`, add this plugin spec to your `lazy.nvim` configuration:

```lua
{
  dir = vim.fn.expand("~/Projects/porcelain-clay.nvim"),
  name = "porcelain-clay.nvim",
  lazy = false,
  priority = 1000,
  config = function()
    require("porcelain_clay").setup({ transparent = false })
    vim.cmd.colorscheme("porcelain-clay")
  end,
}
```

For **LazyVim**, also set its `opts.colorscheme = "porcelain-clay"` so its startup theme choice agrees with yours. The companion README contains the full configuration options.

Highlight definitions include Treesitter, LSP semantic tokens, diagnostics, Lualine, Bufferline, Telescope, Snacks, Neo-tree, GitSigns, Blink/cmp, and selected Mini components. This does not imply every plugin screen has been tested.

### Try Herdr

Merge the `[theme]` and `[theme.custom]` blocks from [the generated theme](ports/herdr/porcelain-clay.toml) into your existing config—do not replace the whole file or duplicate table headers. It uses `rose-pine-dawn` as a built-in base, then overrides the 16 custom tokens.

Navigator can inherit those tokens with `inherit_herdr = true`. Follow the [Herdr instructions](ports/herdr) to validate and reload.

### Try a terminal

Use the app-specific instructions in the table above. These ports contain **colors only**: they do not change your font, font size, spacing, keybindings, or shell.

**On Omarchy:** prefer its native desktop theme and generated application colors. Do not layer standalone terminal ports over Omarchy's generated settings unless you deliberately want to stop following desktop theme changes. The standalone ports serve machines outside Omarchy too; exact app mappings can differ from Omarchy's templates.

### Omarchy desktop

The existing [Omarchy repository](https://github.com/thanhdat77/omarchy-porcelain-clay-theme) contains the desktop palette, wallpapers, preview, and installation instructions. It stays separate from this hub so Omarchy can manage its normal theme lifecycle.

## Source & rebuilding

```text
porcelain-clay/          Palette, visual introduction, style guide, generated ports
porcelain-clay.nvim/     Separate Neovim plugin
omarchy-porcelain-clay-theme/  Separate existing Omarchy theme
```

In this hub, [`palette.json`](palette.json) drives the generated terminal/Herdr ports and palette card. The Neovim palette and Omarchy repository are currently maintained separately; there is no automatic cross-repository sync yet.

Python 3, no external Python dependencies:

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 scripts/showcase.py
python3 scripts/showcase.py --check
```

The showcase is an SVG, so its text remains readable when enlarged. Open [`assets/showcase.svg`](assets/showcase.svg) directly to inspect it at full size.

## Inspiration

Repository presentation and semantic-role documentation learn from [Rosé Pine](https://github.com/rose-pine/rose-pine-theme), [Catppuccin](https://github.com/catppuccin/catppuccin), and [Flexoki](https://github.com/kepano/flexoki). Porcelain & Clay uses its own palette and identity; it is not an official variant of those projects.

[MIT](LICENSE) · thanhdat77
