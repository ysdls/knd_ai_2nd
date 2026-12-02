# score = 75

# if score >= 80 :
#     print("위험 점수입니다")
#     print("관제실에 알림 전송")

# print("이 줄은 항상 실행 / if문이 아님")

# #ppe 착용여부 판별기
# has_helmet = True
# has_vest = False

# if has_helmet:
#     print("헬멧 착용")

# if has_vest:
#     print("조끼 착용")

# score = int(input("점수: "))
# if score >= 70:
#     print(f"위험 {score}")

##################3 #에러 메세지 읽고 고치기
# score = 85
# if score >= 70:
#     print("위험 점수")

# if score >= 50:
#     print("주의 점수")

# if score == 85:
#     print("85점")


# has_helmet = False

# if has_helmet: 
#     print("헬멧 착용 - 진입 허용")
# else:
#     print("헬멧 미착용 - 진입 차단")

################ # 목표: if-else로 점수를 두 그룹(안전/위험)으로 분류한다

# # (1) 단순 분류
# score = int(input("위험 점수: "))
# if score >= 70:
#     status = "위험"
# else:
#     status = "안전"

# # (2) 메시지도 변수에 담기
# if score >= 70:
#     action = "즉시 조치 필요"
# else:
#     action = "정상 작동 중"
# print(f"[{status}] 점수 {score} - {action}")

# # (3) PPE 착용 분기
# has_helmet = input("헬멧 착용? (y/n): ") == "y"
# if has_helmet:
#     print("헬멧 착용 - 진입 허용")
# else:
#     print("헬멧 미착용 - 진입 차단")

####################################################
# score = 55

# if score >= 70:
#     print("위험")
# elif score >= 50:
#     print("주의")
# elif score >= 30:
#     print("관찰")
# else:
#     print("정상")

################# # 목표: if-elif-else로 점수를 등급으로 분류하고 등급별 조치를 정한다

# score = int(input("위험 점수: "))

# # (1) 등급 분류 : 큰 기준부터 차례로
# if score < 0: 
#     print("점수값이 잘못되었습니다")
# elif score > 100:
#     print("점수값이 오바되었습니다.")
# else :
#     if score >= 90:
#         grade = "매우위험"
#     elif score >= 70:
#         grade = "위험"
#     elif score >= 50:
#         grade = "주의"
#     else:
#         grade = "정상"

#     # (2) 등급별 조치
#     if grade == "매우위험":
#         action = "작업 중지, 현장 대피"
#     elif grade == "위험":
#         action = "관리자 즉시 확인"
#     elif grade == "주의":
#         action = "감시 강화"
#     else:
#         action = "정상 운영"

#     print(f"{score}점 → {grade} / {action}")
# # 경계값 69, 70, 71, 49, 50, 89, 90 을 넣어 보고 결과를 적어 보자


################# # 목표: 연쇄 비교와 조건 변수로 작업 시간이 적절한지 검증한다

# hour = int(input("시각 (0-23): "))

# # (1) 시간대 분류 : 조건을 이름 있는 변수에 담기
# in_main = 9 <= hour < 18
# in_overtime = 18 <= hour < 22

# if in_main:
#     print("정규 작업")
# elif in_overtime:
#     print("연장 근무")
# else:
#     print("야간/심야")

# # (2) 점수와 함께 검증 : 야간에는 기준을 더 엄격하게
# score = int(input("위험 점수: "))
# if not in_main and score >= 50 :
#     print("근무 시간 외 + 주의 이상 → 작업 보류")
# else:
#     print("작업 가능")
####################################################

# has_helmet = True
# has_vest = False

# print(has_helmet and has_vest) #False
# print(has_helmet or has_vest) #True
# print(not has_vest) #True

# if has_helmet and has_vest:
#     print("진입 허용")
# else: 
#     print("개인 보호구 착용")

####################################################
# score = 85
# has_helmet = False

# if score >= 70:
#     if has_helmet:
#         print("헬멧 착용")
#     else:
#         print("헬멧 미착용")
# else:
#     print("정상")

####################################################

# #평탄화
# if score >= 70 and not has_helmet:
#     print("헬멧 미착용")



################# # 목표: 3가지 PPE 착용 여부를 and / or / not 으로 검사한다

# # y를 입력하면 True, 그 외는 False
# h = input("헬멧? (y/n): ").lower() == "y"
# v = input("조끼? (y/n): ").lower() == "y"
# m = input("마스크? (y/n): ").lower() == "y"

# # (1) 모두 착용
# if h and v and m:
#     print("✓ 모든 PPE 착용 - 진입 허용")
# # (2) 하나라도 미착용
# elif not h or not v or not m:
#     print("✗ 미착용 항목 있음 - 진입 차단")

# # (3) 착용 개수 세기 : True는 1, False는 0으로 계산된다
# count = h + v + m
# print(f"착용 {count}/3")
# if count == 0:
#     print("PPE 전혀 없음") 

####################################################
# print(bool(0), bool(""), bool(None))
# print(bool(75), bool("안전"))

# name = ""
# if name:
#     print("이름 있음")
# else:
#     print("이름 없음")

# events = None
# if events is None:
#     print("아직 아무 이벤트가 없음")
# else:
#     print("이벤트 발생")

####################################################

# name = input("이름: ").strip()
# if not name:
#     print("이름이 비어있음")
# else:
#     print(f"입력된 이름: {name}")

# allowed = ["김안전", "이작업", "박관리"]
# name = input("이름 : ").strip()

# if name in allowed:
#     print(f"{name}님 진입 허용")

# forbidden_zones = ["고압설비실", "A동 옥상"]
# zone = "B동 1층"
# if zone not in forbidden_zones:
#     print("진입 가능 구역")

####################################################

# #문자열
# log = "09:30 CAM01 화재 의심"
# if "화재" in log:
#     print("화재 감지")


################# # 목표: in 연산자로 작업자 명단·제한 구역·위반 키워드를 검사한다

# allowed = ["김안전", "이작업", "박관리"]
# restricted = ["A동 옥상", "고압설비실"]

# name = input("이름: ").strip()
# zone = input("구역: ").strip()

# # (1)(2) 명단과 구역 검사
# if name not in allowed:
#     print("✗ 미등록 작업자")
# elif zone in restricted:
#     print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
# else:
#     print(f"✓ {name}님 {zone} 진입 허용")

# # (3) 위반 키워드 탐지
# memo = input("현장 메모: ")
# if "화재" in memo or "누출" in memo:
#     print("🚨 긴급 키워드 감지")

####################################################

# score = 82
# has_helmet = True

# status = "위험" if score >= 70 else "정상"
# mark = "V" if has_helmet else "X"

# print(status)
# print(mark)

################# 목표: 조건부 표현식으로 if-else를 한 줄로 줄인다

# score = int(input("점수: "))
# has_helmet = True

# # (1) 단순 변환
# status = "위험" if score >= 70 else "정상"
# print(f"상태: {status}")

# # (2) f-string 안에서
# print(f"헬멧: {'✓' if has_helmet else '✗'}")

# # (3) 1단까지만! 3갈래 이상은 if-elif 가 읽기 쉽다
# level = "높음" if score >= 70 else "낮음"
# print(f"위험도 {level}")

################# # 목표: 입력을 비었는지 → 형식 → 범위 순서로 검사한다

# # (1) 이름 검증
# name = input("이름: ").strip()
# if not name:
#     print("⚠️ 비어 있음")
# elif len(name) > 20:
#     print(f"⚠️ 너무 김 ({len(name)}자)")
# elif len(name) < 2:
#     print("⚠️ 너무 짧음")
# else:
#     print(f"✓ '{name}' 등록 가능")

# # (2) 카메라 ID 검증 : CAM 으로 시작하는가
# cam = input("카메라 ID: ").strip().upper()
# if cam[:3] == "CAM":  #cam.startswith("CAM")
#     print(f"✓ {cam} 확인")
# else:
#     print("⚠️ CAM으로 시작해야 함")

# # (3) 점수 범위 검증
# score = int(input("점수 (0-100): "))
# if 0 <= score <= 100:
#     print("✓ 정상 범위")
# else:
#     print("⚠️ 범위 밖 입력")

####################################################

# allowed = ["김안전", "이작업", "박관리"]

# name = input("이름: ").strip()
# has_id = input("출입증? (y/n): ")
# hour = int(input("시각: "))

# denial = ""
# if name not in allowed:
#     denial = "미등록"
# elif has_id == "n":
#     denial = "출입증 없음"
# elif not (6 <= hour < 22):
#     denial = "출입 가능 시간 아님"

# if denial:
#     print(f"출입 거부 - {denial}")
# else:
#     print("출입 허가")

# score = int(input("위험 점수 : "))

# if score >= 90: 
#     grade, action = "매우 위험", "작업 중지"
# elif score >= 70:
#     grade, action = "위험", "관리자 호출"
# elif score >= 50:
#     grade, action = "주의", "감시 강화"
# elif score >= 30:
#     grade, action = "경고", "경고 표시"
# else:
#     grade, action = "정상", "정상 운영"

# print(f"{grade} ({score}점) - {action}")

# event_type = input("안전상태: ")

# match event_type:
#     case "위험감지":
#         print("위험")
#     case "PPE미착용":
#         print("PPE")
#     case "정상":
#         print("정상")
#     case _:
#         print("? 알 수 없음")

####################################################

# grade = input("등급 (A/B/C/D/E) : ").upper()
# match grade:
#     case "A" | "B":
#         print("우수")
#     case "C" :
#         print("보통")
#     case "D" | "F":
#         print("개선 필요")
#     case _:
#         print("미정")

# event = input("이벤트 (위험감지/PPE미착용/출입증없음/정상)").strip()
# match event:
#     case "위험감지":
#         print("관제실 알림")
#     case "PPE미착용":
#         print("관리자 호출")
#     case "출입증없음":
#         print("출입 금지")
#     case _:
#         print("정상 처리")


# zone = input("작업자 (김안전/이작업/박관리) :")
# match zone:
#     case "김안전":
#         print("A동으로 이동")
#     case "이작업":
#         print("주차구역으로 이동")
#     case "박관리":
#         print("현장사무실로 이동")
#     case _:
#         print("이동 중지")

####################################################

# hour = int(input("시각: (0-23): "))
# helmet = input("헬멧? (y/n): ")
# risk = int(input("위험 점수 : "))

# if 9<= hour <18:
#     factor = 1.0
# elif 18<= hour <22:
#     factor = 1.2
# else:
#     factor = 1.5

# adjusted = risk * factor

# if not helmet:
#     print("거부: 헬멧 미착용")
# elif adjusted >= 80:
#     print(f"거부: 보정 점수 {adjusted:.1f}")
# elif adjusted >= 60:
#     print(f"조건부허가: 감독자 동행 ({adjusted:.1f})")
# else:
#     print(f"허가 ({adjusted:.1f})")

####################################################

# allowed = ["김안전", "이작업", "박관리"]

# name = input("이름? :").strip()
# hour = int(input("시간 (0~23) :"))
# has_id_card = input("출입증? (y/n)") == "y"
# helmet = input("헬멧? (y/n)") == "y"
# vest = input("안전조끼? (y/n)") == "y"
# risk_score = int(input("위험 점수 :"))

# denial = None
# if not name:
#     denial = "이름 없음"
# elif name not in allowed:
#     denial = "미등록"
# elif not (6 <= hour < 22):
#     denial = "야간 출입 금지"
# elif not has_id_card: #False?
#     denial = "출입증 없음"
# elif not (helmet and vest):
#     denial = "PPE 미착용"
# elif risk_score >= 80:
#     denial = f"고위험 구역({risk_score}점)"

# if denial is None:
#     print("출입 허가")
# else:
#     print(f"출입 거부 - {denial}")

####################################################

name = input("작업자 이름: ").strip()
helmet = input("안전모 착용? (y/n): ").strip().lower() == "y"
zone = input("작업 구역").strip()
high_zones = ["고소작업장", "크레인 하부"]

if not name:
    print("존재하지 않는 사용자")
elif helmet:
    print(f"{name} 착용 - 진입허용")
elif zone in high_zones:
    print(f"{name} 고위험 구역 진입 - 안전모 미착용")
else:
    print(f"{name} 안전모 미착용")


