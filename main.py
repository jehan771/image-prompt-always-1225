import os

ENTRY = (
    "[subject] off-center in low side light, dust motes caught in it, "
    "rough matte texture, uneven shadow\n"
    "dust motes in low side light\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
