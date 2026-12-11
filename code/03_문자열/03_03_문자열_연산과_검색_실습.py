#실습 1. 길이 재기
print("==실습 1==")
tel = "01012345678"
print(len(tel))

#실습 2. 포함 확인하기
print("==실습 2==")
message = "설비 고장 발생"
print("고장" in message)
print("정상" in message)

#실습 3. 개수 세기
print("==실습 3==")
sensor = "sensor-01-temp"
print(sensor.count("-")) # 2

# ? 실습 4. 위치 찾기
print("==실습 4==")
temp = "temp_2024"
print (temp.find("_"))
print (temp.find("press"))

# ? 실습 5. 시작과 끝 확인하기
print("==실습 5==")
log = "sensor_log.csv"
print(log.startswith("sensor"))
print(log.endswith("csv"))

#실습 6. 대소문자 구분 비교하기
print("==실습 6==")
warn = "WARNING"
print(warn == "WARNING")
print(warn == "warning")