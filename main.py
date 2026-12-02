import os

# The one-star review of Planet Earth to ship (exact text, do not alter).
LINE = "One star: no manual, the only support channel is prayer, and when I asked for a refund I was told the exits are marked 'everywhere.'"

_OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def entry_path() -> str:
    base = os.environ.get(_OUTPUT_DIR_ENV, os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
