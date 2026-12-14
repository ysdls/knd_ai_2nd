# ■ 문제  안전 현장 데이터 4종을 NumPy 배열로 만들고, 함수 하나로 shape·ndim·size·dtype을 한 줄씩 출력한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.array(리스트, dtype=...)
#   - 배열.shape / .ndim / .size / .dtype
#   - def 함수, f-string
#
# ■ 할 일
#   ① describe(arr, name) 함수 : '이름: shape=… ndim=… size=… dtype=…' 한 줄 출력
#   ② 작업자 5명 점수 [78, 92, 65, 85, 70] → 1차원 배열
#   ③ 3구역 × 월~금 위반 건수 → 2차원 배열 (데이터 참고)
#   ④ 5×5 흑백 '+' 표지 : 가운데 행·열은 255, 나머지 0, dtype은 uint8
#   ⑤ 네 배열을 describe로 출력하고, 2차원 표의 행 수·열 수를 따로 출력
#
# ■ 출력 예
#   점수: shape=(5,) ndim=1 size=5 dtype=int64
#   구역×요일: shape=(3, 5) ndim=2 size=15 dtype=int64
#   표지: shape=(5, 5) ndim=2 size=25 dtype=uint8
#   섞인 값: shape=(3,) ndim=1 size=3 dtype=float64
#   행 수: 3 열 수: 5
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np

# 주어진 데이터
scores = [78, 92, 65, 85, 70]
zone_week = [[3, 1, 4, 2, 0],
             [2, 2, 1, 5, 3],
             [0, 1, 0, 1, 2]]
mixed = [1, 2.5, 3]

# 여기에 코드를 작성하세요

def describe(arr, name):
    print(f"{name}: shape={arr.shape} ndim={arr.ndim} size={arr.size} dtype={arr.dtype}")


score_arr = np.array(scores)
zone_arr = np.array(zone_week)
sign_arr = np.array([[0, 0, 255, 0, 0],
                     [0, 0, 255, 0, 0],
                     [255, 255, 255, 255, 255],
                     [0, 0, 255, 0, 0],
                     [0, 0, 255, 0, 0]], dtype=np.uint8)
mixed_arr = np.array(mixed)

describe(score_arr, "점수")
describe(zone_arr, "구역×요일")
describe(sign_arr, "표지")
describe(mixed_arr, "섞인 값")
print(f"행 수: {zone_arr.shape[0]} 열 수: {zone_arr.shape[1]}")
