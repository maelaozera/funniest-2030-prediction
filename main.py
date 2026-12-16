"""Write a one-line, wholesome prediction for the year 2030."""

import os


def build_prediction():
    parts = [
        "By 2030 my fridge will meal-prep, ",
        "my vacuum will gossip with the neighbor's robot, ",
    ]
    parts.append("and I'll still be eating cereal ")
    parts.append("straight from the box at midnight.")
    text = "".join(parts).strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("prediction must be 1-160 characters")
    if "\n" in text:
        raise ValueError("prediction must be one line")
    return text


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(build_prediction() + "\n")


if __name__ == "__main__":
    main()
