"""Build research-smarter/templates/notebook.html (issue #21).

The live notebook embeds the mind map page unchanged, so the map looks and works
exactly like templates/mind-map.html. This script puts that page into the notebook
source as a JavaScript string and writes the finished template.

Usage: python3 tools/build_notebook_template.py
Run it again whenever tools/notebook-template-src.html or templates/mind-map.html changes.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "notebook-template-src.html")
MM = os.path.join(ROOT, "research-smarter", "templates", "mind-map.html")
OUT = os.path.join(ROOT, "research-smarter", "templates", "notebook.html")

src = open(SRC).read()
mm = open(MM).read()
assert src.count("__MIND_MAP_TEMPLATE__") == 1 and src.count("__NOTEBOOK_DATA__") == 1
assert mm.count("__MIND_MAP_DATA__") == 1
# A JSON string is a valid JS string literal; escape "</" so "</script>" can't end the block.
literal = json.dumps(mm).replace("</", "<\\/")
open(OUT, "w").write(src.replace("__MIND_MAP_TEMPLATE__", literal))
print("wrote", os.path.relpath(OUT, ROOT), os.path.getsize(OUT), "bytes")
