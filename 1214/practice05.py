import os
import numpy as np
import matplotlib.pyplot as plt

def save_gray(path, img):
    """흑백 배열을 0=검정, 255=흰색 기준으로 PNG 저장"""
    plt.imsave(path, img, cmap="gray", vmin=0, vmax=255)

# 화면 설계표 (세로 60 × 가로 80, uint8)
#   바닥        : seed 42, 95 이상 106 미만 난수
#   작업 통로    : 25~34행 전체 = 160
#   위험구역     : 40~57행, 50~77열 = 60
#   작업자 1    : 27~32행, 10~13열 = 240   (통로)
#   작업자 2    : 44~49행, 60~63열 = 240   (위험구역 안)

# 여기에 코드를 작성하세요

# 2-1. 화면 설계표 순서대로 칠하기 (바닥 → 통로 → 위험구역 → 작업자)
np.random.seed(42)                                               # 매번 같은 난수가 나오도록 seed 42 고정
frame = np.random.randint(95, 106, size=(60, 80), dtype=np.uint8)  # 바닥: 95 이상 106 미만 난수, 60x80
frame[25:35, :] = 160                                            # 작업 통로: 25~34행 전체를 160으로
frame[40:58, 50:78] = 60                                         # 위험구역: 40~57행, 50~77열을 60으로
frame[27:33, 10:14] = 240                                        # 작업자 1: 통로 위 27~32행, 10~13열 = 240
frame[44:50, 60:64] = 240                                        # 작업자 2: 위험구역 안 44~49행, 60~63열 = 240


# 2-2. 위험구역을 잘라 복사 → 가장 밝은 값이 230 이상이면 작업자 감지
THRESHOLD = 230                                                  # 작업자 감지 기준 밝기

def detect_worker(roi):
    """잘라낸 구역에서 가장 밝은 값이 기준 이상이면 True"""
    brightest = roi.max()                                        # 구역 안에서 가장 밝은 값
    print("위험구역 최대 밝기:", brightest, "/ 기준:", THRESHOLD)
    if brightest >= THRESHOLD:                                   # 기준 이상이면 작업자가 있다고 판단
        return True
    return False

danger_roi = frame[40:58, 50:78].copy()                          # 위험구역만 잘라 '복사' (원본과 분리)
if detect_worker(danger_roi):
    print("[경고] 위험구역에서 작업자 감지!")
else:
    print("[정상] 위험구역에 작업자 없음")


# 2-3. 표시용 사본에 위험구역 테두리(255) 그리기
marked = frame.copy()                                            # 원본을 지키기 위해 표시용 사본을 만든다
marked[40, 50:78] = 255                                          # 위쪽 테두리 (40행)
marked[57, 50:78] = 255                                          # 아래쪽 테두리 (57행)
marked[40:58, 50] = 255                                          # 왼쪽 테두리 (50열)
marked[40:58, 77] = 255                                          # 오른쪽 테두리 (77열)


# 2-4. 이미지 저장 (frame.png, frame_marked.png, danger_roi.png)
out_dir = "output"                                               # 저장할 폴더 이름
os.makedirs(out_dir, exist_ok=True)                              # 폴더가 없으면 만들고, 있으면 그냥 넘어간다
save_gray(os.path.join(out_dir, "frame.png"), frame)             # 원본 화면
save_gray(os.path.join(out_dir, "frame_marked.png"), marked)     # 테두리 표시된 화면
save_gray(os.path.join(out_dir, "danger_roi.png"), danger_roi)   # 잘라낸 위험구역
print("저장 완료:", os.path.join(out_dir, "frame.png"), os.path.join(out_dir, "frame_marked.png"), os.path.join(out_dir, "danger_roi.png"))


# 2-5. 운영 메모
print("[운영 메모] 기준 230은 바닥(95~105)·통로(160)·위험구역(60)보다 충분히 높고 작업자(240)만 넘는 값이라 정했지만, 조명 반사나 밝은 장비·흰 물체도 작업자로 잘못 볼 수 있다.")
