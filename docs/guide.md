# Porcelain & Clay guide

A warm porcelain canvas, cool ceramic-blue syntax and restrained clay accents. The theme has one light variant.

## Install

- **Omarchy:** follow the [desktop theme instructions](https://github.com/thanhdat77/omarchy-porcelain-clay-theme).
- **Neovim:** install [porcelain-clay.nvim](https://github.com/thanhdat77/porcelain-clay.nvim). With lazy.nvim:

  ```lua
  {
    "thanhdat77/porcelain-clay.nvim",
    lazy = false,
    priority = 1000,
    config = function()
      require("porcelain_clay").setup({})
      vim.cmd.colorscheme("porcelain-clay")
    end,
  }
  ```

  For LazyVim, also set its `opts.colorscheme` to `"porcelain-clay"`.
- **Herdr:** merge the [generated theme](../ports/herdr/porcelain-clay.toml) into your existing config, then follow the [instructions](../ports/herdr). Do not duplicate TOML table headers.
- **Terminals:** see [Ghostty](../ports/ghostty), [Foot](../ports/foot), [Alacritty](../ports/alacritty), or [Kitty](../ports/kitty). On Omarchy prefer its native generated theme.

## Customize and preview

Change [`palette.json`](../palette.json), then run these commands from the repository root:

```sh
python3 scripts/showcase.py
python3 scripts/build.py
python3 scripts/showcase.py --check
python3 scripts/build.py --check
```

Open the SVGs in `assets/` to preview; they are illustrations, not application screenshots. Generators overwrite their output. Neovim and Omarchy are separate repositories and are not updated by these scripts.

The [style guide](style-guide.md) describes color roles. Contrast depends on the actual foreground/background pair, transparency and application settings; decorative colors are not necessarily suitable for body text.
