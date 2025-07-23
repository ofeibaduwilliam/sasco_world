import openpyxl as xl
from pathlib import Path

def main():
    scores = xl.load_workbook("scores.xlsx")
    names = xl.load_workbook("names.xlsx")
    scores_sheet = scores["Sheet1"]
    names_sheet = names["Sheet1"]

    for score_row in range(1, scores_sheet.max_row+1):
        for name_row in range(2, names_sheet.max_row+1):
            index_score = scores_sheet.cell(score_row,1)
            index_name = names_sheet.cell(name_row, 1)
            name_cell = names_sheet.cell(name_row,2)
            designated_cell = scores_sheet.cell(score_row, 3)
            if index_name.value == index_score.value:
                designated_cell.value = name_cell.value
            else:
                continue
    scores.save("Organised Results.xlsx")

if __name__ == "__main__":
    main()