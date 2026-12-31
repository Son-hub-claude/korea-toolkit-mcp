# packages: openpyxl
# task: create a formatted Excel report
from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo

wb = Workbook()
ws = wb.active
ws.title = "Sales"
rows = [("Product", "Units", "Price"), ("Pen", 120, 1.2), ("Book", 40, 12.5), ("Bag", 15, 30)]
for row in rows:
    ws.append(row)
ws["D1"] = "Total"
for r in range(2, len(rows) + 1):
    ws[f"D{r}"] = f"=B{r}*C{r}"
    ws[f"C{r}"].number_format = '"$"#,##0.00'

for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="4472C4")
    cell.alignment = Alignment(horizontal="center")
ws.column_dimensions["A"].width = 18
ws.freeze_panes = "A2"
ws.conditional_formatting.add("B2:B4", CellIsRule(operator="lessThan", formula=["20"],
                                                  fill=PatternFill("solid", fgColor="FFC7CE")))
table = Table(displayName="SalesTable", ref="A1:D4")
table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium9", showRowStripes=True)
ws.add_table(table)

chart = BarChart()
chart.title = "Units"
chart.add_data(Reference(ws, min_col=2, min_row=1, max_row=4), titles_from_data=True)
chart.set_categories(Reference(ws, min_col=1, min_row=2, max_row=4))
ws.add_chart(chart, "F2")
wb.save("sales.xlsx")

check = load_workbook("sales.xlsx")
for row in check["Sales"].iter_rows(values_only=True):
    print(row)
