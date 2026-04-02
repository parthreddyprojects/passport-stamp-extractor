# Passport Stamp Extractor - Malaysia Days In/Out Schedule

Two Python scripts to extract Malaysian immigration stamps from a scanned passport PDF and fill the Malaysian tax **Schedule of Days In/Out of Malaysia** Excel template.

## How it works

### 1. `extract_malaysia_stamps.py` - Stamp Data Extraction

Extracts Malaysian immigration entry/exit dates from a passport scan by identifying:
- **Entry stamps**: Triangular "MALAYSIA IMMIGRATION" / "IMIGRESEN MALAYSIA" stamps
- **Exit stamps**: Oval "DEPARTED" or rectangular "EXIT" stamps
- **Autogate stamps**: Rectangular KLIA automated gate stamps with `N.60` prefix

Each record includes the date, passport page number, confidence level, and notes.

```bash
python extract_malaysia_stamps.py
```

Prints a summary table of all extracted entry/exit dates for verification.

### 2. `fill_excel_schedule.py` - Excel Template Filler

Takes the extracted stamp data and fills the standard Malaysian tax "Schedule of Days In/Out of Malaysia" Excel template:
- Groups travel records by assessment year
- Calculates days in/out of Malaysia
- Determines residence status (182+ days = Resident)
- Flags medium-confidence entries for review
- Saves as a new file (original template untouched)

```bash
python fill_excel_schedule.py
```

Generates `Parth_Schedule_Days-In-Days-Out_DRAFT.xlsx` from the template.

## Requirements

```
pip install openpyxl pymupdf Pillow
```

## Usage

1. Update the travel data in `extract_malaysia_stamps.py` with your dates
2. Place your Excel template as `Sample_Schedule of Days-In-Days-Out.xlsx` in the same directory
3. Run `python fill_excel_schedule.py` to generate the filled schedule
4. Review all entries, especially those marked with `*` (medium confidence)

## Notes

- Dates marked as "estimated" use a 5-day buffer before the next known entry
- Medium-confidence entries are flagged in the Notes column
- Always verify against actual passport stamps before submission
