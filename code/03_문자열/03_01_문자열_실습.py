#실습 1. 여러 줄 문자열 만들기
print("""가동 점검표
1. 온도 확인
2. 압력 확인""")
print("가동 점검표\n1. 온도 확인\n2. 압력 확인")

# 실습 2. 설비 라벨 이어 붙이기
code = "PUMP_A"
status = "정상"
date = "2025-01-15"
print(code + " / " + status + " / " + date)

# 실습 3. 설비 정보 카드 만들기
code = "PUMP_A"
status = "정상"
work = 1200
date = "2026-12-10"
message = "설비: " + code + "\n상태: " + status + "\n가동: " + str(work) + "시간" + "\n점검: " + date
print(message) 
