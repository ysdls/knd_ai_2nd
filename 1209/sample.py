# math 모듈
# import math

# print(math.sqrt(16))
# print(math.pi)
# print(math.ceil(2.1)) #올림
# print(math.floor(2.9)) #내림
# print(round(2.5)) #반올림 .5일때는 가장 가까운 짝수로 간다.

# worker = (300, 400)
# machine = (0, 0)
# dx = worker[0] - machine[0]
# dy = worker[1] - machine[1]
# print(math.sqrt(dx ** 2 + dy ** 2))


# #random 모듈
# import random

# #random.seed(42) #같은 seed값을 주면 매번 똑같은 순서의 '랜덤'한 숫자
# print(random.randint(1, 100))
# print(random.random())
# print(random.choice(["A구역", "B구역", "C구역"]))
# print(random.sample(["CAM01", "CAM02", "CAM03", "CAM04"], 2))
# print(round(random.uniform(0.5, 1.0), 5))

# #datetime모듈
# from datetime import datetime, timedelta

# now = datetime.now()
# print(now, now.year, now.month, now.hour)

# start = datetime(2026, 12, 10, 3)
# print(start.strftime("%Y/%m/%d"))
# print(start + timedelta(hours=10))

# #strftime: datetime을 문자열로
# #strptime: 문자열을 시간으로

# t = datetime.strptime("2026-12-08 10:35", "%Y-%m-%d %H:%M")
# print(t)
# diff = t - start
# print(diff)

# #os 모듈
# import os

# print(os.getcwd())
# path = os.path.join("events", "today.csv")
# print(path)
# os.makedirs("events", exist_ok=True)
# print(os.path.exists("events"))
# print(os.path.exists("events/none.csv"))
# print(os.path.basename(path))
# print(os.path.splitext("snap_001.jpg"))
# print(os.path.dirname(path))

# 연습문제5
# import safety_utils

# print(safety_utils.THREHOLD)
# print(safety_utils.get_grade(75))

# from safety_utils import get_grade
# print(get_grade(30))

# #try/except
# text = 'abc'
# try:
#     score = int(text)
#     print("점수", score)
# except ValueError:
#     print("숫자가 아닙니다.")

# try:
#     avg =100 /0
# except ZeroDivisionError:
#     avg = 0
# else:
#     print('나눗셈 성공')
# finally:
#     print(avg)

# #with open
# import os
# os.makedirs("notes", exist_ok=True)

# with open("notes/check.txt", "w", encoding='utf-8') as f:
#     # write() 파일에 다가 글을 쓰는방법
#     # 주의사항
#     # 1. 줄바꿈이 되지않으므로 \n을 넣어줘야함
#     # 2. 문자열만가능
#     f.write("09:00 A구역 통로 확보\n")
#     f.write("09:30 B구역 누유 발견\n")

# with open("notes/check.txt", "a", encoding='utf-8') as f:
#     f.write("10:00 C구역 이상 없음\n")

# with open("notes/check.txt", "r", encoding='utf-8') as f:
#     #read() 모든 문자열이 한줄로 출력
#     #lines = f.read() 
#     lines = f.readlines()
# #print(lines)
# for line in lines:
#     print(line.strip())

# #파일 오류 대비
# try:  
#     with open("events/없는파일.csv", "r", encoding='utf-8') as f:
#         lines = f.readlines()
# except FileNotFoundError:
#     print("기록된 파일이 없습니다.")
#     lines = []
# print(len(lines), "건")

# with open("memo.txt", "w", encoding="utf-8") as f:
#     f.write("A구역 헬멧 미착용\n")

# try:
#     with open("memo.txt", "r", encoding="ascii") as f:
#         f.read()
# except UnicodeDecodeError:
#     print("인코딩이 맞지 않습니다")

# #csv
# import csv, os
# os.makedirs("events", exist_ok=True)

# rows = [
#     ["시각", "구역", "유형", "심각도"],
#     ["14:23", "A구역", "헬멧미착용", "상"],
#     ["14:25", "B구역", "위험구역침범", "중"]
# ]
# with open("events/today.csv", "w", encoding="utf-8", newline="") as f:
#     writer = csv.writer(f) #writer() 쓰기모드
#     writer.writerows(rows) #writerows() 여러줄을 한번에, writerow() 한줄만

# with open("events/today.csv", "r", encoding="utf-8") as f:
#     reader = csv.reader(f) # 한줄씩 쉼표로 잘라주는 리스트
#     header = next(reader) #next() 다음줄을 꺼내는 함수
#     for row in reader:
#         print(row[1], row[2])

#DictWriter와 DictReader
import csv, os
os.makedirs("events", exist_ok=True)
fields = ["시각", "구역", "유형", "심각도"]
events = [
    {"시각": "14:23", "구역": "A구역", "유형": "헬멧미착용", "심각도": "상"},
    {"시각": "14:25", "구역": "B구역", "유형": "위험구역침범", "심각도": "중"},
]

with open("events/today.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader() #writeheader는 fieldnames에 첫줄을 헤더로 사용
    writer.writerows(events)

with open("events/today.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    #DictReader 첫줄을 자동으로 키이름으로 사용하고 둘째줄부터 딕셔너리로 줌
    #next()를 쓸 필요가 없음
    for row in reader:
        print(row)
        print(row["구역"], row["유형"])