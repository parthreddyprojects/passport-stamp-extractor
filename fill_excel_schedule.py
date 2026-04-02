"""
Step 2: Fill the 'Schedule of Days In/Out of Malaysia' Excel
=============================================================
Reads the extracted stamp data and fills the Excel template.
Saves as a NEW file (does not overwrite the original template).
"""

import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side
from datetime import datetime, timedelta
from copy import copy
import os

# Import the extracted data
from extract_malaysia_stamps import malaysia_travel_data


def parse_date(date_str):
    """Parse DD/MM/YYYY to datetime."""
    if not date_str:
        return None
    return datetime.strptime(date_str, "%d/%m/%Y")


def get_assessment_year(date_in_str, date_out_str):
    """Determine the Malaysian tax assessment year (calendar year)."""
    if date_in_str:
        return parse_date(date_in_str).year
    if date_out_str:
        return parse_date(date_out_str).year
    return None


def group_by_year(data):
    """Group travel records by assessment year."""
    years = {}
    for record in data:
        d_in, p_in, d_out, p_out, conf, notes = record
        year = get_assessment_year(d_in, d_out)
        if year not in years:
            years[year] = []
        years[year].append(record)
    return years


def fill_excel(template_path, output_path, personal_info=None):
    """
    Fill the Schedule of Days In/Out of Malaysia Excel template.

    Args:
        template_path: Path to the original template Excel file
        output_path: Path to save the filled Excel file
        personal_info: Dict with 'name', 'tax_ref', 'passport_no' (optional)
    """
    # Load the template
    wb = openpyxl.load_workbook(template_path)
    ws = wb['Summary']

    # Fill personal info if provided
    if personal_info:
        ws['B1'] = personal_info.get('name', '')
        ws['B2'] = personal_info.get('tax_ref', '')
        ws['B3'] = personal_info.get('passport_no', '')

    # Group data by year
    yearly_data = group_by_year(malaysia_travel_data)
    sorted_years = sorted(yearly_data.keys())

    # The template has sections for multiple years.
    # We'll write data starting from row 8 for the first year,
    # and dynamically add rows for subsequent years.
    # Template structure per year section:
    #   Header row: Year of assessment | Date Into | PP Page | Date Out | PP Page | Days In | Days Out | Status | Section | Notes
    #   Data rows
    #   Summary row with SUM formulas

    # Clear existing data rows and rebuild
    # Start fresh from row 8
    current_row = 8

    for year_idx, year in enumerate(sorted_years):
        records = yearly_data[year]

        # Filter out records where both dates are unknown
        valid_records = [r for r in records if r[0] or r[2]]

        if not valid_records:
            continue

        # Write year header
        ws.cell(row=current_row, column=1, value=f"Year of Assessment {year}")
        ws.cell(row=current_row, column=1).font = Font(bold=True)

        current_row += 1

        first_data_row = current_row

        for rec_idx, (d_in, p_in, d_out, p_out, conf, notes) in enumerate(valid_records):
            row = current_row

            # Date Into Malaysia (Column B)
            if d_in:
                ws.cell(row=row, column=2, value=parse_date(d_in))
                ws.cell(row=row, column=2).number_format = 'DD/MM/YYYY'
            else:
                ws.cell(row=row, column=2, value="VERIFY")
                ws.cell(row=row, column=2).font = Font(color="FF0000", bold=True)

            # Passport Page In (Column C)
            if p_in:
                ws.cell(row=row, column=3, value=p_in)

            # Date Out of Malaysia (Column D)
            if d_out:
                ws.cell(row=row, column=4, value=parse_date(d_out))
                ws.cell(row=row, column=4).number_format = 'DD/MM/YYYY'
            else:
                ws.cell(row=row, column=4, value="VERIFY")
                ws.cell(row=row, column=4).font = Font(color="FF0000", bold=True)

            # Passport Page Out (Column E)
            if p_out:
                ws.cell(row=row, column=5, value=p_out)

            # No. of Days In Malaysia (Column F) = Date Out - Date In + 1
            if d_in and d_out:
                date_in = parse_date(d_in)
                date_out = parse_date(d_out)
                days_in = (date_out - date_in).days + 1
                ws.cell(row=row, column=6, value=days_in)
            elif d_in and not d_out:
                ws.cell(row=row, column=6, value="ongoing")
                ws.cell(row=row, column=6).font = Font(color="0000FF", italic=True)
            else:
                ws.cell(row=row, column=6, value="VERIFY")
                ws.cell(row=row, column=6).font = Font(color="FF0000")

            # No. of Days Out of Malaysia (Column G)
            # = next entry date - current exit date - 1
            # Will be calculated after all rows are written for this year
            ws.cell(row=row, column=7, value=0)  # placeholder

            # Confidence note (Column J)
            note_text = f"[{conf.upper()}] {notes}"
            ws.cell(row=row, column=10, value=note_text)
            if conf == "low" or "UNKNOWN" in notes:
                ws.cell(row=row, column=10).font = Font(color="FF0000")
            elif conf == "medium":
                ws.cell(row=row, column=10).font = Font(color="FF8C00")

            current_row += 1

        last_data_row = current_row - 1

        # Calculate Days Out of Malaysia (gap between exit and next entry)
        for rec_idx in range(len(valid_records) - 1):
            row = first_data_row + rec_idx
            next_row = first_data_row + rec_idx + 1

            d_out_current = valid_records[rec_idx][2]
            d_in_next = valid_records[rec_idx + 1][0]

            if d_out_current and d_in_next:
                date_out = parse_date(d_out_current)
                date_in_next = parse_date(d_in_next)
                days_out = (date_in_next - date_out).days - 1
                if days_out >= 0:
                    ws.cell(row=row, column=7, value=days_out)

        # Summary row
        current_row += 1  # blank row
        summary_row = current_row

        # Total Days In
        ws.cell(row=summary_row, column=6,
                value=f"=SUM(F{first_data_row}:F{last_data_row})")
        ws.cell(row=summary_row, column=6).font = Font(bold=True)

        # Total Days Out
        ws.cell(row=summary_row, column=7,
                value=f"=SUM(G{first_data_row}:G{last_data_row})")
        ws.cell(row=summary_row, column=7).font = Font(bold=True)

        # Residence Status
        # Malaysian tax: >= 182 days = Resident
        total_days_in = sum(
            (parse_date(r[2]) - parse_date(r[0])).days + 1
            for r in valid_records
            if r[0] and r[2]
        )
        status = "Resident" if total_days_in >= 182 else "Non-Resident"
        ws.cell(row=summary_row, column=8, value=status)
        ws.cell(row=summary_row, column=8).font = Font(bold=True)

        current_row += 2  # gap before next year

    # Add notes at the bottom
    current_row += 2
    ws.cell(row=current_row, column=1, value="Notes:")
    ws.cell(row=current_row, column=1).font = Font(bold=True)
    current_row += 1
    ws.cell(row=current_row, column=1,
            value="- RED 'VERIFY' entries need manual verification against passport stamps")
    current_row += 1
    ws.cell(row=current_row, column=1,
            value="- Orange notes indicate medium confidence readings")
    current_row += 1
    ws.cell(row=current_row, column=1,
            value="- Dates extracted from visual inspection of passport scan (image-based, no OCR)")
    current_row += 1
    ws.cell(row=current_row, column=1,
            value="- Days In Malaysia = Date Out - Date In + 1 (inclusive)")

    # Auto-adjust column widths
    for col in range(1, 11):
        ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = 18

    # Save
    wb.save(output_path)
    print(f"\nExcel saved to: {output_path}")
    print(f"Total records: {len(malaysia_travel_data)}")
    print(f"Years covered: {', '.join(str(y) for y in sorted_years)}")
    print("\n[!] IMPORTANT: Review all RED 'VERIFY' entries and correct dates before submission.")


if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))

    template = os.path.join(base_dir, "Sample_Schedule of Days-In-Days-Out.xlsx")
    output = os.path.join(base_dir, "Parth_Schedule_Days-In-Days-Out_DRAFT.xlsx")

    # Update with your details
    personal = {
        "name": "RAUTEELA PARTH KRISHNA REDDY",
        "tax_ref": "",       # Fill in your Malaysian tax reference number
        "passport_no": "",   # Fill in your passport number(s)
    }

    fill_excel(template, output, personal)
