import os

ENTRY = (
    "3:04 a.m.: we're down, coffee's up, and whoever broke it is "
    "fixing it, so accountability is fully staffed."
)


def main():
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
