import os

ENTRY = "He is too busy with his phone to brush me, so my soft fur is turning into a desert cactus."

def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
