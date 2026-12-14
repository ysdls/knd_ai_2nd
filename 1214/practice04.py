import numpy as np
import matplotlib.pyplot as plt

# 여기에 코드를 작성하세요

# 2-1. 세로40 x 가로40, 모두 0인 uint8 캔버스
canvas = np.zeros((40, 40), dtype=np.uint8)      # 40x40 크기, 모든 칸이 0(검정)인 캔버스를 만든다

# 2-2. 바깥 테두리 두께 3칸을 255로 (위, 아래, 왼쪽, 오른쪽)
canvas[0:3, :] = np.full((3, 40), 255)           # 위쪽 3줄 전체를 255(흰색)로 채운다
canvas[37:40, :] = np.full((3, 40), 255)         # 아래쪽 3줄 전체를 255로 채운다
canvas[:, 0:3] = np.full((40, 3), 255)           # 왼쪽 3칸 세로줄 전체를 255로 채운다
canvas[:, 37:40] = np.full((40, 3), 255)         # 오른쪽 3칸 세로줄 전체를 255로 채운다

# 2-3. for문으로 대각선 두 개를 두께 2칸으로 255
for i in range(40):                              # 0번 행부터 39번 행까지 한 줄씩 내려간다
    canvas[i:i+2, i:i+1] = 255                   # 왼위→오른아래: (i, i)칸과 바로 아래 칸, 2칸을 흰색으로
    canvas[i:i+2, 39-i:40-i] = 255               # 오른위→왼아래: (i, 39-i)칸과 바로 아래 칸, 2칸을 흰색으로

# 2-4. 원본 / 좌우 반전 / 한 칸씩 건너뛴 축소본의 shape와 흰 칸 개수
flipped = canvas[:, ::-1]                        # 모든 행은 그대로, 열 순서만 거꾸로 → 좌우 반전
small = canvas[::2, ::2]                         # 행과 열을 한 칸씩 건너뛰며 골라 → 절반 크기 축소본
print("원본     :", canvas.shape, "흰 칸", (canvas == 255).sum())     # 원본 크기와 255인 칸 수
print("좌우 반전:", flipped.shape, "흰 칸", (flipped == 255).sum())   # 반전본 크기와 255인 칸 수
print("축소본   :", small.shape, "흰 칸", (small == 255).sum())       # 축소본 크기와 255인 칸 수

# 2-5. 이미지 파일로 저장
plt.imsave("sign.png", canvas, cmap="gray")       # 원본 캔버스를 흑백 이미지 sign.png로 저장한다
plt.imsave("sign_small.png", small, cmap="gray")  # 축소본을 흑백 이미지 sign_small.png로 저장한다
