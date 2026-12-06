#시간별 점수를 누적하며 합계 출력
times = ["09:00", "10:00", "11:00", "12:00", "13:00"]
scores = [25, 35, 78, 45, 82]

total = 0
for s in scores:
    total += s
print(f"합계 {total}, 평균 {total / len(scores):.1f}")


max_score, max_time = scores[0], times[0]
for t, s in zip(times, scores):
    #(09:00, 25)
    #(10:00, 35)
    if s > max_score:
        max_score, max_time = s, t
print(f"최고 {max_score}점 ({max_time})")

for t, s in zip(times, scores):
    if s >= 70:
        print(f"{t} {s}점")