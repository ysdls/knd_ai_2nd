import csv
with open("data/worker_scores.csv", "r", encoding="utf-8") as f:
  rows = list(csv.DictReader(f))

high = [ r["이름"] for r in rows if int(r["점수"]) >= 70]

#print(high)
print(repr(rows[1]["점수"]), type(rows[1]["점수"]))