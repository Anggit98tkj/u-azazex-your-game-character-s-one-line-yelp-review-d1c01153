import os

ENTRY = "★★☆☆☆ 47 deaths to the same spinning blade and he still calls it 'the shortcut.' My gravestone now has a loyalty card. Would not be controlled by him again."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
