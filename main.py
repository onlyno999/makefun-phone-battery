import os

# Revised: the battery keeps receipts, not charge.
line = "At 3% my phone battery stopped being a battery and became a countdown with opinions about my life choices."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
