# packages: python-docx
# task: generate a Word document report
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

doc = Document()
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)

title = doc.add_heading("Quarterly Report", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph("Revenue grew ")
run = p.add_run("12%")
run.bold = True
run.font.color.rgb = RGBColor(0x00, 0x80, 0x00)
p.add_run(" over last quarter.")

doc.add_heading("Highlights", level=1)
for item in ["New customers", "Lower churn", "Faster releases"]:
    doc.add_paragraph(item, style="List Bullet")

table = doc.add_table(rows=1, cols=3)
table.style = "Light Grid Accent 1"
for cell, text in zip(table.rows[0].cells, ["Region", "Q1", "Q2"]):
    cell.text = text
for region, q1, q2 in [("North", 10, 14), ("South", 8, 9)]:
    cells = table.add_row().cells
    cells[0].text, cells[1].text, cells[2].text = region, str(q1), str(q2)

section = doc.sections[0]
section.left_margin = section.right_margin = Inches(1)
section.header.paragraphs[0].text = "Confidential"
doc.add_page_break()
doc.add_heading("Appendix", level=1)
doc.save("report.docx")

reloaded = Document("report.docx")
for para in reloaded.paragraphs:
    if para.text:
        print(para.style.name, "-", para.text)
print(len(reloaded.tables), "table(s)")
