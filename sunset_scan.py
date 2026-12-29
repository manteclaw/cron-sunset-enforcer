#!/usr/bin/env python3
"""Scan a scheduled-jobs manifest for missing/expired/expiring sunsets."""
import argparse, json, sys
from datetime import date, timedelta
try:
 import yaml
except ImportError:
 yaml=None

def load(path):
 text=open(path).read()
 if path.endswith((".yaml",".yml")):
  if yaml is None: raise SystemExit("PyYAML required for YAML manifests")
  data=yaml.safe_load(text)
 else: data=json.loads(text)
 jobs=data.get("jobs",data) if isinstance(data,dict) else data
 if not isinstance(jobs,list): raise ValueError("manifest must be a list or {jobs:[...]}")
 return jobs

def scan(jobs,today=None,warn_days=14):
 today=today or date.today(); out=[]
 for j in jobs:
  name=j.get("name","<unnamed>"); raw=j.get("sunset") or j.get("review_date")
  if not raw: out.append({"name":name,"status":"missing","sunset":None}); continue
  d=date.fromisoformat(str(raw)[:10]); delta=(d-today).days
  status="expired" if delta<0 else "expiring" if delta<=warn_days else "ok"
  out.append({"name":name,"status":status,"sunset":d.isoformat(),"days":delta,"owner":j.get("owner"),"cadence":j.get("cadence")})
 return out

def main(argv=None):
 a=argparse.ArgumentParser(description=__doc__); a.add_argument("manifest"); a.add_argument("--warn-days",type=int,default=14); a.add_argument("--json",action="store_true"); a.add_argument("--today")
 x=a.parse_args(argv); rows=scan(load(x.manifest),date.fromisoformat(x.today) if x.today else None,x.warn_days)
 if x.json: print(json.dumps(rows,indent=2))
 else:
  for r in rows: print(f"{r['status'].upper():9} {r['name']} sunset={r['sunset']}")
 return 1 if any(r["status"] in ("expired","missing") for r in rows) else 0
if __name__=="__main__": sys.exit(main())
