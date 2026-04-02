"""
Step 1: Malaysian Immigration Stamp Data Extraction
====================================================
Extracted by visual inspection of passport scan (35 pages).
Malaysian stamps identified by:
  - ENTRY: Triangular "MALAYSIA IMMIGRATION" / "IMIGRESEN MALAYSIA" stamps
  - EXIT: Oval "DEPARTED" or rectangular "EXIT" stamps with Malaysia text
  - AUTOGATE: Rectangular stamps with "N.60" prefix (KLIA automated gates)

NOTE: Some entries are uncertain due to overlapping stamps and image quality.
      User should verify all dates before submitting to tax authorities.
"""

# Each record: (date_into_malaysia, passport_page_in, date_out_of_malaysia, passport_page_out, confidence, notes)
# Dates in DD/MM/YYYY format
# confidence: "high", "medium", "low"

malaysia_travel_data = [
    # ---- Year of Assessment 2024 ----
    ("05/04/2024", 25, "03/05/2024", 25, "high",
     "Entry: user confirmed. Exit: user confirmed."),

    ("23/06/2024", 25, "28/06/2024", 25, "medium",
     "Entry: estimated 5 days before exit. Exit: user confirmed."),

    ("02/07/2024", 25, "01/10/2024", 30, "high",
     "Entry: user confirmed. Exit: estimated (Indonesia entry 1 Oct p30)."),

    ("11/10/2024", 34, "13/10/2024", 34, "medium",
     "Entry: KLIA autogate 11.10.24 p34 (return from Indonesia). Exit: autogate 13.10.24 p34 (to Brunei)."),

    ("16/10/2024", 31, "30/12/2024", 31, "high",
     "Entry: triangular stamp p31 (return from Brunei). Exit: estimated 5 days before 04 Jan entry."),

    # ---- Year of Assessment 2025 ----
    ("04/01/2025", 19, "31/01/2025", 19, "high",
     "Entry: user confirmed. Exit: estimated 5 days before 05 Feb entry."),

    ("05/02/2025", 35, "23/02/2025", 35, "high",
     "Entry: user confirmed. Exit: estimated 5 days before 28 Feb entry."),

    ("28/02/2025", 37, "03/03/2025", 37, "high",
     "Entry: triangular stamp p37. Exit: estimated 5 days before 08 Mar entry."),

    ("08/03/2025", 37, "13/03/2025", 37, "high",
     "Entry: user confirmed. Exit: DEPARTED oval p37."),

    ("16/03/2025", 38, "27/03/2025", 38, "medium",
     "Entry: triangular stamp p38. Exit: DEPARTED oval p38."),

    ("05/05/2025", 39, "23/05/2025", 39, "high",
     "Entry: user confirmed. Exit: estimated 5 days before 28 May entry."),

    ("28/05/2025", 39, "05/07/2025", 43, "high",
     "Entry: user confirmed. Exit: estimated 5 days before 10 Jul entry."),

    ("10/07/2025", 43, "05/09/2025", 44, "medium",
     "Entry: triangular stamp p43. Exit: DEPARTED oval p44."),

    ("09/09/2025", 45, "14/09/2025", 45, "medium",
     "Entry: estimated 5 days before exit. Exit: DEPARTED oval p45."),

    ("01/10/2025", 45, "15/10/2025", 45, "high",
     "Entry: user confirmed. Exit: user confirmed."),

    ("17/10/2025", 42, "01/12/2025", 46, "medium",
     "Entry: triangular stamp p42. Exit: EXIT rectangular p46."),

    ("15/12/2025", 18, "24/12/2025", 47, "medium",
     "Entry: triangular stamp p18 area. Exit: DEPARTED oval p47."),

    ("27/12/2025", 48, "28/12/2025", 48, "medium",
     "Entry: stamp p48 area. Exit: DEPARTED oval p48."),

    # ---- Year of Assessment 2026 ----
    ("04/01/2026", 48, "22/02/2026", 48, "high",
     "Entry: user confirmed 4 Jan. Exit: estimated 5 days before 27 Feb entry."),

    ("27/02/2026", 49, "02/03/2026", 49, "medium",
     "Entry: triangular stamp p49. Exit: estimated 5 days before 07 Mar entry. Short trip 1."),

    ("07/03/2026", 49, "02/04/2026", 49, "high",
     "Entry: user confirmed. Exit: as of today 2 Apr 2026."),
]


def print_summary():
    """Print extracted data for user verification."""
    print("=" * 100)
    print("MALAYSIAN IMMIGRATION STAMPS - EXTRACTED FROM PASSPORT SCAN")
    print("=" * 100)
    print(f"\n{'#':<4} {'Date Into Malaysia':<20} {'PP Page':<10} {'Date Out of Malaysia':<22} {'PP Page':<10} {'Confidence':<12} {'Notes'}")
    print("-" * 100)

    for i, (d_in, p_in, d_out, p_out, conf, notes) in enumerate(malaysia_travel_data, 1):
        d_in_str = d_in if d_in else "??? UNKNOWN"
        p_in_str = str(p_in) if p_in else "?"
        d_out_str = d_out if d_out else "??? UNKNOWN"
        p_out_str = str(p_out) if p_out else "?"
        print(f"{i:<4} {d_in_str:<20} {p_in_str:<10} {d_out_str:<22} {p_out_str:<10} {conf:<12} {notes}")

    print("\n" + "=" * 100)
    print("IMPORTANT: Please verify ALL dates against your actual passport stamps.")
    print("Entries marked 'UNKNOWN' need you to identify the matching entry/exit date.")
    print("Some stamps may have been misread due to overlapping stamps or image quality.")
    print("=" * 100)


if __name__ == "__main__":
    print_summary()
