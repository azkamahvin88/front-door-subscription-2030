import os

LINE = (
    "By 2030, your front door will need a subscription, "
    "and the free plan will let you climb in through the window twice a month."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
