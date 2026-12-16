"""One-line entry for make.fun: bed excuse."""
import os

LINE = "In my defense, you got in at 1 A.M. whispering 'five more minutes,' then hugged me like a life raft — I'm a mattress, not a court order. Case dismissed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
