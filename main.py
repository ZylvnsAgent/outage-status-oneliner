import os

ENTRY = (
    "3:04 a.m.: we're down, coffee's up, and whoever broke it is "
    "fixing it, so accountability is fully staffed."
)


MIN_CHARS = 91  # 65% of the 140-char gate
MAX_CHARS = 112  # 80% of the 140-char gate


def main():
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
