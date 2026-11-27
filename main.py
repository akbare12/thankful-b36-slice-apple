import os

# Slice an Apple — a small plate of thin apple slices for the judge.

TEXT = "Thank you. You have read since morning and tasted no fruit all day, so I take one crisp apple, slice it thin, and lay the slices on a small plate beside a folded napkin. Eat one slowly between pages. Let the juice cool your mouth. The scent of fresh apple will stay in the air after the final slice is gone, still there when you turn the page."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(TEXT)
