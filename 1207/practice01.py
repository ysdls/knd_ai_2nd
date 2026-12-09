#1
events = [
    ("09:00", "CAM01", "정상"), 
]
events.append(("09:15", "CAM02", "위험"))
events.append(("09:30", "CAM03", "위험"))
print(f"이벤트 {len(events)}건, 마지막 {events[-1][0]}")
#2
workers = {"W001": "김안전", "W002": "이작업", "W003": "최안전"}
print(f"W002 = {workers["W002"]}")
#3
CAM_POS = {"CAM01":(120, 80), "CAM02": (300, 150)}
print(f"CAM02 위치 x={CAM_POS["CAM02"][0]}, y={CAM_POS["CAM02"][1]}")
#4
active = {"CAM01", "CAM02"}
print(f"CAM03 켜짐? {"CAM03" in active}")
#5
danger = {}
for t, c, s in events:
    if s == "위험":
        danger[c] = danger.get(c, 0) + 1
print(f"카메라별 위험: {danger}")
#6
am = {"김안전", "이작업"}
pm = {"이작업", "박관리"}
print(f"종일 근무 : {am & pm}")