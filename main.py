"""Entry: one-line joke about a phone dying at 1%."""

LINE = (
    "At 1% I triage apps like a field medic: Maps lives, "
    "Camera limps, group chat gets a toe tag."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
