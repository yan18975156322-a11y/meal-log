#!/usr/bin/env python3
"""A tiny daily calorie / protein logger.

Built for a simple workflow: log each meal with its calories and protein,
then see the day's total against a protein target range.

Examples:
    python meal_log.py add "protein bread x2" 260 15.2
    python meal_log.py preset yeast-protein 30
    python meal_log.py today
"""

import argparse
import json
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("meals.json")
PROTEIN_TARGET = (104, 130)  # grams per day

# Nutrition per 100 g, taken from the labels of products actually in use.
PRESETS = {
    "protein-bread": {"kcal": 260, "protein": 15.2},
    "yeast-protein": {"kcal": 410, "protein": 75},
    "mass-gainer": {"kcal": 362, "protein": 21},
}


def load() -> dict:
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return {}


def save(data: dict) -> None:
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def add_entry(name: str, kcal: float, protein: float) -> None:
    data = load()
    day = data.setdefault(date.today().isoformat(), [])
    day.append({"name": name, "kcal": round(kcal, 1), "protein": round(protein, 1)})
    save(data)
    print(f"Logged: {name} — {kcal:.0f} kcal, {protein:.1f} g protein")
    show_today(data)


def show_today(data: dict | None = None) -> None:
    data = load() if data is None else data
    entries = data.get(date.today().isoformat(), [])
    kcal = sum(e["kcal"] for e in entries)
    protein = sum(e["protein"] for e in entries)
    low, high = PROTEIN_TARGET
    if protein < low:
        status = f"{low - protein:.1f} g protein to go"
    elif protein <= high:
        status = "protein target reached"
    else:
        status = f"{protein - high:.1f} g over the target range"
    print(f"Today: {kcal:.0f} kcal, {protein:.1f} g protein ({status})")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="log a meal by calories and protein")
    p_add.add_argument("name")
    p_add.add_argument("kcal", type=float)
    p_add.add_argument("protein", type=float)

    p_preset = sub.add_parser("preset", help="log a known product by grams")
    p_preset.add_argument("product", choices=sorted(PRESETS))
    p_preset.add_argument("grams", type=float)

    sub.add_parser("today", help="show today's totals")

    args = parser.parse_args()
    if args.command == "add":
        add_entry(args.name, args.kcal, args.protein)
    elif args.command == "preset":
        facts = PRESETS[args.product]
        factor = args.grams / 100
        add_entry(f"{args.product} {args.grams:g}g",
                  facts["kcal"] * factor, facts["protein"] * factor)
    else:
        show_today()


if __name__ == "__main__":
    main()
