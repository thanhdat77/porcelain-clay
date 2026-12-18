#!/usr/bin/env python3
"""Generate Porcelain & Clay ports and visual swatch cards from palette.json.

Usage:
  python3 scripts/build.py          # render all ports and SVG assets
  python3 scripts/build.py --check  # exit non-zero if any generated file is out of date
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette.json"


def strip_hash(hex_color: str) -> str:
    return hex_color.lstrip("#")


def render_palette_svg(p: dict) -> str:
    ui = p["ui"]
    normal = p["ansi"]["normal"]
    bright = p["ansi"]["bright"]

    ui_cards = [
        ("Terracotta · Accent", ui["accent"]["hex"]),
        ("Beige Clay · Subtle", ui["subtle"]["hex"]),
        ("Smoky Glaze · Mark", ui["mark"]["hex"]),
        ("Charcoal · Text", ui["text"]["hex"]),
        ("Warm Stone · Muted", ui["muted"]["hex"]),
        ("Porcelain · Base", ui["base"]["hex"]),
        ("Cream · Surface 1", ui["surface"]["hex"]),
        ("Light Clay · Surface 2", ui["overlay"]["hex"]),
        ("Warm Selection", ui["selection"]["hex"]),
        ("Kiln Ash · Subtext", ui["subtext"]["hex"]),
    ]

    ansi_order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]

    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="610" viewBox="0 0 960 610">',
        f'  <rect width="960" height="610" rx="14" fill="{ui["base"]["hex"]}" stroke="{ui["overlay"]["hex"]}" stroke-width="2"/>',
        '  <g font-family="ui-sans-serif, system-ui, -apple-system, sans-serif">',
        f'    <text x="24" y="34" fill="{ui["text"]["hex"]}" font-size="15" font-weight="700">UI &amp; Semantic Roles</text>',
    ]

    for idx, (label, hx) in enumerate(ui_cards):
        col = idx % 5
        row = idx // 5
        x = 24 + col * 184
        y = 48 + row * 116
        lines.extend(
            [
                "    <g>",
                f'      <rect x="{x}" y="{y}" width="172" height="58" rx="8" fill="{hx}" stroke="#D6CEC2"/>',
                f'      <text x="{x}" y="{y + 77}" fill="{ui["text"]["hex"]}" font-size="13" font-weight="600">{label}</text>',
                f'      <text x="{x}" y="{y + 95}" fill="{ui["muted"]["hex"]}" font-size="12" font-family="ui-monospace, monospace">{hx}</text>',
                "    </g>",
            ]
        )

    lines.append(f'    <text x="24" y="302" fill="{ui["text"]["hex"]}" font-size="15" font-weight="700">Code / semantic roles</text>')
    for idx, key in enumerate(("keyword", "function", "type", "string", "constant", "attribute", "builtin")):
        x = 24 + idx * 131
        color = p["semantic"][key]
        lines.extend([
            f'    <rect x="{x}" y="318" width="120" height="42" rx="6" fill="{color}"/>',
            f'    <text x="{x}" y="379" fill="{ui["text"]["hex"]}" font-size="12">{key}</text>',
            f'    <text x="{x}" y="396" fill="{ui["muted"]["hex"]}" font-size="11" font-family="ui-monospace, monospace">{color}</text>',
        ])
    lines.append(
        f'    <text x="24" y="430" fill="{ui["text"]["hex"]}" font-size="15" font-weight="700">Terminal ANSI 0–15 (normal / bright)</text>'
    )

    for idx, key in enumerate(ansi_order):
        x = 24 + idx * 115
        n_hex = normal[key]["hex"]
        b_hex = bright[key]["hex"]
        title = key.capitalize()
        lines.extend(
            [
                "    <g>",
                f'      <rect x="{x}" y="446" width="104" height="42" rx="6" fill="{n_hex}" stroke="#D6CEC2"/>',
                f'      <rect x="{x}" y="494" width="104" height="42" rx="6" fill="{b_hex}" stroke="#D6CEC2"/>',
                f'      <text x="{x}" y="555" fill="{ui["text"]["hex"]}" font-size="12.5" font-weight="600">{title}</text>',
                f'      <text x="{x}" y="572" fill="{ui["muted"]["hex"]}" font-size="10" font-family="ui-monospace, monospace">{n_hex}</text>',
                f'      <text x="{x}" y="587" fill="{ui["muted"]["hex"]}" font-size="10" font-family="ui-monospace, monospace">{b_hex}</text>',
                "    </g>",
            ]
        )

    lines.extend(["  </g>", "</svg>", ""])
    return "\n".join(lines)


def render_ghostty(p: dict) -> str:
    ui = p["ui"]
    sem = p["semantic"]
    normal = p["ansi"]["normal"]
    bright = p["ansi"]["bright"]
    order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]

    out = [
        "# Porcelain & Clay — Ghostty theme",
        "# Generated from palette.json — do not edit by hand.",
        f"background = {ui['base']['hex']}",
        f"foreground = {ui['text']['hex']}",
        f"cursor-color = {sem['cursor']}",
        f"cursor-text = {sem['cursor_text']}",
        f"selection-background = {ui['selection']['hex']}",
        f"selection-foreground = {ui['text']['hex']}",
        "",
    ]
    for k in order:
        out.append(f"palette = {normal[k]['index']}={normal[k]['hex']}")
    for k in order:
        out.append(f"palette = {bright[k]['index']}={bright[k]['hex']}")
    out.append("")
    return "\n".join(out)


def render_foot(p: dict) -> str:
    ui = p["ui"]
    sem = p["semantic"]
    normal = p["ansi"]["normal"]
    bright = p["ansi"]["bright"]
    order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]

    out = [
        "# Porcelain & Clay — Foot theme",
        "# Generated from palette.json — do not edit by hand.",
        "[colors-dark]",
        f"foreground={strip_hash(ui['text']['hex'])}",
        f"background={strip_hash(ui['base']['hex'])}",
        f"selection-foreground={strip_hash(ui['text']['hex'])}",
        f"selection-background={strip_hash(ui['selection']['hex'])}",
        f"cursor={strip_hash(sem['cursor_text'])} {strip_hash(sem['cursor'])}",
        "",
    ]
    for i, k in enumerate(order):
        out.append(f"regular{i}={strip_hash(normal[k]['hex'])}")
    out.append("")
    for i, k in enumerate(order):
        out.append(f"bright{i}={strip_hash(bright[k]['hex'])}")
    out.append("")
    return "\n".join(out)


def render_alacritty(p: dict) -> str:
    ui = p["ui"]
    sem = p["semantic"]
    normal = p["ansi"]["normal"]
    bright = p["ansi"]["bright"]
    order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]

    out = [
        "# Porcelain & Clay — Alacritty theme",
        "# Generated from palette.json — do not edit by hand.",
        "",
        "[colors.primary]",
        f'background = "{ui["base"]["hex"]}"',
        f'foreground = "{ui["text"]["hex"]}"',
        "",
        "[colors.cursor]",
        f'text = "{sem["cursor_text"]}"',
        f'cursor = "{sem["cursor"]}"',
        "",
        "[colors.vi_mode_cursor]",
        f'text = "{sem["cursor_text"]}"',
        f'cursor = "{sem["cursor"]}"',
        "",
        "[colors.selection]",
        f'text = "{ui["text"]["hex"]}"',
        f'background = "{ui["selection"]["hex"]}"',
        "",
        "[colors.search.matches]",
        f'foreground = "{ui["base"]["hex"]}"',
        f'background = "{normal["yellow"]["hex"]}"',
        "",
        "[colors.search.focused_match]",
        f'foreground = "{ui["base"]["hex"]}"',
        f'background = "{ui["accent"]["hex"]}"',
        "",
        "[colors.normal]",
    ]
    for k in order:
        out.append(f'{k} = "{normal[k]["hex"]}"')
    out.append("")
    out.append("[colors.bright]")
    for k in order:
        out.append(f'{k} = "{bright[k]["hex"]}"')
    out.append("")
    return "\n".join(out)


def render_kitty(p: dict) -> str:
    ui = p["ui"]
    sem = p["semantic"]
    normal = p["ansi"]["normal"]
    bright = p["ansi"]["bright"]
    order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]

    out = [
        "# Porcelain & Clay — Kitty theme",
        "# Generated from palette.json — do not edit by hand.",
        "",
        f"foreground {ui['text']['hex']}",
        f"background {ui['base']['hex']}",
        f"selection_foreground {ui['text']['hex']}",
        f"selection_background {ui['selection']['hex']}",
        "",
        f"cursor {sem['cursor']}",
        f"cursor_text_color {sem['cursor_text']}",
        "",
        f"active_border_color {ui['accent']['hex']}",
        f"inactive_border_color {ui['subtle']['hex']}",
        f"active_tab_foreground {ui['base']['hex']}",
        f"active_tab_background {ui['accent']['hex']}",
        f"inactive_tab_foreground {ui['subtext']['hex']}",
        f"inactive_tab_background {ui['overlay']['hex']}",
        "",
    ]
    for k in order:
        out.append(f"color{normal[k]['index']} {normal[k]['hex']}")
    for k in order:
        out.append(f"color{bright[k]['index']} {bright[k]['hex']}")
    out.append("")
    return "\n".join(out)


def render_herdr_toml(p: dict) -> str:
    ui = p["ui"]
    normal = p["ansi"]["normal"]
    return "\n".join(
        [
            "# Porcelain & Clay — Herdr terminal & Navigator theme",
            "# Generated from palette.json — paste into ~/.config/herdr/config.toml",
            "# and run: herdr server reload-config",
            "",
            "[theme]",
            'name = "rose-pine-dawn"',
            "auto_switch = false",
            "",
            "[theme.custom]",
            f'accent = "{ui["accent"]["hex"]}"',
            f'panel_bg = "{ui["base"]["hex"]}"',
            f'surface_dim = "{ui["surface"]["hex"]}"',
            f'surface0 = "{ui["overlay"]["hex"]}"',
            f'surface1 = "{ui["selection"]["hex"]}"',
            f'overlay0 = "{ui["mark"]["hex"]}"',
            f'overlay1 = "{ui["muted"]["hex"]}"',
            f'text = "{ui["text"]["hex"]}"',
            f'subtext0 = "{ui["subtext"]["hex"]}"',
            f'red = "{normal["red"]["hex"]}"',
            f'green = "{normal["green"]["hex"]}"',
            f'yellow = "{normal["yellow"]["hex"]}"',
            f'blue = "{normal["blue"]["hex"]}"',
            f'teal = "{normal["cyan"]["hex"]}"',
            f'mauve = "{normal["magenta"]["hex"]}"',
            f'peach = "{ui["accent"]["hex"]}"',
            "",
        ]
    )


def render_herdr_app_json(p: dict) -> str:
    ui = p["ui"]
    sem = p["semantic"]
    normal = p["ansi"]["normal"]
    bright = p["ansi"]["bright"]
    order = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
    ansi = [normal[k]["hex"] for k in order] + [bright[k]["hex"] for k in order]
    payload = {
        "name": p["name"],
        "mode": p["mode"],
        "background": ui["base"]["hex"],
        "foreground": ui["text"]["hex"],
        "selection": ui["selection"]["hex"],
        "cursor": sem["cursor"],
        "ansi": ansi,
        "colors": {
            "accent": ui["accent"]["hex"],
            "accent_foreground": ui["base"]["hex"],
            "solid": ui["accent"]["hex"],
            "solid_foreground": ui["base"]["hex"],
        },
    }
    return json.dumps(payload, indent=2) + "\n"


def port_readmes() -> dict[str, str]:
    return {
        "ports/ghostty/README.md": (
            "# Porcelain & Clay for Ghostty\n\n"
            "Copy `porcelain-clay` into `~/.config/ghostty/themes/porcelain-clay`, then add to `~/.config/ghostty/config`:\n\n"
            "```ini\ntheme = porcelain-clay\n```\n"
        ),
        "ports/foot/README.md": (
            "# Porcelain & Clay for Foot\n\n"
            "Copy `porcelain-clay.ini` into `~/.config/foot/porcelain-clay.ini`, then include it at the top of `~/.config/foot/foot.ini`:\n\n"
            "```ini\ninclude=~/.config/foot/porcelain-clay.ini\n```\n"
        ),
        "ports/alacritty/README.md": (
            "# Porcelain & Clay for Alacritty\n\n"
            "Copy `porcelain-clay.toml` into `~/.config/alacritty/themes/porcelain-clay.toml`, then import it in `~/.config/alacritty/alacritty.toml`:\n\n"
            '```toml\n[general]\nimport = ["~/.config/alacritty/themes/porcelain-clay.toml"]\n```\n'
        ),
        "ports/kitty/README.md": (
            "# Porcelain & Clay for Kitty\n\n"
            "Copy `porcelain-clay.conf` into `~/.config/kitty/themes/porcelain-clay.conf`, then include it in `~/.config/kitty/kitty.conf`:\n\n"
            "```conf\ninclude themes/porcelain-clay.conf\n```\n"
        ),
        "ports/herdr/README.md": (
            "# Porcelain & Clay for Herdr\n\n"
            "## Herdr Terminal & Navigator (`~/.config/herdr/config.toml`)\n\n"
            "Paste the `[theme]` and `[theme.custom]` blocks from [`porcelain-clay.toml`](porcelain-clay.toml) into `~/.config/herdr/config.toml`, then reload live:\n\n"
            "```sh\nherdr config check\nherdr server reload-config\n```\n\n"
            "Plugins with `inherit_herdr = true` (such as `herdr-navigator`) pick up the Porcelain & Clay tokens automatically.\n\n"
            "## Herdr Desktop (`herdr-app`)\n\n"
            "[`herdr-app.json`](herdr-app.json) provides the full palette payload for Herdr Desktop.\n"
        ),
    }


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    palette = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))

    outputs: dict[str, str] = {
        "assets/palette-card.svg": render_palette_svg(palette),
        "ports/ghostty/porcelain-clay": render_ghostty(palette),
        "ports/foot/porcelain-clay.ini": render_foot(palette),
        "ports/alacritty/porcelain-clay.toml": render_alacritty(palette),
        "ports/kitty/porcelain-clay.conf": render_kitty(palette),
        "ports/herdr/porcelain-clay.toml": render_herdr_toml(palette),
        "ports/herdr/herdr-app.json": render_herdr_app_json(palette),
        **port_readmes(),
    }

    stale: list[str] = []
    for rel, content in outputs.items():
        dest = ROOT / rel
        if check_only:
            if not dest.exists() or dest.read_text(encoding="utf-8") != content:
                stale.append(rel)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")

    if check_only:
        if stale:
            print("Out-of-date generated files:", ", ".join(stale), file=sys.stderr)
            return 1
        print(f"OK: {len(outputs)} generated files match palette.json.")
        return 0

    print(f"Generated {len(outputs)} files from palette.json.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
