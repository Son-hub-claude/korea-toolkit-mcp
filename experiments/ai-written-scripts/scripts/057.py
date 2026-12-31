# packages: python-pptx
# task: create a PowerPoint presentation with a chart
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

prs = Presentation()

slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Project Update"
slide.placeholders[1].text = "Q2 summary"

slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Goals"
body = slide.placeholders[1].text_frame
body.text = "Ship v2"
for text, level in [("Improve docs", 0), ("API reference", 1)]:
    para = body.add_paragraph()
    para.text, para.level = text, level

slide = prs.slides.add_slide(prs.slide_layouts[5])
slide.shapes.title.text = "Metrics"
data = CategoryChartData()
data.categories = ["Apr", "May", "Jun"]
data.add_series("Users", (120, 180, 260))
frame = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(1), Inches(2), Inches(8), Inches(4), data)
frame.chart.has_legend = True
frame.chart.legend.position = XL_LEGEND_POSITION.BOTTOM

box = slide.shapes.add_textbox(Inches(1), Inches(6.3), Inches(8), Inches(0.6))
run = box.text_frame.paragraphs[0].add_run()
run.text = "Source: internal analytics"
run.font.size = Pt(12)
run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
slide.notes_slide.notes_text_frame.text = "Mention the growth."

prs.save("update.pptx")
for i, s in enumerate(Presentation("update.pptx").slides, 1):
    print(i, [sh.text_frame.text for sh in s.shapes if sh.has_text_frame])
