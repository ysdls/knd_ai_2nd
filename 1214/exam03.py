# ■ 문제  생성 함수로 이미지 크기의 배열 4장을 만들고, 그림으로 확인한 뒤 PNG 파일로 저장한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.zeros / np.full / np.arange / reshape / astype
#   - np.random.seed, np.random.randint
#   - plt.imshow, plt.show, plt.imsave
#   - for문, 리스트
#
# ■ 할 일
#   ① 검은 캔버스 : 세로 60 × 가로 80, uint8
#   ② 회색 캔버스 : 같은 크기, 모두 128
#   ③ 밝기 계단 : 0부터 32씩 8단계 → 2행 4열, uint8
#   ④ 가짜 CCTV 바닥 : seed 42, 80 이상 121 미만 정수, 세로 60 × 가로 80
#   ⑤ 네 배열의 이름·shape·dtype·최소·최대 출력
#   ⑥ 네 배열을 canvas_검정.png 같은 이름으로 저장 (0 = 검정, 255 = 흰색 고정)
#
# ■ 출력 예
#   검정 (60, 80) uint8 0 0
#   회색 (60, 80) uint8 128 128
#   계단 (2, 4) uint8 0 224
#   CCTV (60, 80) uint8 80 120
#   [[  0  32  64  96]
#    [128 160 192 224]]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import matplotlib.pyplot as plt

# 여기에 코드를 작성하세요

# ① 검은 캔버스: 세로 60, 가로 80 크기를 0으로 채우고 이미지용 정수형(uint8)으로 만든다
black = np.zeros((60, 80), dtype=np.uint8)

# ② 회색 캔버스: 같은 크기를 전부 128(중간 밝기)로 채운다
gray = np.full((60, 80), 128, dtype=np.uint8)

# ③ 밝기 계단: 0부터 32씩 8개(0~224)를 만들고 2행 4열로 바꾼 뒤 uint8로 변환한다
steps = np.arange(0, 256, 32).reshape(2, 4).astype(np.uint8)

# ④ 가짜 CCTV 바닥: 매번 같은 난수가 나오도록 seed를 42로 고정한다
np.random.seed(42)
# 80 이상 121 미만(80~120) 정수를 60×80 크기로 뽑고 uint8로 바꾼다
cctv = np.random.randint(80, 121, size=(60, 80)).astype(np.uint8)

# 이름과 배열을 짝지어 리스트에 담아 두면 for문 하나로 출력·표시·저장을 반복할 수 있다
images = [("검정", black), ("회색", gray), ("계단", steps), ("CCTV", cctv)]

# ⑤ 각 배열의 이름, 크기(shape), 자료형(dtype), 최솟값, 최댓값을 한 줄씩 출력한다
for name, arr in images:
    print(name, arr.shape, arr.dtype, arr.min(), arr.max())

# 계단 배열은 값 자체를 눈으로 확인하기 위해 통째로 출력한다
print(steps)

# 그림으로 확인: 배열마다 창을 하나씩 띄운다
for name, arr in images:
    # vmin=0, vmax=255로 고정해야 회색(128)이 진짜 중간 회색으로 보인다
    plt.imshow(arr, cmap="gray", vmin=0, vmax=255)
    # 화면에 그림을 띄운다 (창을 닫으면 다음 그림으로 넘어간다)
    plt.show()

# ⑥ 배열마다 canvas_이름.png 파일로 저장한다
for name, arr in images:
    # 0은 검정, 255는 흰색이 되도록 밝기 범위를 고정해서 저장한다
    plt.imsave("canvas_" + name + ".png", arr, cmap="gray", vmin=0, vmax=255)