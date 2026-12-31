# packages: reportlab
# task: generate a PDF invoice
from datetime import date

from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

styles = getSampleStyleSheet()
items = [("Design", 10, 80.0), ("Development", 32, 95.0), ("Testing", 8, 60.0)]
data = [["Item", "Hours", "Rate", "Amount"]]
data += [[n, h, f"${r:.2f}", f"${h * r:,.2f}"] for n, h, r in items]
total = sum(h * r for _, h, r in items)
data.append(["", "", "Total", f"${total:,.2f}"])

table = Table(data, colWidths=[70 * mm, 25 * mm, 30 * mm, 35 * mm], repeatRows=1)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#333366")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -2), 0.5, colors.grey),
    ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
    ("FONTNAME", (2, -1), (-1, -1), "Helvetica-Bold"),
]))

drawing = Drawing(400, 150)
chart = VerticalBarChart()
chart.x, chart.y, chart.width, chart.height = 30, 20, 340, 110
chart.data = [[h for _, h, _ in items]]
chart.categoryAxis.categoryNames = [n for n, _, _ in items]
chart.valueAxis.valueMin = 0
drawing.add(chart)


def footer(canvas, doc):
    canvas.drawString(20 * mm, 10 * mm, f"Page {doc.page}")


doc = SimpleDocTemplate("invoice.pdf", pagesize=A4, title="Invoice")
story = [Paragraph("Invoice #001", styles["Title"]), Paragraph(f"Date: {date.today()}", styles["Normal"]),
         Spacer(1, 8 * mm), table, Spacer(1, 10 * mm), drawing]
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("invoice.pdf total", total)
