"""Loose Button Day: a tiny holiday for the spare button that waited."""

LINE = (
    "Loose Button Day: rescue the spare button from a drawer, "
    "hold it to the light like a medal, and thank it for waiting."
)


def main():
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
