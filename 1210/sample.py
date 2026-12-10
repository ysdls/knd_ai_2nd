# #json.dump, json.load
# import json, os
# os.makedirs("events", exist_ok=True)
# event = {"발생시각": "09:05",
#         "위치": "A구역",
#         "유형": "헬멧미착용",
#         "신뢰도": 0.92,
#         "확인": True,
#         "담당자": None}

# with open("events/one.json", "w", encoding="utf-8") as f:
#     json.dump(event, f, ensure_ascii=False, indent=2)

# with open("events/one.json", "r", encoding="utf-8") as f:
#     loaded = json.load(f)

# print(type(loaded))
# print(loaded)


# #json.dumps, json.loads
# import json
# event = {"위치": "A구역", "유형": "헬멧미착용", "대상": ["W002", "W005"]}

# text = json.dumps(event, ensure_ascii=False)
# print(type(text), text)

# back = json.loads(text)
# print(type(back), back["대상"][0])

# #중첩데이터 따라가기
# import json
# with open("data/config.json", "r", encoding="utf-8") as f:
#     config = json.load(f)

# zones = config["zones"]
# a = zones["A구역"]
# print(a["name"], a["cameras"][0])

# for zone, info in zones.items():
#      print(zone, info["risk"], len(info["cameras"]))

# #로그 한줄 자르기
# line = "2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91\n"
# line = line.strip()
# parts = line.split(" ")
# print(parts)
# print("W001,A구역,IN,Y,N".split(','))

# # 관심있는 줄만 고르기
# with open("data/control_log.txt", "r", encoding="utf-8") as f:
#     lines = f.readlines()
# print("전체", len(lines), "줄")

# warn = [l.strip() for l in lines if " WARN " in l]
# print("WARN", len(warn), "줄 / 첫 줄: ", warn[0])

# logs = [l for l in lines if l.startswith("2026")]
# print(f"주석, 빈 줄 뺀 {len(logs)}줄")

# # 깨진줄 대비
# lines = ["2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91",
#         "",
#         "2026-12-03 09:5",
#         "2026-12-03 09:20:44 WARN B구역 지게차근접 N/A",
#         "2026-12-03 09:33:05 WARN C구역 조끼미착용 0.72"]

# events, skipped = [], 0
# for line in lines:
#     line = line.strip()
#     if not line:
#         continue
#     try:
#         p = line.split(" ")
#         events.append({"시각":p[1], "구역":p[3], "신뢰도": float(p[5])})
#     except (IndexError, ValueError):
#         skipped += 1
# print(f"처리 : {len(events)}건 / 건너뜀 {skipped}줄")

# 글자 시각을 시간으로
from datetime import datetime
FMT = "%Y-%m-%d %H:%M:%S"
times = ["2026-12-30 09:05:12", "2026-12-03 09:20:44", 
        "2026-12-03 11:02:30"]
dts = [datetime.strptime(t, FMT) for t in times]

start = datetime(2026, 12, 3, 9, 0)
end = datetime(2026, 12, 3, 10, 0)

for d in dts:
    if start <= d < end:
        print("09시대", d.strftime("%H:%M:%s"))