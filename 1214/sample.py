# import numpy as np
# import matplotlib.pyplot as plt #matplotlib안에 pyplot을 사용한다

# img = np.array([[0, 0, 0, 0, 0],
#                 [0, 255, 255, 255, 0],
#                 [0, 255, 128, 255, 0],
#                 [0, 255, 255, 255, 0],
#                 [0, 0, 0, 0, 0]], dtype=np.uint8)

# print(img)
# print("크기:", img.shape) #튜플형태로 반환

# plt.imshow(img, cmap="gray", vmin=0, vmax=255)
# plt.show()

# # 반복문 vs 한번에 계산
# import time #2026-12-04 10:10:10=>datetime형식, time형식=>174551520000초
# import numpy as np

# values = list(range(1000000))

# start = time.time() #1970년 1월1일 부터 현재까지 초를 나타냄 => 1751551512000.1212초
# doubled = [ v * 2 for v in values] #리스트: 하나씩 반복
# t_list = time.time() - start

# arr = np.array(values)
# start = time.time()
# doubled_np = arr * 2
# t_np = time.time() - start

# print(f"리스트 {t_list:.4f}초 / Numpy {t_np:.4f}초 -> 약 {t_list / t_np:.0f}배")
# print(doubled[:3], doubled_np[:3])
# print([1,2]*2, np.array([1,2])*2)

# # np.array 로 배열만들기
# import numpy as np

# scores = [78, 92, 65, 85]
# arr = np.array(scores)
# print(scores)
# print(arr)
# print(type(arr))

# mixed = np.array([1, 2.5, 3])
# print(mixed)  #정수와 실수가 있으면 실수로 통일
# print(np.array([1, "1"])) #숫자와 문자가 있으면 문자로 통일

# # 배열의 4대 속성
# import numpy as np

# zone_week = np.array([[3, 1, 4, 2, 0],
#                       [2, 2, 1, 5, 3],
#                       [0, 1, 0, 1, 2]])
# print(zone_week.shape)
# print(zone_week.ndim)
# print(zone_week.size)
# print(zone_week.dtype)

# print(np.array([5, 3, 8]).shape)

# # dtype 지정과 astype, uint8
# import numpy as np

# print(np.array([1, 2,3]).dtype) 
# print(np.array([1.5, 2.0]).dtype)
# print(np.array([True, False]).dtype)

# pixel = np.array([0, 128, 255], dtype=np.uint8)
# print(pixel, pixel.dtype)

# conf = np.array([0.92, 0.78, 0.65])
# print((conf * 100).astype(np.int64))

# over = np.array([250], dtype=np.uint8)
# print(over + 10) #0 ~ 255

# # zeros, ones, full
# import numpy as np

# black = np.zeros((3, 4), dtype=np.uint8)
# ones = np.ones((2,3), dtype=np.uint8)
# gray = np.full((3,4), 128, dtype=np.uint8)
# print(black)
# print(ones)
# print(gray)

# #arange, linspace, reshape
# import numpy as np

# print(np.arange(5))
# print(np.arange(0, 24, 6))
# print(np.linspace(0, 1, 5)) #0과 1사이를 5개로 균등하게

# hours = np.arange(12)
# print(hours.reshape(3, 4))
# print(hours.reshape(6, 2))
# print(hours.reshape(4, -1))

# # 난수로 가짜 cctv 화면
# import numpy as np

# noise = np.random.randint(0, 256, size=(3,5), dtype=np.uint8)
# print(noise)

# # 배열을 그림으로 보고 저장
# import numpy as np
# import matplotlib.pyplot as plt

# steps = np.arange(0, 256, 16).reshape(4, 4).astype(np.uint8)
# print(steps)

# plt.imshow(steps, cmap="gray", vmin=0, vmax=255)
# plt.title("steps")
# plt.show()

# plt.imsave("steps.png", steps, cmap="gray", vmin=0, vmax=255)
# print("저장완료")

# # view와 copy
# import numpy as np

# hourly = np.array([0,0,0,0,0,1,2,6,9,5,3,2,1,4,5,3,2,1,1,0,0,0,0,0])
# morning = hourly[8:12]
# morning[0] = 99 #원본이 수정
# print(hourly[8])
# hourly[8] = 9
# print(hourly[8])
# safe = hourly[8:12].copy()
# safe[0] = 99
# print(hourly[8], safe[0])

# #2차원 인덱싱(행,열)
# import numpy as np

# zone_week = np.array([[3, 1, 4, 2, 0],
#                       [2, 2, 1, 5, 3],
#                       [0, 1, 0, 1, 2]])
# print(zone_week[1, 3])
# print(zone_week[1][3])
# print(zone_week[-1, -1])
# print(zone_week[0])
# print(zone_week[:,4])
# zone_week[2,0] = 1
# print(zone_week[2])

# 2차원 슬라이싱 = 자르기,칠하기
from matplotlib import cm
import numpy as np
import matplotlib.pyplot as plt

frame = np.full((8, 10), 100, dtype=np.uint8) #회색
frame[2:5, 3:7] = 255 #흰색
print(frame)
roi = frame[1:6, 2:8]
print(roi.shape)
print(roi)

plt.imshow(roi, cmap="gray", vmin=0, vmax=255)
plt.show()