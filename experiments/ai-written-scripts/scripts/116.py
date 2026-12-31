# packages: pypandoc_binary weasyprint
# task: convert HTML to a styled PDF
from datetime import date

from weasyprint import CSS, HTML

rows = "".join(f"<tr><td>Item {i}</td><td>{i * 3}</td><td>${i * 12.5:.2f}</td></tr>" for i in range(1, 41))
html = f"""
<html><head><meta charset="utf-8"><title>Stock report</title></head>
<body><h1>Stock report</h1><p>{date.today():%d %B %Y}</p>
<table><thead><tr><th>Name</th><th>Qty</th><th>Value</th></tr></thead><tbody>{rows}</tbody></table>
</body></html>
"""

css = CSS(string="""
@page { size: A4; margin: 2cm; @bottom-right { content: "Page " counter(page) " of " counter(pages); } }
body { font-family: sans-serif; }
h1 { color: #234; border-bottom: 2px solid #234; }
table { width: 100%; border-collapse: collapse; }
th, td { border: 1px solid #ccc; padding: 6px; }
thead { display: table-header-group; }
tr:nth-child(even) { background: #f4f4f4; }
""")

document = HTML(string=html).render(stylesheets=[css])
print("pages:", len(document.pages))
document.write_pdf("stock.pdf")

pdf_bytes = HTML(string="<h2>Cover</h2>").write_pdf()
with open("cover.pdf", "wb") as fh:
    fh.write(pdf_bytes)
print("cover size:", len(pdf_bytes))
