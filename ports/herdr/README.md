# Porcelain & Clay for Herdr

## Herdr Terminal & Navigator (`~/.config/herdr/config.toml`)

Paste the `[theme]` and `[theme.custom]` blocks from [`porcelain-clay.toml`](porcelain-clay.toml) into `~/.config/herdr/config.toml`, then reload live:

```sh
herdr config check
herdr server reload-config
```

Plugins with `inherit_herdr = true` (such as `herdr-navigator`) pick up the Porcelain & Clay tokens automatically.

## Herdr Desktop (`herdr-app`)

[`herdr-app.json`](herdr-app.json) provides the full palette payload for Herdr Desktop.
