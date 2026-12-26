import json
import csv
import urllib.request
from pathlib import Path

# Thông tin thành phố Huế
LATITUDE = 16.4637
LONGITUDE = 107.5909

url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=16.4637"
    "&longitude=107.5909"
    "&daily=temperature_2m_max,temperature_2m_min,"
    "precipitation_sum,wind_speed_10m_max"
    "&timezone=Asia%2FHo_Chi_Minh"
    "&forecast_days=7"
)

# Thu thập dữ liệu từ Open-Meteo
with urllib.request.urlopen(url, timeout=30) as response:
    data = json.loads(response.read().decode("utf-8"))

daily = data["daily"]

# Tạo thư mục lưu dữ liệu
Path("data").mkdir(exist_ok=True)
file_csv = Path("data/thoi_tiet_hue.csv")

# Đọc dữ liệu cũ
records = {}

if file_csv.exists():
    with open(file_csv, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records[row["Ngay"]] = row

# Cập nhật dữ liệu mới
for i, ngay in enumerate(daily["time"]):
    records[ngay] = {
        "Ngay": ngay,
        "Nhiet_do_cao_nhat_C": daily["temperature_2m_max"][i],
        "Nhiet_do_thap_nhat_C": daily["temperature_2m_min"][i],
        "Luong_mua_mm": daily["precipitation_sum"][i],
        "Toc_do_gio_max_kmh": daily["wind_speed_10m_max"][i]
    }

# Lưu CSV
columns = [
    "Ngay",
    "Nhiet_do_cao_nhat_C",
    "Nhiet_do_thap_nhat_C",
    "Luong_mua_mm",
    "Toc_do_gio_max_kmh"
]

with open(file_csv, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    for ngay in sorted(records):
        writer.writerow(records[ngay])

print("Đã cập nhật dữ liệu thời tiết thành phố Huế!")
print("Số ngày trong file:", len(records))
