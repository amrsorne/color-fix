#!/usr/bin/env python3
"""WCAG 2.x relative luminance contrast. Use from project-specific audit scripts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Iterable


def _linearize(channel: float) -> float:
    c = channel / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    r, g, b = (_linearize(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg: tuple[int, int, int], bg: tuple[int, int, int]) -> float:
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def passes_wcag(
    ratio: float,
    *,
    large_text: bool = False,
    non_text: bool = False,
) -> bool:
    if non_text or large_text:
        return ratio >= 3.0
    return ratio >= 4.5


_HEX = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def parse_hex(color: str) -> tuple[int, int, int]:
    color = color.strip()
    if not _HEX.match(color):
        raise ValueError(f"not a hex color: {color!r}")
    h = color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) == 8:
        h = h[:6]
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def pick_on_accent(accent_hex: str) -> dict:
    accent = parse_hex(accent_hex)
    black = (0, 0, 0)
    white = (255, 255, 255)
    rb = contrast_ratio(black, accent)
    rw = contrast_ratio(white, accent)
    if rb >= rw:
        return {"on_accent": "#000000", "ratio": round(rb, 2)}
    return {"on_accent": "#ffffff", "ratio": round(rw, 2)}


def load_pairs(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("JSON must be a list of pair objects")
    return data


def audit_pairs(pairs: Iterable[dict]) -> list[dict]:
    results = []
    for item in pairs:
        fg = parse_hex(item["foreground"])
        bg = parse_hex(item["background"])
        ratio = contrast_ratio(fg, bg)
        large = bool(item.get("large_text", False))
        non_text = bool(item.get("non_text", False))
        ok = passes_wcag(ratio, large_text=large, non_text=non_text)
        results.append(
            {
                "context": item.get("context", ""),
                "foreground": item["foreground"],
                "background": item["background"],
                "ratio": round(ratio, 2),
                "pass": ok,
                "large_text": large,
                "non_text": non_text,
            }
        )
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="WCAG contrast helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ratio = sub.add_parser("ratio", help="Contrast between two hex colors")
    p_ratio.add_argument("foreground")
    p_ratio.add_argument("background")

    p_on = sub.add_parser("on-accent", help="Pick #000 or #fff for accent fill")
    p_on.add_argument("accent")

    p_audit = sub.add_parser("audit", help="Audit pairs from JSON file")
    p_audit.add_argument(
        "file",
        help='JSON list: [{"context":"...","foreground":"#...","background":"#...", '
        '"large_text":false,"non_text":false}, ...]',
    )

    args = parser.parse_args()

    if args.cmd == "ratio":
        fg = parse_hex(args.foreground)
        bg = parse_hex(args.background)
        r = contrast_ratio(fg, bg)
        print(json.dumps({"ratio": round(r, 2)}, indent=2))
        return 0

    if args.cmd == "on-accent":
        print(json.dumps(pick_on_accent(args.accent), indent=2))
        return 0

    if args.cmd == "audit":
        results = audit_pairs(load_pairs(args.file))
        failed = [r for r in results if not r["pass"]]
        print(json.dumps({"results": results, "failed_count": len(failed)}, indent=2))
        return 1 if failed else 0

    return 2


if __name__ == "__main__":
    sys.exit(main())