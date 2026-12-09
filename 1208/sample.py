# #함수 구조
# def greet(name):
#     print(f"{name}님, 안전 점검을 시작합니다.")

# greet("홍길동")
# greet("김안전")

# def add(num1, num2):
#     #print(num1, num2)
#     result = num1 + num2
#     return result

# print(add(2, 5))
# print(add(12, 45))

# #매개변수와 인수
# def show_score(name, score):
#     #name, score 매개변수
#     print(f"{name}: {score}")

# show_score("김안전", 78) #김안전, 78 => 인수
# #show_score("박관리")

# #반환값과 return
# def get_grade(score):
#     if score >= 70:
#         return "위험"
#     return "정상"

# g = get_grade(85)
# print(g)
# print(get_grade(40))

# def no_return():
#     print("출력만 하는 함수")
# print(no_return())

# #리스트를 받는 함수
# def count_over(scores, limit):
#     count = 0
#     for s in scores:
#         if s >= limit:
#             count += 1
#     return count

# print(count_over([78,65,92,45], 70))

# #*args, **kwargs
# def greet_workers(*names):
#     #print(type(names), names)
#     for n in names:
#         print(f"{n}님 안전 점검 시작")

# greet_workers("김안전", "박관리", "최안전", "이작업")

# def configure(**options):
#     #print(type(options), options)
#     for key, value in options.items():
#         print(f" {key} : {value}")

# configure(threshold=80, sound=True, name="김안전", age=30, address="서울")

# # 다중 반환값
# def min_max(scores):
#     min_s = min(scores)
#     max_s = max(scores)
#     return min_s, max_s

# low, high = min_max([78,65,92,45])
# print(low, high)
# result = min_max([50, 60])
# print(result, type(result))

# #docstring 작성법
# def get_grade(score):
#     """
#     점수를 받아 위험 등급 문자열을 돌려준다.

#     Args:
#         score: 0~100위험 점수
#     Returns:
#         위험 / 주의 / 정상
#     """

#     if score >= 70:
#         return "위험"
#     elif score >= 50:
#         return "주의"
#     return "정상"

# print(get_grade(30))
# help(get_grade)

#람다 함수 미리보기
workers =[("김안전", 78), ("이작업", 92), ("박관리", 65)]

def by_score(w):
    return w[1]

print(sorted(workers, key=by_score))
print(sorted(workers, key=lambda a: a[1]))
print(sorted(workers, key=lambda x: x[1], reverse=True))
# x = ("김안전", 78)
# x = ("이작업", 92)
# x = ("박관리", 65)

# nums = [1, 2, 3, 4, 5]
# print(list(filter(lambda x : x % 2 == 0, nums)))