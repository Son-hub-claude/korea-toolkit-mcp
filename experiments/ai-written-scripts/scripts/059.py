# packages: markdown pygments
# task: convert Markdown to HTML
import markdown

source = """
Title: Release Notes
Author: Team

# Version 2.0

[TOC]

## Features
- **Fast** mode
- *Dark* theme

| name | status |
|------|--------|
| api  | done   |

```python
def hello():
    return "world"
```

A footnote here.[^1]

!!! warning
    Back up your data first.

[^1]: The footnote text.
"""

md = markdown.Markdown(
    extensions=["meta", "toc", "tables", "fenced_code", "codehilite", "footnotes", "admonition"],
    extension_configs={"codehilite": {"guess_lang": False}},
    output_format="html",
)
body = md.convert(source)
title = md.Meta.get("title", ["Untitled"])[0]

page = f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title></head><body>{body}</body></html>"
with open("notes.html", "w", encoding="utf-8") as fh:
    fh.write(page)

print(md.toc)
print(md.Meta)
md.reset()
print(md.convert("Some `inline` code"))
print("wrote", len(page), "characters")
