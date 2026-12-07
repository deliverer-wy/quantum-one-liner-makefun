import os

line = "Heisenberg was sure of exactly one thing: the moment you measure precisely where your motivation is, you have no idea how fast it's moving."
print(line)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if out_dir:
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
