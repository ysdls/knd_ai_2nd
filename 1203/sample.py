# #for문
# workers = ["김안전", "이작업", "박관리"]

# for aaa in workers:
#     print(f"{aaa} 작업자 점검중...")

# for bbb in "CAM01":
#     print(bbb)

# #range()
# print(list(range(7)))
# print(list(range(2, 9)))
# print(list(range(3, 30, 3)))

# for hour in range(7):
#     print(f"{hour} 점검")

# #while
# count = 0
# while count < 5:
#     print(f"카운트: {count}") 
#     count += 1

# score = -1
# while score < 0 or score > 100:
#     score = int(input("점수 : "))

# print(f"입력: {score}")

# #while True
# while True:
#     answer = input("계속? (q로 종료): ").strip()
#     if answer == "q":
#         print("종료")
#         break
#     print(f"입력값: {answer}")

# #break, continue
# for n in range(1, 8):
#     if n > 4:
#         break
#     print(n)

# for n in range(1, 6):
#     if n % 2 == 0: #짝수
#         continue
#     print(n)


# # 중첩 반복문
# cameras = ["CAM01", "CAM02", "CAM03"]
# workers = ["김안전", "이작업"]

# for cam in cameras:
#     for worker in workers:
#         print(f"{cam} => {worker}")


# # 구구단
# for dan in range(2, 10): # (2~9) 단
#     for i in range(1, 10): #(1~9)
#         print(f"{dan} * {i} = {dan * i}")


# # 반복분과 조건문
# scores = [78, 65, 92, 45, 70]
# total = 0   # 총 합계
# count = 0   # 70이상되는 값의 개수

# for s in scores:
#     total += s
#     if s >= 70:
#         count += 1

# print(f"합계 {total}, 70점 이상은 {count}개")
# print(f"평균 {total / len(scores):.1f}")

# # enumrate함수
# workers = ["김안전", "이작업", "박관리"]

# for i, name in enumerate(workers):
#     print(f"{i}: {name}")
# #(0, 김안전)
# #(1, 이작업)
# #(2, 박관리)

# for i, name in enumerate(workers, start=1):
#     print(f"{i}: {name}")

# for i in range(len(workers)): # 0~2
#     print(f"{i}: {workers[i]}")

# zip 함수
workers = ["김안전", "이작업", "박관리"]
scores = [78, 65, 92]

for name, score in zip(workers, scores):
    print(f"{name}: {score}")

for i in range(len(workers)):
    print(f"{workers[i]}: {scores[i]}")

for i, (name, sc) in enumerate(zip(workers, scores)):
    print(f"{i}. {name}: {sc}")