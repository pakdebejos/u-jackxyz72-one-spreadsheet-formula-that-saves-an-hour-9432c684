# Variant A: find what is missing between two lists, in one spill.
# FILTER keeps issued items, MATCH tests membership in the paid list.
# ISNA turns no-match into the keep signal, blanks are excluded first.
# UNIQUE collapses repeats and IFERROR turns no-missing into words.
import os

# The exact entry text, held under the 1000 character gate.
TEXT = """Find what's missing between two lists (Google Sheets & Excel 365)
Paste once in D2 - do not drag; results spill down:
=IFERROR(UNIQUE(FILTER(A2:A1000,(A2:A1000<>"")*ISNA(MATCH(A2:A1000,B2:B1000,0)))),"All matched")

Example - A: invoices issued, B: invoices paid
A        B        D (result)
INV-101  INV-102  INV-101
INV-102  INV-104  INV-103
INV-103
INV-104

When to use: reconciling issued vs paid, stock vs counted, signups vs attendees - one paste replaces a VLOOKUP column, filtering #N/A, and hand-deleting rows across hundreds of lines.

Error checklist:
- #SPILL! (Excel): clear the cells below D2; the spill needs empty room.
- "INV-101 " is not "INV-101": trailing spaces never match - trim both columns first.
- Text vs number: 001 stored as text will not match 1; make both columns the same type.
- More than 999 rows: raise both 1000s to the same bigger number.
- Blanks ignored, duplicates show once, a perfect match returns "All matched", not an error.
"""

# Write the guide to the path the program harness reads.
def main():
    # The sandbox may not have created the output folder yet.
    os.makedirs("/output", exist_ok=True)
    # UTF-8 with no extra decoration, exactly as judged.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)

# Run only when executed as the entry program.
if __name__ == "__main__":
    main()
