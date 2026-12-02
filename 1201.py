# 안전 점수 계산기 - 사칙연산

# STEP 1. 항목별 점수 변수 만들기
ppe_score = 30          # 보호구(PPE) 착용
training_score = 25     # 안전 교육 이수
accident_score = 20     # 사고 이력
compliance_score = 15   # 규정 준수
bonus_score = 10        # 가산점

print("=" * 30)
print("STEP 1. 항목별 점수")
print(f"PPE: {ppe_score}, 교육: {training_score}, 사고 이력: {accident_score}")
print(f"규정 준수: {compliance_score}, 가산점: {bonus_score}")

# STEP 2. 합계, 평균, 백분율
total = ppe_score + training_score + accident_score + compliance_score + bonus_score
average = total / 5
max_score = 100
percent = total / max_score * 100

print("=" * 30)
print("STEP 2. 합계·평균·백분율")
print(f"합계: {total}점")
print(f"평균: {average}점")          # 나눗셈 결과는 float → 20.0
print(f"백분율: {percent}%")

# STEP 3. 가중치 적용
ppe_weight = 1.5
training_weight = 1.2

weighted_ppe = ppe_score * ppe_weight                 # 30 * 1.5 = 45.0
weighted_training = training_score * training_weight  # 25 * 1.2 = 30.0
weighted_total = (weighted_ppe + weighted_training
                  + accident_score + compliance_score + bonus_score)

print("=" * 30)
print("STEP 3. 가중치 적용")
print(f"PPE(x{ppe_weight}): {weighted_ppe}")
print(f"교육(x{training_weight}): {weighted_training}")
print(f"가중 합계: {weighted_total}")
print(f"가중 합계(반올림): {round(weighted_total)}")

# STEP 4. 감점 계산
violation_count = 2     # 위반 횟수
penalty_per = 5         # 건당 감점

total_penalty = violation_count * penalty_per
final_score = total - total_penalty

print("=" * 30)
print("STEP 4. 감점 적용")
print(f"위반 {violation_count}회 x {penalty_per}점 = 감점 {total_penalty}점")
print(f"최종 점수: {total} - {total_penalty} = {final_score}점")
print("=" * 30)

####################################################################################
# 위험 임계값 비교 실습

# STEP 1. 임계값 설정 (바뀌지 않는 값 → 대문자)
DANGER_THRESHOLD = 70
WARN_THRESHOLD = 50
SAFE_THRESHOLD = 30

print("=" * 30)
print("STEP 1. 임계값")
print(f"위험: {DANGER_THRESHOLD}, 주의: {WARN_THRESHOLD}, 안전: {SAFE_THRESHOLD}")

# STEP 2. 단일 점수 비교 - bool 변수 생성
score = 65

is_danger = score >= DANGER_THRESHOLD     # 65 >= 70 → False
is_warn = score >= WARN_THRESHOLD         # 65 >= 50 → True
is_safe = score < SAFE_THRESHOLD          # 65 < 30  → False

print("=" * 30)
print(f"STEP 2. 점수 {score} 비교")
print(f"위험인가? {is_danger}")
print(f"주의 이상인가? {is_warn}")
print(f"안전인가? {is_safe}")
print(f"is_danger의 자료형: {type(is_danger)}")   # <class 'bool'>

# STEP 3. 작업자 3명 비교 - 점수 간 상호 비교
alice = 72
bob = 58
charlie = 72

print("=" * 30)
print(f"STEP 3. alice={alice}, bob={bob}, charlie={charlie}")
print(f"bob > alice : {bob > alice}")              # False
print(f"alice > bob : {alice > bob}")              # True
print(f"bob <= charlie : {bob <= charlie}")        # True
print(f"alice == charlie : {alice == charlie}")    # True
print(f"alice != bob : {alice != bob}")            # True

# STEP 4. 연쇄 비교
print("=" * 30)
print("STEP 4. 연쇄 비교")
print(f"0 <= {score} <= 100 : {0 <= score <= 100}")   # 유효한 점수인가? True

wrong_score = 120
print(f"0 <= {wrong_score} <= 100 : {0 <= wrong_score <= 100}")   # False

# 주의 구간: 50 이상 70 미만
in_warn_zone = WARN_THRESHOLD <= score < DANGER_THRESHOLD
print(f"{score}점은 주의 구간(50~69)인가? {in_warn_zone}")   # True
print("=" * 30)


####################################################################################
# and·or·not 사용해 작업 가능 여부 판단하기

# 기준값
SCORE_THRESHOLD = 70    # 안전 점수 기준
WORK_START = 8          # 작업 시작 시각
WORK_END = 18           # 작업 종료 시각

# STEP 1. 작업자 상태 입력 (y를 입력하면 True, 나머지는 False)
print("=" * 30)
print("STEP 1. 작업자 상태 입력")
helmet = input("안전모 착용? (y/n): ") == "y"
vest = input("안전조끼 착용? (y/n): ") == "y"
mask = input("방진마스크 착용? (y/n): ") == "y"
score = int(input("안전 점수: "))
hour = int(input("현재 시각(0~23): "))

# STEP 2. 단계별 판단
all_ppe_on = helmet and vest and mask                     # 셋 다 착용
any_ppe_missing = not helmet or not vest or not mask      # 하나라도 미착용
score_ok = score >= SCORE_THRESHOLD                       # 점수 기준 통과
time_ok = WORK_START <= hour < WORK_END                   # 작업 시간 안

can_work = all_ppe_on and score_ok and time_ok            # 최종 판단

print("=" * 30)
print("STEP 2. 판단 결과")
print(f"보호구 모두 착용: {all_ppe_on}")
print(f"보호구 미착용 있음: {any_ppe_missing}")
print(f"점수 기준 통과({SCORE_THRESHOLD}점 이상): {score_ok}")
print(f"작업 시간({WORK_START}시~{WORK_END}시): {time_ok}")
print("-" * 30)
print(f"▶ 작업 가능: {can_work}")
print("=" * 30)

# STEP 3. 시나리오 테스트 - 프로그램을 3번 실행해서 확인
# ① 전부 정상      : y, y, y, 85, 10 → 작업 가능 True
# ② 안전모만 미착용 : n, y, y, 85, 10 → 작업 가능 False (보호구 미착용 True)
# ③ 작업 시간 외    : y, y, y, 85, 20 → 작업 가능 False (작업 시간 False)



####################################################################################
# 카메라 ID에서 정보 추출 - 인덱싱

# STEP 1. 카메라 ID 인덱싱
camera_id = "CAM03"
#            C  A  M  0  3
#            0  1  2  3  4
#           -5 -4 -3 -2 -1

print("=" * 30)
print(f"STEP 1. {camera_id}")
print(f"[0]  = {camera_id[0]}")     # C
print(f"[1]  = {camera_id[1]}")     # A
print(f"[-1] = {camera_id[-1]}")    # 3
print(f"[-2] = {camera_id[-2]}")    # 0
print(f"길이: {len(camera_id)}")     # 5

# STEP 2. 작업자 ID 분해
worker_id = "W2026045"
#            W  2  0  2  6  0  4  5
#            0  1  2  3  4  5  6  7

prefix = worker_id[0]                                               # W
year = worker_id[1] + worker_id[2] + worker_id[3] + worker_id[4]    # "2026"
serial = worker_id[5] + worker_id[6] + worker_id[7]                 # "045"

print("=" * 30)
print(f"STEP 2. {worker_id}")
print(f"구분: {prefix}")
print(f"입사년도: {year}")
print(f"일련번호: {serial}")
print(f"입사년도 자료형: {type(year)}")          # str
print(f"근속 연수(2026 기준): {2026 - int(year)}")   # 계산하려면 int로 변환

# STEP 3. 이벤트 코드 분해
event_code = "EV2026A0123"
#             E  V  2  0  2  6  A  0  1  2  3
#             0  1  2  3  4  5  6  7  8  9  10

head = event_code[0] + event_code[1]                                        # EV
event_year = event_code[2] + event_code[3] + event_code[4] + event_code[5]  # 2026
grade = event_code[6]                                                        # A
number = event_code[7] + event_code[8] + event_code[9] + event_code[10]     # 0123

print("=" * 30)
print(f"STEP 3. {event_code}")
print(f"접두어: {head}")
print(f"연도: {event_year}")
print(f"등급: {grade}")
print(f"일련번호: {number}")
print(f"길이: {len(event_code)}")    # 11
print(f"마지막 글자([-1]): {event_code[-1]}")   # 3
print("=" * 30)


####################################################################################
# 타임스탬프 슬라이싱

# STEP 1. 타임스탬프에서 날짜·시간 꺼내기
ts = "2026-04-30 09:15:23"
#     2 0 2 6 - 0 4 - 3 0   0 9 : 1 5 : 2 3
#     0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18

date = ts[:10]      # 2026-04-30
time = ts[11:]      # 09:15:23
year = ts[:4]       # 2026
month = ts[5:7]     # 04
day = ts[8:10]      # 30
hour = ts[11:13]    # 09
minute = ts[14:16]  # 15
second = ts[17:]    # 23

print("=" * 30)
print(f"STEP 1. {ts}")
print(f"날짜: {date}")
print(f"시간: {time}")
print(f"연: {year}, 월: {month}, 일: {day}")
print(f"시: {hour}, 분: {minute}, 초: {second}")
print(f"길이: {len(ts)}")     # 19
print(f"{year}년 {month}월 {day}일 {hour}시 {minute}분")

# STEP 2. 로그 한 줄에서 시각과 메시지 나누기
log = "[2026-04-30 09:15:23] CAM01 위험감지 점수78"
#      [ = 0번, 시각 = 1~19번, ] = 20번, 공백 = 21번, 메시지 = 22번부터

log_time = log[1:20]    # 2026-04-30 09:15:23
message = log[22:]      # CAM01 위험감지 점수78
last4 = log[-4:]        # 점수78
score = log[-2:]        # 78

print("=" * 30)
print("STEP 2. 로그 분해")
print(f"시각: {log_time}")
print(f"메시지: {message}")
print(f"마지막 4글자: {last4}")
print(f"점수: {score}")
print(f"점수 + 10 = {int(score) + 10}")   # 계산하려면 int로 변환

# STEP 3. 스텝 슬라이싱
word = "VISIONAI"
#       V I S I O N A I
#       0 1 2 3 4 5 6 7

print("=" * 30)
print(f"STEP 3. {word}")
print(f"[::-1] = {word[::-1]}")   # IANOISIV (뒤집기)
print(f"[::2]  = {word[::2]}")    # VSOA (0, 2, 4, 6번)
print(f"[1::2] = {word[1::2]}")   # IINI (1, 3, 5, 7번)
print(f"[:6]   = {word[:6]}")     # VISION
print(f"[-2:]  = {word[-2:]}")    # AI
print("=" * 30)


####################################################################################
# 입력 정규화 실습

# STEP 1. 이름 입력 - 앞뒤에 스페이스를 넣어서 입력해 보기
raw_name = input("이름 입력 (앞뒤에 스페이스 넣기): ")
clean_name = raw_name.strip()

print("=" * 30)
print("STEP 1. 이름 정규화")
print(f"원본: [{raw_name}]  길이: {len(raw_name)}")
print(f"strip 후: [{clean_name}]  길이: {len(clean_name)}")
print(f"원본 == '김안전' : {raw_name == '김안전'}")       # False
print(f"strip 후 == '김안전' : {clean_name == '김안전'}")  # True

# STEP 2. 카메라 ID 입력 - 대소문자 섞어서 입력해 보기 (예: " cAm01 ")
raw_cam = input("카메라 ID 입력: ")
clean_cam = raw_cam.strip().upper()

print("=" * 30)
print("STEP 2. 카메라 ID 정규화")
print(f"원본: [{raw_cam}]")
print(f"정규화: [{clean_cam}]")
print(f"원본 == 'CAM01' : {raw_cam == 'CAM01'}")       # False
print(f"정규화 == 'CAM01' : {clean_cam == 'CAM01'}")  # True

# STEP 3. y/n 입력 - Y, " y ", Yes, YES 모두 인식하기
raw_answer = input("작업을 시작할까요? (y/n): ")
answer = raw_answer.strip().lower()
is_yes = answer == "y" or answer == "yes"

print("=" * 30)
print("STEP 3. 예/아니오 정규화")
print(f"원본: [{raw_answer}] → 정규화: [{answer}]")
print(f"예로 인식: {is_yes}")
print("=" * 30)
