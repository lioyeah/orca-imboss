#!/usr/bin/env python3
"""
Master Canvas Assembler for imboss-workspace.figcraft.
Reads modular boards from `docs/design/boards/manifest.json`,
rewrites each board's root transform to the exact coordinates from manifest.json,
renders section headers, assembles them into a single coherent infinite SVG canvas,
converts to native FigCraft (.figcraft), and renders high-res preview PNGs.
"""

import json
import os
import re
import subprocess
import sys

WORKSPACE_ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
DESIGN_DIR = os.path.join(WORKSPACE_ROOT, "docs", "design")
BOARDS_DIR = os.path.join(DESIGN_DIR, "boards")
MANIFEST_PATH = os.path.join(BOARDS_DIR, "manifest.json")
OUTPUT_SVG = os.path.join(DESIGN_DIR, "imboss-workspace.svg")
OUTPUT_FIGCRAFT = os.path.join(DESIGN_DIR, "imboss-workspace.figcraft")
OUTPUT_PNG = os.path.join(DESIGN_DIR, "imboss-workspace-preview.png")


def escape_xml(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def rewrite_root_transform(board_svg: str, x: int, y: int) -> str:
    """Force the outermost <g ...> element's transform to translate(x, y)."""
    match = re.match(r"^\s*<g\b([^>]*)>", board_svg)
    if not match:
        return f'<g transform="translate({x}, {y})">\n{board_svg}\n</g>'

    attrs = match.group(1)
    if re.search(r'\btransform="[^"]*"', attrs):
        new_attrs = re.sub(
            r'\btransform="[^"]*"', f'transform="translate({x}, {y})"', attrs, count=1
        )
    else:
        new_attrs = f'{attrs} transform="translate({x}, {y})"'
    return f"<g{new_attrs}>" + board_svg[match.end() :]


def render_sections(sections: list[dict], canvas_width: int) -> str:
    parts = []
    line_width = max(1200, canvas_width - 120)
    for sec in sections:
        sx = int(sec["x"])
        sy = int(sec["y"])
        title = escape_xml(sec["title"])
        pill_w = max(460, min(780, len(sec["title"]) * 10 + 48))
        parts.append(
            f"""  <g id="{escape_xml(sec['id'])}" transform="translate({sx}, {sy})">
    <rect width="{pill_w}" height="28" rx="6" fill="#e2e8f0"/>
    <text x="14" y="18.5" fill="#1e293b" font-size="12" font-weight="700" letter-spacing="0.4px">{title}</text>
    <line x1="0" y1="36" x2="{line_width}" y2="36" stroke="#cbd5e1" stroke-width="1"/>
  </g>"""
        )
    return "\n".join(parts)


def render_board_preview(defs_content: str, board_svg: str, out_png: str) -> None:
    zeroed = rewrite_root_transform(board_svg, 0, 0)
    wrapped = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -44 1320 904" '
        'width="1320" height="904" '
        "style=\"background:#f8fafc; font-family:-apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', Roboto, sans-serif;\">\n"
        f"{defs_content}\n"
        f"{zeroed}\n"
        "</svg>\n"
    )
    res = subprocess.run(
        ["rsvg-convert", "-o", out_png],
        input=wrapped,
        text=True,
        capture_output=True,
    )
    if res.returncode != 0:
        print(f"rsvg-convert failed for {out_png}:\n{res.stderr}", file=sys.stderr)
        sys.exit(res.returncode)
    print(f"Rendered board preview -> {out_png}")


def assemble() -> None:
    if not os.path.exists(MANIFEST_PATH):
        print(f"Error: manifest not found at {MANIFEST_PATH}", file=sys.stderr)
        sys.exit(1)

    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    canvas_cfg = manifest.get("canvas", {})
    width = int(canvas_cfg.get("width", 5680))
    height = int(canvas_cfg.get("height", 3220))
    bg = canvas_cfg.get("background", "#f8fafc")

    defs_path = os.path.join(BOARDS_DIR, "defs.svg")
    defs_content = ""
    if os.path.exists(defs_path):
        with open(defs_path, "r", encoding="utf-8") as f:
            defs_content = f.read().strip()

    header_path = os.path.join(BOARDS_DIR, "header.svg")
    header_content = ""
    if os.path.exists(header_path):
        with open(header_path, "r", encoding="utf-8") as f:
            header_content = f.read().strip()

    sections_content = render_sections(manifest.get("sections", []), width)

    boards_content = []
    for b in manifest.get("boards", []):
        board_file = os.path.join(BOARDS_DIR, b["file"])
        if not os.path.exists(board_file):
            print(f"Warning: Board file {board_file} missing, skipping...")
            continue
        with open(board_file, "r", encoding="utf-8") as bf:
            b_text = bf.read().strip()
        placed = rewrite_root_transform(b_text, int(b["x"]), int(b["y"]))
        boards_content.append(placed)

        if b.get("preview"):
            render_board_preview(
                defs_content, b_text, os.path.join(DESIGN_DIR, b["preview"])
            )

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" style="background:{bg}; font-family:-apple-system, BlinkMacSystemFont, \'Inter\', \'Segoe UI\', Roboto, sans-serif;">',
        defs_content,
        header_content,
        sections_content,
        "\n\n".join(boards_content),
        "</svg>",
    ]

    full_svg = "\n".join(svg_parts)

    with open(OUTPUT_SVG, "w", encoding="utf-8") as f:
        f.write(full_svg)
    print(f"Assembled master SVG -> {OUTPUT_SVG}")

    res_conv = subprocess.run(
        ["figcraft-cli", "convert", OUTPUT_SVG, OUTPUT_FIGCRAFT],
        capture_output=True,
        text=True,
    )
    if res_conv.returncode != 0:
        print(f"FigCraft convert failed:\n{res_conv.stderr}", file=sys.stderr)
        sys.exit(res_conv.returncode)
    print(f"Converted to native FigCraft -> {OUTPUT_FIGCRAFT}")

    res_render = subprocess.run(
        ["figcraft-cli", "render", "--out", OUTPUT_PNG, OUTPUT_FIGCRAFT],
        capture_output=True,
        text=True,
    )
    if res_render.returncode != 0:
        print(f"FigCraft render warning:\n{res_render.stderr}", file=sys.stderr)
    else:
        print(f"Rendered preview PNG -> {OUTPUT_PNG}")


if __name__ == "__main__":
    assemble()
