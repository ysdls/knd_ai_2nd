import numpy as np

# 주어진 데이터
names = ["김민준", "이서연", "박민수", "최지우", "정하늘"]
items = ["보호구", "작업절차", "위험인지", "비상대응"]
scores = np.array([[90, 85, 78, 88],
                   [72, 95, 80, 66],
                   [55, 70, 82, 75],
                   [88, 58, 91, 84],
                   [95, 92, 89, 97]])

# 여기에 코드를 작성하세요

# 2-1. 표 크기, 박민수의 4항목 점수와 평균
print("표 크기:", scores.shape) 
park = scores[2, :]
print("박민수 점수:", park)
print("박민수 평균:", park.mean())
print()

# 2-2. '보호구' 항목 전원 점수와 가장 낮은 사람
protect = scores[:, 0]
print("보호구 점수:", protect)
print("보호구 최저:", names[protect.argmin()], protect.min())
print()

# 2-3. for문으로 사람별 평균 -> 배열, 가장 높은 사람 / 낮은 사람
avg_list = []
for i in range(scores.shape[0]):
    avg_list.append(scores[i, :].mean())
avgs = np.array(avg_list)
print("사람별 평균:", avgs)
print("평균 최고:", names[avgs.argmax()], avgs[avgs.argmax()])
print("평균 최저:", names[avgs.argmin()], avgs.min())
print()

# 2-4. 어느 항목이든 60점 미만이 있으면 재교육 대상 (min 사용)
retrain = []
count = 0
for i in range(scores.shape[0]):
    if scores[i, :].min() < 60:
        retrain.append(names[i])
        count = count + 1
        print("재교육 대상:", names[i], "(최저점", scores[i, :].min(), ")")
print()

# 2-5. [관리자보고] 재교육 대상 명단과 인원 한 줄
print("[관리자보고] 재교육 대상:", retrain, "/ 인원:", count, "명")
