import os

LINE = (
    "BTC $46,850 on Friday, Dec 18: the Fed's Dec 9 hike drove $238M of "
    "spot-ETF outflows, leaving no bid for Dec 18 quadruple-witching de-risking."
)

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
