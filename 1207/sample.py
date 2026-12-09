#딕셔너리 기초
# worker = { "name": "김안전", "score": 78, "grade": "B" }
# print(worker["name"])

# d = { (0, 0): "원점"}
# print(d[(0,0)])

# #딕셔너리 추가 삭제
# worker = {"name": "김안전", "score": 78}
# worker["team"] = "안전팀"
# worker["score"] = 85
# print(worker)

# worker.update({"grade":'A', "score": 90})
# print(worker)

# del worker["grade"]
# print(worker)

# team = worker.pop("team")
# print(team, worker)

# token = worker.pop("token", None)
# print(token)

# #in연사자와 get메서드
# worker = {"name": "김안전", "score": 78}

# print("name" in worker)
# print("age" in worker)
# print(78 in worker.values())

# print(worker.get("age", 0))
# print(worker.get("name", "최안전"))

# counts = {} #빈 딕셔너리 생성
# for cam in ["CAM01", "CAM03", "CAM01"]:
#     counts[cam] = counts.get(cam, 0) + 1

#     #1 counts = {"CAM01":1}
#     #2 connts = {"CAM01":1, "CAM03": 1}
#     #3 connts = {"CAM01":2, "CAM03": 1}
# print(counts)

# #keys, valuse, items
# scores = {"김안전":78, "이작업":92, "박관리": 65}
# print(list(scores.keys()))
# print(list(scores.values()))
# print(list(scores.items()))

# print(sum(scores.values()))
# print(max(scores.values()))

# #딕셔너리 반복문
# scores = {"김안전": 78, "이작업": 92, "박관리": 65}

# for name in scores:
#     print(name)

# for s in scores.values():
#     print(s)

# for name, score in scores.items():
#     print(f"{name}: {score}점")

# # 딕셔너리 리스트
# events = [
#     {"time": "09:05", "zone": "A구역", "type":"정상"},
#     {"time": "09:15", "zone": "B구역", "type":"위험구역침범"},
#     {"time": "09:30", "zone": "A구역", "type":"PPE미착용"}
# ]
# print(events[1]["zone"])
# for e in events:
#     print(e["time"], e["zone"])

# events.append({"time": "09:45", "zone": "C구역", "type":"정상"})
# print(events)

# #중첩 딕셔너리
# workers = {
#     "W001": {"name": "김안전", "score": 78},
#     "W002": {"name": "이작업", "score": 92}
# }
# print(workers["W001"]["name"])
# workers["W001"]["name"] = "최안전"
# print(workers)

# #딕셔너리 컴프리핸션
# name = ["김안전", "이작업"]
# scores = [78,85]

# result = {n : s for n, s in zip(name, scores)}
# print(result)

# boosted = {n : s + 5 for n,s in result.items()}
# print(boosted)

# high = {n : s for n,s in result.items() if s >= 80}
# print(high)

# flipped = {s : n for n,s in result.items()}
# print(flipped)

# 집합 메서드 Set()
cams = {"CAM01", "CAM02", "CAM01"}
print(cams)
empty = set()
print(empty)
cams.add("CAM04")
print(cams)

morning = {"김안전", "이작업", "박관리"}
afternoon = {"박관리", "정안전", "최작업"}

print(morning | afternoon) #합집합
print(morning & afternoon) #교집합
print(morning - afternoon) #차집합