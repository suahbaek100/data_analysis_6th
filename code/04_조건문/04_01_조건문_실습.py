# # 실습 1. 조건 하나로 나이 판정하기

# age=int(input("나이 입력: "))

# if age >=19:
#     print("성인입니다")
# else:
#     print("미성년자입니다")

# # 실습 2. 설비 온도 상태 판정하기

# temp = int(input("측정 온도 입력: "))

# if temp > 80:
#     print("위험")
# elif temp > 60:
#     print("주의")
# else:
#     print("정상")


# # 실습 3. 경계값 네 개로 판정 검증하기

# temp = int(input("측정 온도 입력: "))

# if temp >= 80:
#     print("위험")
# elif temp > 60:
#     print("주의")
# else:
#     print("정상")

# # 실습 4. 두 조건을 모두 만족하는지 검증하기
# id = "admin"
# password = str(1234)

# ad_id = input("아이디 입력: ")
# ad_pw = input("비밀번호 입력: ")

# if id == ad_id and password == ad_pw:
#     print("로그인 성공")
# else:
#     print("로그인 실패")

# # 실습 5. 세 값으로 설비 종합 상태 판정하기 (도전)

# temp = float(input("온도: "))
# vibe = float(input("진동: "))
# current = float(input("전류: "))

# if temp >80 or vibe > 4.0: 
#     print("위험: 즉시 정지")
# elif current > 60 and temp > 70:
#     print("주의: 부하 점검")
# elif vibe > 2.5:
#     print("주의: 진동 관찰")
# else:
#     print("정상")

# # 실습 6. 등급 판정이 어긋나는 입력 찾기

# temp = int(input("온도: "))
# if temp >= 90:
#     print("위험")
# elif temp >= 70:
#     print("주의")
# else:
#     print("정상")


# 실습 7. 설비 로그 한 줄 분류하기
input_log = input("로그 메시지: ").strip().upper()

if input_log.startswith("ST="):
    trimmed_log = input_log[3:].strip()
    if trimmed_log == "NORMAL":
        print("정상")
    elif trimmed_log == "WARN" or trimmed_log == "WARNING":
        print("주의")
    elif trimmed_log == "":
        print("미입력")
    else:
        print("미등록")

else: 
    print("형식 오류")

