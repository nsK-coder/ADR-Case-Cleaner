# ADR Case Cleaner

Clean messy adverse drug reaction (ADR) reports with Python and pandas.

ADR reports often arrive messy: the same report entered twice, missing ages, and drug names typed in different ways ("Amoxicillin", "amoxicillin", "IBUPROFEN"). This tool fixes all three, so the data is ready to analyse.

## What it does

`clean_adr.py` takes `adr_reports_messy.csv` and:

1. **Fixes drug names** — removes extra spaces and makes the first letter capital, so "amoxicillin" and "IBUPROFEN" count as the same drug.
2. **Removes duplicate rows** — reports entered twice are kept only once.
3. **Fills missing ages** — with the median age of the reports.
4. **Adds an age group** — `Older` (45 or above) or `Young` (below 45).
5. **Saves the clean file** as `adr_cleaned.csv` and prints a short summary.

## Files

| File | What it is |
| --- | --- |
| `adr_reports_messy.csv` | 15 messy ADR reports — the input |
| `clean_adr.py` | The cleaner script |
| `adr_cleaned.csv` | 12 clean ADR reports — the output |

## How to run it

```bash
pip install pandas
python clean_adr.py
```

## Before and after

| | Messy file | Clean file |
| --- | --- | --- |
| Rows | 15 | 12 |
| Duplicate rows | 3 | 0 |
| Missing ages | 2 | 0 (filled with median age 45) |
| Drug name spellings | 8 (mixed case) | 5 (one per drug) |

Clean data summary: Amoxicillin 3, Paracetamol 3, Ibuprofen 3, Metformin 2, Atorvastatin 1. Serious reports: 1 each for Amoxicillin, Paracetamol, Metformin and Atorvastatin. Most common adverse event: Rash (3). Age groups: Older 8, Young 4.

## Note

The data in this repo is invented practice data, made for learning — not real patient reports. Built while learning Python for pharmacy; the cleaning steps come from Lesson 5 (pandas) of [Python-for-Pharmacy-Students](https://github.com/nsK-coder/Python-for-Pharmacy-Students).
