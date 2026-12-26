
import csv
from pathlib import Path
from openpyxl import Workbook

csv_file = Path("data/thoi_tiet_hue.csv")
excel_file = Path("data/thoi_tiet_hue.xlsx")

workbook = Workbook()
sheet = workbook.active
sheet.title = "Thoi tiet Hue"

with csv_file.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        sheet.append(row)

workbook.save(excel_file)
print("Da tao file Excel thanh cong!")
