import os

LINE = "Sorry — I closed my eyes for the vision statement and woke up in the action items."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
