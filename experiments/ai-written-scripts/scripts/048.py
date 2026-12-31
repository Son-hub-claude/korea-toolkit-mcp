# packages: xlsxwriter
# task: Excel file with charts and formulas
import datetime as dt

import xlsxwriter

with xlsxwriter.Workbook("budget.xlsx") as wb:
    ws = wb.add_worksheet("Budget")
    header = wb.add_format({"bold": True, "bg_color": "#D9E1F2", "border": 1})
    money = wb.add_format({"num_format": "$#,##0.00"})
    datefmt = wb.add_format({"num_format": "yyyy-mm-dd"})
    red = wb.add_format({"bg_color": "#FFC7CE", "font_color": "#9C0006"})

    ws.write_row("A1", ["Date", "Item", "Cost"], header)
    rows = [(dt.date(2024, 1, 5), "Rent", 1200), (dt.date(2024, 1, 9), "Food", 340.5),
            (dt.date(2024, 1, 15), "Travel", 120), (dt.date(2024, 1, 20), "Power", 80)]
    for r, (day, item, cost) in enumerate(rows, start=1):
        ws.write_datetime(r, 0, dt.datetime.combine(day, dt.time()), datefmt)
        ws.write_string(r, 1, item)
        ws.write_number(r, 2, cost, money)

    last = len(rows) + 1
    ws.write(last, 1, "Total", header)
    ws.write_formula(last, 2, f"=SUM(C2:C{last})", money)
    ws.set_column("A:B", 14)
    ws.set_column("C:C", 12)
    ws.freeze_panes(1, 0)
    ws.autofilter(0, 0, len(rows), 2)
    ws.conditional_format(f"C2:C{last}", {"type": "cell", "criteria": ">", "value": 500, "format": red})

    chart = wb.add_chart({"type": "pie"})
    chart.add_series({"name": "Costs", "categories": f"=Budget!$B$2:$B${last}",
                      "values": f"=Budget!$C$2:$C${last}", "data_labels": {"percentage": True}})
    chart.set_title({"name": "Spending"})
    ws.insert_chart("E2", chart)

print("wrote budget.xlsx with", len(rows), "rows")
