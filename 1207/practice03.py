events = [("09:05", "CAM01", "정상", 25), ("09:15", "CAM03", "위험", 78),
          ("09:40", "CAM01", "PPE미착용", 60), ("10:20", "CAM01", "위험", 82),
          ("10:45", "CAM02", "정상", 30), ("11:10", "CAM03", "위험", 91)]

cam_count = {}     # 카메라 → 건수
hour_count = {}    # 시간대 → 건수
matrix = {}        # 카메라 → {유형: 건수}
top = {}           # 카메라 → 최고 점수

for t, c, status, score in events:
    cam_count[c] = cam_count.get(c, 0) + 1
    hour = t[:2] + "시"
    hour_count[hour] = hour_count.get(hour, 0) + 1
    if c not in matrix:
        #"CAM01"  in matrix
        matrix[c] = {}
        #matrix["CAM01"] = {}
    matrix[c][status] = matrix[c].get(status, 0) + 1
    if score > top.get(c, 0):
        #25 > 0 CAM01
        #60 > 78 CAM01
        #82 > 78 CAM01
        #30 > 0 CAM02
        top[c] = score

print(f"카메라별: {cam_count}")
print(f"시간대별: {hour_count}")
for c, s in matrix.items():
    print(f"{c}: {s}")
#print(matrix)
print("카메라별 최고 점수:", top)