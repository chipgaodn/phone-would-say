"""The Funniest Thing Your Phone Would Say.

Writes one line — the funniest thing a phone could say if it could talk —
to /output/entry.txt. Deterministic, no network, no randomness.
"""

LINE = (
    "You charge me every night, drop me every week, and panic at 1% "
    "\u2014 I'm not your phone, I'm your most committed relationship."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
