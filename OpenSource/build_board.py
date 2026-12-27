#!/usr/bin/env python3
"""Inline OpenSource/board.json into docs/opensource/index.html.

Usage:
    python3 OpenSource/build_board.py

The page is fully self-contained (no fetch, no CDN), so it works from file://
as well as GitHub Pages. Re-run this after editing OpenSource/board.json.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOARD = ROOT / "OpenSource" / "board.json"
PAGE = ROOT / "docs" / "opensource" / "index.html"

START = "/*__BOARD_DATA_START__*/"
END = "/*__BOARD_DATA_END__*/"


def main() -> int:
    if not BOARD.exists():
        print(f"missing {BOARD}", file=sys.stderr)
        return 1
    if not PAGE.exists():
        print(f"missing {PAGE}", file=sys.stderr)
        return 1

    board = json.loads(BOARD.read_text(encoding="utf-8"))
    for key in ("meta", "sprints", "columns", "cards"):
        if key not in board:
            print(f"board.json missing key: {key}", file=sys.stderr)
            return 1

    ids = [c["id"] for c in board["cards"]]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        print(f"duplicate card ids: {sorted(dupes)}", file=sys.stderr)
        return 1
    valid_status = {c["id"] for c in board["columns"]}
    bad = [c["id"] for c in board["cards"] if c.get("status") not in valid_status]
    if bad:
        print(f"cards with unknown status: {bad}", file=sys.stderr)
        return 1

    payload = json.dumps(board, ensure_ascii=False, indent=2)
    payload = payload.replace("</", "<\\/")  # keep the inline <script> safe

    html = PAGE.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(START) + r".*?" + re.escape(END), re.DOTALL
    )
    replacement = f"{START}\nconst DEFAULT_BOARD = {payload};\n{END}"
    new_html, n = pattern.subn(lambda _m: replacement, html, count=1)
    if n != 1:
        print(
            "could not find BOARD_DATA markers in docs/opensource/index.html",
            file=sys.stderr,
        )
        return 1

    PAGE.write_text(new_html, encoding="utf-8")
    print(
        f"inlined {len(board['cards'])} cards across {len(board['sprints'])} sprints "
        f"into {PAGE.relative_to(ROOT)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
