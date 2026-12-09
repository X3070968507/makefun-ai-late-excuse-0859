import os

# Fixed entry text, revised for a sharper punchline.

ENTRY = "Sorry I am late; my other tab was also me, and we spent an hour politely letting each other go first."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
