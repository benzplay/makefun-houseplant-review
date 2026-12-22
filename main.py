import os

TEXT = (
    "Annual review: Exceeds expectations in sunlight placement, meets expectations in watering, "
    "needs improvement on yellowing leaves and unapproved two-week absences; PIP recommended."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
