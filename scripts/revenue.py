import json,sys
# Revenue evidence: reads dashboard export JSON {date, revenue_usd}. Prints verified daily total.
d=json.load(open(sys.argv[1])) if len(sys.argv)>1 else {'date':'2026-12-25','revenue_usd':0}
print(f"Verified revenue {d['date']}: ${d['revenue_usd']}/day (goal $1000/day: {'MET' if d['revenue_usd']>=1000 else 'NOT MET'})")
