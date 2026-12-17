import os

LINE = "CEO Sent Screenshot (now it's an incident)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
