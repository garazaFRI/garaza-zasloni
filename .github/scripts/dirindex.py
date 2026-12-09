#!/usr/bin/env python3
"""Create index.html in every directory lacking one."""
import html
import os
import sys
from urllib.parse import quote

SKIP = {".git", ".github"}


def render(rel, dirs, files):
    title = html.escape("/" + rel if rel != "." else "/")
    items = [("../", "../")] if rel != "." else []
    items += [(quote(d) + "/", d + "/") for d in dirs]
    items += [(quote(f), f) for f in files]
    lis = "\n".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for h, t in items)
    return (f"<!DOCTYPE html>\n<html><head><meta charset=\"utf-8\">"
            f"<title>Index of {title}</title></head><body>\n"
            f"<h1>Index of {title}</h1>\n<ul>\n{lis}\n</ul>\n</body></html>\n")


root = sys.argv[1] if len(sys.argv) > 1 else "."
for cur, dirs, files in os.walk(root):
    dirs[:] = sorted(d for d in dirs if d not in SKIP)
    files = sorted(files)
    if "index.html" in files:
        continue
    with open(os.path.join(cur, "index.html"), "w", encoding="utf-8") as f:
        f.write(render(os.path.relpath(cur, root), dirs, files))
