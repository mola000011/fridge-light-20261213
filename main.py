"""Your Fridge Light Saw Everything at 3 A.M.

The fridge light keeps the receipts: a cold fried-chicken thigh
eaten at 3 a.m., a dog blamed at breakfast, and now the dog and
the light compare notes. One line, written to /output/entry.txt.
"""

import os

TEXT = (
    "You ate the last cold fried-chicken thigh at 3 a.m. "
    "'for protein after that dream,' blaming the dog at breakfast; "
    "careful, the dog and I talk now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
