import os

LINE = "Sorry I'm late: my cat hid my keys under the fridge, and I only found them after I apologized to the fridge."
assert 1 <= len(LINE) <= 120, "the gate allows 1 to 120 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
