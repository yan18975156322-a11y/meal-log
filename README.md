# Meal Log

A tiny command-line logger for daily calories and protein, built to support a
muscle-gain / fat-loss routine with a protein target of 104–130 g per day.

## Usage

```bash
# Log a meal directly
python meal_log.py add "protein bread x2" 260 15.2

# Log a known product by weight (nutrition per 100 g from the label)
python meal_log.py preset yeast-protein 30
python meal_log.py preset mass-gainer 25

# See today's totals and how far you are from the protein target
python meal_log.py today
```

Entries are stored in `meals.json` next to the script, grouped by date.
No dependencies — Python 3.10+ standard library only.
