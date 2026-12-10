"""Entry: Your Mom's Most Repeated Line.

Three candidate lines were weighed in the builder session:
1. Leaving the house: helmet carried on the elbow instead of worn.
2. Study hour: the book opens on time, the phone opens five minutes later.
3. Missed calls: the fourth attempt is a neighbour sent to knock.

Candidate 2 won: it is the most faithful to the brief (one repeated
nightly moment), the most original in its exact paired times rather
than a generic scolding, and the most memorable at first glance
because the mother's verdict lands at the end.
"""

import os

LINE = (
    "Di meja ini jam 7 buku dibuka, jam 7.05 HP jangan ikut "
    "dibuka — ibu sudah hafal urutannya."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
