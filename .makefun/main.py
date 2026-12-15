import os

ENTRY = (
    "Friday Dec 18: BTC $44,720. Long-term holders sent 99,000 BTC to "
    "exchanges vs 17,400 BTC of ETF buying; that distribution, not dip "
    "demand, sets the price."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
