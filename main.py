import os

ENTRY = "$57.40 — SOL breaks below the $58.68 support as the 7-day slide extends."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
