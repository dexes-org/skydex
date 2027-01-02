"""Prints the quoted numbers from brightness.csv (standard Python only)."""
import csv, os
for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "brightness.csv"))):
    print(r["year"], r["source"], "4.6 micron:", r["times_4p6"], "+-", r["error_4p6"], "times the reference level")
