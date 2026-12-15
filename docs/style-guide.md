# Porcelain & Clay Style Guide

Inspired by [Catppuccin's Style Guide](https://github.com/catppuccin/catppuccin/blob/main/docs/style-guide.md) and [Rosé Pine's Role System](https://rosepinetheme.com/palette), this specification defines how **Porcelain & Clay** tokens map across editors, terminals, multiplexers, and desktop surfaces so every port feels cut from the same kiln.

---

## 1. Design Principles

1. **Warm porcelain, cool glaze**: Keep the canvas warm and low-glare (`#FAFAF7`, `#F2EFE9`, `#E5DFD5`). Balance it with cool, restrained blues, teals and greens in high-frequency code and interface content. The more often a color appears, the quieter and cooler it should feel; verify readability on the actual surface.
2. **WCAG AA contrast by default**: Unlike typical pastel light themes where "bright" ANSI colors wash out against white, Porcelain & Clay **deepens** its Bright ANSI (8–15) slots (`#A13828`, `#3B6B49`, `#805519`, `#2A547A`, `#7A3F61`, `#266161`) so bold terminal output is *crisper*, never dimmer.
3. **A measured ceramic identity**: Use terracotta sparingly for focus and identity; reserve red primarily for errors and destructive states. This is a direction for every port, not a claim that all existing mappings already follow it.
   - **Terracotta (`#9E5A3C`, 5.04:1)** anchors active focus, cursors, and primary prompts.
   - **Smoky Glaze (`#546E7A`, 5.16:1)** balances warmth across types, badges, and secondary marks.
   - **Beige Clay (`#B59B80`)** stays strictly decorative (inactive borders, dividers, subtle rules)—never used for body text.

---

## 2. Surfaces & Typography

| Token | Hex | Contrast on `base` | Usage |
| --- | --- | --- | --- |
| `base` | `#FAFAF7` | — | Editor canvas, terminal background, active document pane |
| `surface` | `#F2EFE9` | — | Status bar, sidebar, file tree, inactive pane, `CursorLine` |
| `overlay` | `#E5DFD5` | — | Floating windows, completion menus (`Pmenu`), cards, tab bar track |
| `selection` | `#E8DFD3` | `10.8:1` (with `text`) | Visual selection, active picker row, search match backdrop |
| `subtle` | `#B59B80` | `2.50:1` *(decorative)* | Inactive window border, split separator, indent guide |
| `muted` | `#7A7066` | `4.63:1` (WCAG AA) | Comments, line numbers, concealed markers, unfocused tabs |
| `subtext` | `#575049` | `7.61:1` (WCAG AAA) | Operators, delimiters, secondary labels, ANSI 7 |
| `text` | `#2E2A26` | `13.6:1` (WCAG AAA) | Primary code and prose, variables, identifiers |

---

## 3. Code Editors & Syntax Highlighting

| Syntax / LSP Role | Token | Hex | Rationale |
| --- | --- | --- | --- |
| Keywords, control flow (`if`, `return`, `fn`, `match`) | `semantic.keyword` | `#256B9D` | Ceramic cobalt anchors frequent syntax against the warm porcelain canvas |
| Functions & methods | `semantic.function` / `method` | `#946956` | Nude clay distinguishes calls from blue keywords |
| Types, traits, interfaces, classes | `ui.mark` | `#546E7A` | Smoky blue-slate distinguishes structural types from callable functions |
| Built-ins, modules, namespaces, macros | `semantic.builtin` | `#187F83` | Teal glaze |
| Strings & character literals | `semantic.string` | `#287F52` | Fresh celadon leaf |
| Escape sequences & regex | `ansi.bright.cyan` | `#266161` | High-contrast teal inside string spans |
| Numbers, booleans, constants, enums | `semantic.constant` | `#A03071` | Plum literals stay distinct from cobalt control flow without repeating the terracotta UI accent |
| Parameters | `semantic.parameter` | `#805519` | Fired ochre distinguishes parameters from local variables |
| Attributes / annotations | `semantic.attribute` | `#925174` | Berry glaze separates attributes from nude clay calls |
| Properties & fields | `semantic.property` | `#946956` | Nude clay highlights member access such as `user.name` |
| Operators & punctuation | `ui.subtext` | `#575049` | Keeps structural syntax quieter than identifiers |
| Comments & doc comments | `ui.muted` | `#7A7066` | Readable (`4.63:1`) without competing with active code (`13.6:1`) |

---

## 4. Diagnostics, Git & Diff

| State | Foreground | Soft Tint Background (12–15% mix on `base`) |
| --- | --- | --- |
| Error / Removed | `#B84A39` | `#F5E5E1` |
| Warning / Modified | `#946728` | `#F3ECE0` |
| Added / Ok | `#4E7A5B` | `#E6EFE7` |
| Info | `#3B668C` | `#E4ECF2` |
| Hint | `#367373` | `#E3EEEE` |

---

## 5. Terminals & Light-Safe ANSI (0–15)

In standalone terminal ports (`ports/ghostty`, `ports/foot`, `ports/alacritty`, `ports/kitty`):
- **Cursor**: `#9E5A3C` (Terracotta) with `#FAFAF7` cursor text.
- **ANSI 0 / 8**: `#2E2A26` / `#7A7066` (dark charcoal & warm stone).
- **ANSI 7 / 15**: `#575049` / `#2E2A26` (**light-safe white**—prevents CLI tools that hardcode `ANSI White` or `Bright White` from rendering invisible white-on-porcelain text!).
