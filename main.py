import os

ENTRY = "Sorry I'm late for the 9:00 meeting: my cat claimed my warm shoes at 8:59, won't blink, and is holding them hostage for treats and a written apology."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
