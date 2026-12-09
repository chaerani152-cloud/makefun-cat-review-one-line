import os

ENTRY = "My human spent $60 on a cat water fountain, then drinks from the bathroom tap himself because the fountain 'sounds weird'."

def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    print(line)
    print(f"characters: {len(line)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
