import numpy as np

# 주어진 데이터
zones = ["A구역", "B구역", "C구역", "D구역"]
days = ["월", "화", "수", "목", "금", "토", "일"]
week = np.array([[3, 1, 4, 2, 0, 1, 0],     # A구역
                 [2, 2, 1, 5, 3, 0, 0],     # B구역
                 [0, 1, 0, 1, 2, 4, 3],     # C구역
                 [1, 0, 2, 1, 1, 0, 1]])    # D구역

# 여기에 코드를 작성하세요
print(f"표 크기: {week.shape}, 주간 합계: {week.sum()}")
b = zones.index("B구역")
print(f"B구역 한주: {week[b]}, 합 : {week[b].sum()}")
wen = week[:, days.index("수")]
print(f"수요일 전 구역: {wen}")

weekday = week[:, :5] 
weekend = week[:, 5:]
print(f"주중 크기: {weekday.shape}, 주중 합: {weekday.sum()}, 주말 합: {weekend.sum()}")

totals = []
for i in range(len(zones)):
  totals.append(week[i].sum())
totals = np.array(totals)
top = totals.argmax()
print(top)
print(f"구역별 합계: {totals} -> 최다: {zones[top]}")

c = zones.index("C구역")
print(f"C구역 주말 {weekend[c].sum()}건 / 주중 {weekday[c].sum()}건")
print("[관리자보고]")
print(f"   이번 주 최다 구역 {zones[top]}({totals[top]}건)입니다.")