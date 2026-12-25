import json
DAYS=[('Day 1','Checklist delivered'),('Day 3','Certifications'),('Day 5','Resume translation'),('Day 7','90-Day Planner preview'),('Day 10','Affiliate offers')]
print(json.dumps({'sequence':DAYS,'cost':'0','spend':'none'}, indent=1))
