import os
import sys

LINE = "I had it done Thursday, but my dad read it over my shoulder and said \"interesting,\" and I've been rewriting it ever since."


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
