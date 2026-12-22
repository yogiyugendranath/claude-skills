"""Mulank, bhagyank and Chaldean name number.

python numbers.py 1990-08-27 "Sita Sharma"
python numbers.py --bs 2047-05-11
"""
import re
import sys
import unicodedata
from datetime import date

GROUPS = {1: "AIJQY", 2: "BKR", 3: "CGLS", 4: "DMT", 5: "EHNX", 6: "UVW", 7: "OZ", 8: "FP"}
VALUE = {letter: n for n, letters in GROUPS.items() for letter in letters}


def reduce(n):
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n


def numbers(day_text, name="", bs=False):
    m = re.fullmatch(r"([0-9]{4})-([0-9]{1,2})-([0-9]{1,2})", day_text)
    if not m:
        raise ValueError("write the date as YYYY-MM-DD, with a four-digit year")
    year, month, day = map(int, m.groups())
    if bs:  # Bikram Sambat months have up to 32 days
        if not (1 <= month <= 12 and 1 <= day <= 32):
            raise ValueError("that is not a possible Bikram Sambat date")
    else:
        try:
            date(year, month, day)
        except ValueError:
            raise ValueError("there is no such AD date; for Bikram Sambat add --bs") from None
    total = sum(int(d) for d in "".join(m.groups()))
    out = {"mulank": reduce(day), "bhagyank": reduce(total), "date_total": total}
    letters = [c for c in unicodedata.normalize("NFKD", name).upper() if c.isalpha()]
    if any(c not in VALUE for c in letters) or (name and not letters):
        raise ValueError("write the name in English letters")
    if letters:
        out["name_total"] = sum(VALUE[c] for c in letters)
        out["namank"] = reduce(out["name_total"])
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--bs"]
    if not args:
        sys.exit(__doc__)
    try:
        for key, value in numbers(args[0], " ".join(args[1:]), "--bs" in sys.argv).items():
            print(f"{key}: {value}")
    except ValueError as e:
        sys.exit(f"Could not read that: {e}")
