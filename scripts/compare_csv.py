import csv
import math
import sys

def load(path):
    with open(path, encoding="utf-8", newline="") as file:
         return list(csv.DictReader(file))

def same(actual, expected):
    if actual =="" or expected =="":
        return actual==expected
    try:
        return math.isclose(float(actual),float(expected), rel_tol=1e-9, abs_tol=1e-9)
    except ValueError:
         return actual==expected

def main():
   try:
       actual=load(sys.argv[1])
       expected=load(sys.argv[2])
   except (OSError, IndexError) as error:
       print("SMOKE FAILED: CSV unreadable;",error,file=sys.stderr)
       return 1
   if len(actual) != len(expected):
       print("SMOKE FAILED: wrong amount of rows:", file=sys.stderr)
       return 1
   for got,want in zip(actual,expected):
       for field in ("row","status","result","error_code"):
            if not same(got.get(field), want.get(field)):
                print("SMOKE FAIL: row",want["row"],field, "got",repr(got.get(field))),"expected",repr(want[field], file=sys.stderr)
                return 1
   print("SMOKE OK: ", len(expected), "rows match")
   return 0

if __name__=="__main__":
    sys.exit(main())
