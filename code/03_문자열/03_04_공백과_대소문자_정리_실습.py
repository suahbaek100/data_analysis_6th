#실습 1. 대문자로 바꾸기
ready = "ready"
print(ready.upper())

#실습 2. 소문자로 바꾸기
warn = "WARNING"
print(warn.lower())

#실습 3. 단어 첫 글자 대문자로 만들기
kim = "kim chul soo"
print(kim.title())

#실습 4. 대소문자 무시하고 비교하기
f1 = "Fault"
f2 = "FAULT"
print(f1 == f2)
print(f1.lower() == f2.lower())

#실습 5. 대문자인지 소문자인지 검사하기
A1 = "ABC"
A2 = "abc"
A3 = "Abc"
print(A1.isupper())
print(A2.islower())
print(A3.isupper())

#실습 6. 파일명 규칙 한 번에 점검하기
csv1 = "Sensor_Log.CSV"
csv2 = csv1.lower()
print(csv2.startswith("sensor"))
print(csv2.endswith(".csv"))

#실습 7. 앞뒤 공백 제거하기
oper = " 가동중 "
oper2 = oper.strip()
print("[" + oper2 + "]")

#실습 8. 한쪽 공백만 제거하기
wait = " 대기 "
lwait = wait.lstrip()
print("[" + lwait + "]")
rwait = wait.rstrip()
print("[" + rwait + "]")

#실습 9. 특정 문자 제거하기
warning = "***경고***"
warning2 = warning.strip("*")
print(warning2)

#실습 10. 메서드 이어 붙이기
warning = " WARNING "
warningsl = warning.strip().lower()
print(warningsl)

# ? 실습 11. 결과를 변수에 다시 저장하기
kb = " 경보 "
print("[" + kb + "]")
kb2 = kb.strip()
print("[" + kb2 + "]")

