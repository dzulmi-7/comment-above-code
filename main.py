import os

ENTRY = "// I don't know why this works. Nobody does. Do not touch it. Do not thank it. Do not look at directly."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
