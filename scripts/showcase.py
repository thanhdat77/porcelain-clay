#!/usr/bin/env python3
"""Render illustrative README previews from palette.json (not app screenshots)."""
import json
from html import escape
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent


def render(p):
    ui = {k: v['hex'] for k, v in p['ui'].items()}
    colors = {**ui, **p['semantic']}
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="850" viewBox="0 0 1120 850"><rect width="1120" height="850" rx="16" fill="{ui["base"]}"/>']

    def rect(x, y, w, h, color, radius=0):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>')

    def text(x, y, value, color='text', size=17):
        parts.append(f'<text x="{x}" y="{y}" fill="{colors.get(color, color)}" font-family="CommitMono, DejaVu Sans Mono, monospace" font-size="{size}" xml:space="preserve" textLength="{len(value) * size * 0.6024:.2f}" lengthAdjust="spacingAndGlyphs">{escape(value)}</text>')

    def code(y, spans):
        x = 58
        for value, role in spans:
            text(x, y, value, role)
            x += len(value) * 10.24

    text(32, 38, 'PORCELAIN & CLAY / LIGHT', 'accent', 21)
    text(32, 67, 'Illustrative preview · palette-driven, not an application screenshot', 'muted', 14)
    rect(32, 92, 1056, 40, ui['surface'], 6)
    text(54, 118, 'ceramic.lua', 'accent')
    text(834, 118, 'syntax / selection', 'muted', 14)
    lines = [
        [('  -- Warm surfaces. Crisp ink. Ceramic accents.', 'comment')],
        [('  local ', 'keyword'), ('Vessel', 'type'), (' = {}', 'operator')],
        [('  function ', 'keyword'), ('Vessel', 'type'), ('.', 'operator'), ('fire', 'function'), ('(name, temperature)', 'parameter')],
        [('    local ', 'keyword'), ('glaze', 'text'), (' = ', 'operator'), ('"smoky celadon"', 'string')],
        [('    if ', 'keyword'), ('temperature', 'text'), (' > ', 'operator'), ('1320', 'number'), (' then', 'keyword')],
        [('      return ', 'keyword'), ('nil', 'constant'), (', ', 'operator'), ('"kiln too hot"', 'string')],
        [('    end', 'keyword')],
        [('    return ', 'keyword'), ('name', 'text'), (', ', 'operator'), ('glaze', 'text')],
        [('  end', 'keyword')],
    ]
    rect(54, 325, 510, 25, ui['selection'], 3)
    for i, spans in enumerate(lines):
        code(161 + i * 29, spans)
    rect(32, 443, 1056, 30, ui['surface'])
    rect(32, 443, 112, 30, ui['accent'])
    text(45, 464, ' NORMAL ', 'base', 15)
    text(164, 464, 'ceramic.lua     UTF-8 · Lua', 'subtext', 15)
    text(827, 464, 'Porcelain & Clay', 'accent', 15)
    text(32, 511, 'GIT / DIFF', 'accent', 16)
    rect(32, 526, 508, 30, ui['surface'])
    text(46, 547, '- temperature = 1400', 'error', 16)
    rect(32, 560, 508, 30, ui['surface'])
    text(46, 581, '+ temperature = 1280', 'ok', 16)
    text(578, 511, 'DIAGNOSTICS / TEXT COLORS', 'accent', 16)
    text(578, 548, 'E  kiln temperature exceeds limit', 'error', 15)
    text(578, 578, 'W  unused variable: glaze', 'warning', 15)
    text(578, 608, 'I  firing schedule loaded', 'info', 15)
    text(578, 638, 'H  consider a lower temperature', 'hint', 15)
    text(32, 638, 'TERMINAL / ANSI 0–15', 'accent', 16)
    for row, group in enumerate(('normal', 'bright')):
        for i, entry in enumerate(p['ansi'][group].values()):
            x = 32 + i * 132
            rect(x, 657 + row * 65, 120, 35, entry['hex'], 5)
            text(x, 710 + row * 65, f'{entry["index"]:02} {entry["hex"]}', 'subtext', 12)
    text(32, 824, 'Opaque canvas shown. Fonts, transparency and plugin settings change the final appearance.', 'muted', 13)
    parts.append('</svg>\n')
    return '\n'.join(parts)


def render_nested(p):
    ui = {k: v['hex'] for k, v in p['ui'].items()}
    sem = p['semantic']
    rainbow = [ui['accent'], sem['function'], sem['string'], sem['keyword'], sem['builtin'], sem['parameter']]
    # Identical source in both panels: only bracket colors change.
    lines = [
        'const kiln = {',
        '  schedule: {',
        '    stages: [',
        '      {',
        '        temperature: 1280,',
        '        glaze: "celadon",',
        '        ready: true,',
        '        sample: inspect({',
        '          tags: "warm, clay",',
        '          note: "brackets {inside} strings",',
        '        }),',
        '      },',
        '    ],',
        '  },',
        '};',
        '// Six bracket levels; matching pairs share a color.',
    ]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="740" viewBox="0 0 1280 740"><rect width="1280" height="740" rx="16" fill="{ui["base"]}"/>']

    def text(x, y, value, color, size=16):
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans Mono, monospace" font-size="{size}" xml:space="preserve">{escape(value)}</text>')

    text(28, 40, 'NESTED BRACKETS / SAME CODE, TWO TREATMENTS', ui['accent'], 21)
    text(28, 70, 'Illustrations, not screenshots. Rainbow is a proposal, not an enabled integration.', ui['muted'], 15)
    for panel in range(2):
        left = 28 + panel * 634
        text(left, 116, 'CURRENT / single-color punctuation' if panel == 0 else 'PROPOSED / rainbow by nesting depth', ui['accent'], 17)
        stack = []
        for row, line in enumerate(lines):
            quote = False
            for col, char in enumerate(line):
                color = ui['text']
                if line.startswith('//'):
                    color = sem['comment']
                elif char == '"':
                    quote = not quote
                    color = sem['string']
                elif quote:
                    color = sem['string']
                elif char in '{[(':
                    color = rainbow[len(stack) % len(rainbow)] if panel else sem['operator']
                    stack.append(char)
                elif char in '}])':
                    assert stack and stack.pop() == {'}': '{', ']': '[', ')': '('}[char]
                    color = rainbow[len(stack) % len(rainbow)] if panel else sem['operator']
                elif char in ':,;.':
                    color = sem['operator']
                elif char.isdigit():
                    color = sem['number']
                if char != ' ':
                    text(left + col * 9.65, 158 + row * 28, char, color)
            assert not quote
        assert not stack
    for i, color in enumerate(rainbow):
        x = 28 + i * 207
        parts.append(f'<rect x="{x}" y="630" width="185" height="8" rx="4" fill="{color}"/>')
        text(x, 664, f'Level {i + 1} {color}', color, 14)
    text(28, 714, 'No plugin installed or enabled by this preview. Brackets inside quoted strings stay string-colored.', ui['muted'], 14)
    parts.append('</svg>\n')
    return '\n'.join(parts)


def main():
    palette = json.loads((ROOT / 'palette.json').read_text())
    outputs = {'showcase.svg': render(palette), 'nested-brackets.svg': render_nested(palette)}
    for name, content in outputs.items():
        path = ROOT / 'assets' / name
        if '--check' in sys.argv:
            if not path.exists() or path.read_text() != content:
                raise SystemExit('Showcase is stale: run python3 scripts/showcase.py')
        else:
            path.write_text(content)
    print('OK: previews match palette.json' if '--check' in sys.argv else 'Generated 2 preview SVGs')


if __name__ == '__main__':
    main()
