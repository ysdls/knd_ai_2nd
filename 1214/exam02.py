# ■ 문제  AI 탐지 신뢰도와 픽셀값의 자료형을 바꿔 보고, uint8이 255를 넘으면 어떻게 되는지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.array(..., dtype=np.uint8)
#   - 배열.astype(np.int64 / np.float64)
#   - 배열 * 숫자, 배열 + 숫자
#   - for문, f-string
#
# ■ 할 일
#   ① 신뢰도 [0.92, 0.78, 0.65, 0.41] → 100을 곱해 정수 퍼센트 배열로 (dtype 출력)
#   ② 퍼센트 배열을 다시 실수로 바꿔 100으로 나눈 값 출력
#   ③ 픽셀 [0, 100, 200, 250] 을 uint8로 만들고 dtype 출력
#   ④ 픽셀에 10을 더한 결과와 int64로 바꾼 뒤 10을 더한 결과를 나란히 출력
#   ⑤ 결과가 달라진 칸 번호를 for문으로 찾아 출력
#
# ■ 출력 예
#   퍼센트: [92 78 65 41] int64
#   다시 실수: [0.92 0.78 0.65 0.41]
#   픽셀: [  0 100 200 250] uint8
#   uint8 + 10: [ 10 110 210   4]
#   int64 + 10: [ 10 110 210 260]
#   3번 칸 : 250 + 10 → uint8 4 / int64 260
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np

# 주어진 데이터
conf = [0.92, 0.78, 0.65, 0.41]
pixels = [0, 100, 200, 250]

# 여기에 코드를 작성하세요
confidence = np.array([0, 0, 0, 0], dtype=np.uint8).astype(np.float64)  # 신뢰도를 담을 실수 배열을 따로 만든다.
for i in (0, 1, 2, 3):  # 주어진 신뢰도의 네 칸을 차례로 확인한다.
    confidence[i] = conf[i]  # 원본은 그대로 두고 새 배열에 신뢰도를 복사한다.
percent = (confidence * 100).astype(np.int64)  # 신뢰도에 100을 곱하고 정수로 바꾼다.
print(f"퍼센트: {percent} {percent.dtype}")  # 정수 퍼센트 배열과 자료형을 출력한다.
restored = percent.astype(np.float64) * 0.01  # 실수로 바꾸고 0.01을 곱해 100으로 나눈 값을 구한다.
print(f"다시 실수: {restored}")  # 원래 신뢰도 단위로 돌아온 값을 출력한다.
pixel_array = np.array(pixels, dtype=np.uint8)  # 원본 픽셀 목록으로 uint8 배열을 만든다.
print(f"픽셀: {pixel_array} {pixel_array.dtype}")  # 픽셀 배열과 자료형을 출력한다.
uint8_result = pixel_array + 10  # uint8 상태로 더하면 255를 넘는 값은 0부터 다시 돌아간다.
int64_result = pixel_array.astype(np.int64) + 10  # int64로 먼저 바꾸면 260도 그대로 저장할 수 있다.
print(f"uint8 + 10: {uint8_result}")  # uint8에서 10을 더한 결과를 출력한다.
print(f"int64 + 10: {int64_result}")  # int64에서 10을 더한 결과를 출력한다.
for i in (0, 1, 2, 3):  # 칸 번호를 0부터 차례로 살펴본다.
    if uint8_result[i] != int64_result[i]:  # 두 자료형의 계산 결과가 다른 칸을 찾는다.
        print(f"{i}번 칸 : {pixels[i]} + 10 → uint8 {uint8_result[i]} / int64 {int64_result[i]}")  # 다른 칸의 원래 값과 두 결과를 나란히 출력한다.
