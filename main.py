import os

# One-Liner Laughs entry: a single funny one-liner, written deterministically.
# The line is a fixed string (no input, no randomness, no network), so both
# grader runs produce byte-identical output.
LINE = "My calendar invited me to a meeting with myself and I still almost didn't show up."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
