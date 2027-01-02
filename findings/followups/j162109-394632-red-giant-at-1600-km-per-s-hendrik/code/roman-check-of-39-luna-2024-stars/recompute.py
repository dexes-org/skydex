"""Work the speeds and counts of roman-check-39-stars.csv out again from the measured shifts.   python recompute.py   (standard library only)"""
import csv, math, os
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roman-check-39-stars.csv'))))
K = 4.740470463                       # km/s for 1 mas/yr at 1 kpc
slow = 0
for r in rows:
    if not r['roman_kms']:
        continue
    k = K * float(r['distance_kpc']) * 1000 / float(r['years'])
    v = math.hypot(float(r['moved_east_arcsec']) * k + float(r['solar_share_east_kms']), float(r['moved_north_arcsec']) * k + float(r['solar_share_north_kms']))
    assert abs(v - float(r['roman_kms'])) <= 2, (r['star'], v)
    if r['verdict'].startswith('not'):
        slow += 1
        assert float(r['roman_kms']) + 2 * float(r['roman_error_kms']) < float(r['escape_limit_kms']) + 2, r['star']
tell = sum(r['verdict'] == "can't tell" for r in rows)
assert slow + tell == len(rows)
print(len(rows), 'stars:', slow, 'not as fast as published,', tell, "can't tell, 0 confirmed")
