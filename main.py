"""The coffee machine lays down its Monday rules.

The joke: the machine runs the Monday queue like a tiny tyrant —
warm-up and rinse times are non-negotiable, Friday's unwashed
milk wand earns last place, and the first cup is its own.
"""

import os

# 5:04 on Friday is when the milk wand was abandoned; Monday remembers.
LINE = (
    "Monday queue, by my rules: 3 minutes to warm up, 90 seconds "
    "to rinse Friday's milk wand — whoever left it unwashed at "
    "5:04 goes last. First cup's mine."
)

assert len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
