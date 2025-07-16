import openpyxl as xl
from pathlib import Path
from openpyxl.chart import BarChart, Reference

def add_chart(filename):
    wb = xl.load_workbook(filename)
    sheet = wb["Sheet1"]
    for row in range(2, sheet.max_row+1):
        cell = sheet.cell(row, 2)
        correct_product = cell.value * 2
        correct_product_cell = sheet.cell(row, 5)
        correct_product_cell.value = correct_product

    values = Reference(sheet,
                    max_col=5,
                    min_col=5,
                    min_row=2,
                    max_row=sheet.max_row)
    chart = BarChart()
    chart.add_data(values)
    sheet.add_chart(chart, "f2")
    wb.save(filename)

def main():
    path = Path()
    for file in path.glob("*.xlsx"):
        add_chart(file)

if __name__ == "__main__":
    main()