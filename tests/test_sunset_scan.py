import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from datetime import date
from sunset_scan import scan
def test_statuses():
 rows=scan([{"name":"a","sunset":"2026-01-01"},{"name":"b","sunset":"2026-01-20"},{"name":"c"},{"name":"d","sunset":"2027-01-01"}],today=date(2026,1,10),warn_days=14)
 assert [r["status"] for r in rows]==["expired","expiring","missing","ok"]
def test_renewed():
 assert scan([{"name":"a","sunset":"2027-06-01"}],today=date(2026,1,10))[0]["status"]=="ok"

if __name__=="__main__":
 test_statuses(); test_renewed(); print("2 passed")
