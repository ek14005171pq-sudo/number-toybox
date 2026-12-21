"""toybox の関数を集めて、一覧ページ docs/index.html を作る。

使い方：python3 build_page.py
"""
import html
import importlib
import pkgutil
from pathlib import Path

import toybox


def collect():
    rows = []
    for info in sorted(pkgutil.iter_modules(toybox.__path__), key=lambda i: i.name):
        mod = importlib.import_module(f"toybox.{info.name}")
        func = getattr(mod, info.name)
        examples = []
        for args in mod.EXAMPLES:
            call = f"{info.name}({', '.join(repr(a) for a in args)})"
            examples.append((call, repr(func(*args))))
        rows.append((mod.TITLE, mod.DESCRIPTION, examples))
    return rows


def render(rows):
    cards = []
    for title, desc, examples in rows:
        ex = "".join(
            f"<li><code>{html.escape(call)}</code> → <code>{html.escape(out)}</code></li>"
            for call, out in examples
        )
        cards.append(
            f"<section><h2>{html.escape(title)}</h2><p>{html.escape(desc)}</p><ul>{ex}</ul></section>"
        )
    return (
        "<!DOCTYPE html><html lang=\"ja\"><head><meta charset=\"utf-8\">"
        "<title>数のおもちゃ箱</title>"
        "<style>body{font-family:sans-serif;max-width:720px;margin:2rem auto;padding:0 1rem}"
        "section{border:1px solid #ccc;border-radius:8px;padding:0 1rem;margin:1rem 0}"
        "code{background:#f2f2f2;padding:0 4px}</style></head><body>"
        "<h1>数のおもちゃ箱</h1>" + "".join(cards) + "</body></html>"
    )


if __name__ == "__main__":
    out = Path(__file__).parent / "docs" / "index.html"
    out.write_text(render(collect()), encoding="utf-8")
    print(f"{out} を作りました（{len(collect())} 個）")
