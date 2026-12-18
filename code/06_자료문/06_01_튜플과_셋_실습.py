# 실습 1. 센서를 튜플로 묶고 꺼내기
motor = ("모터온도", 78)
print(motor)
name = print(motor[0])
value = print(motor[1])
name, value = motor
print(name, value)

# 실습 2. 튜플 리스트를 반복 처리하기
sensors = [
    ("모터온도", 78),
    ("베어링진동", 0.5),
    ("설비전류", 4.5),
    ("회전속도", 95),
    ("펌프압력", 100),
]

# 실습 3. 중첩 튜플로 센서 위치 관리하기
# 실습 4. 셋으로 중복 센서 제거하기
# 실습 5. 두 라인의 센서 구성 비교하기

line_a = {"S01", "S02", "S03", "S04", "S05"}
line_b = {"S04", "S05"}

# 실습 6. 두 시점의 이벤트 센서 추적하기

yesterday = {
    "S01",
    "S02",
    "S03",
}
today = {"S02", "S03" "S05"}

print("신규 이상:", today - yesterday)
print("지속 이상:", today & yesterday)
