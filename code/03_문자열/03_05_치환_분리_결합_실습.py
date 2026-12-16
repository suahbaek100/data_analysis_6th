#실습 1. 단어 바꾸기
operation = "설비 정상 가동"
print(operation.replace("정상","점검"))

#실습 2. 공백 기준으로 나누기
pump = "PUMP A 03"
print(pump.split(" "))

#실습 3. 쉼표 기준으로 나누기
alpha = "a,b,c,d"
print(alpha.split(","))

#실습 4. 나누는 횟수 제한하기
print(alpha.split(",", 1))

#실습 5. 리스트 합치기
date = "2025","01","25"
print(date)
date_dash = "-".join(date)
print(date_dash)

# 실습 6. sep으로 이어 출력하기
print("2025,1,15", sep="-")
print("2025,1,15", sep=",")

# 실습 7. 구분자 통째로 바꾸기
day = "2025/01/15"
day1 = day.split('/')
day2 = '-'.join(day1)
print(day2)
day3 = day.replace("/","-")
print(day3)

# 실습 8. CSV 한 줄에서 값 꺼내 정리하기
data = '1, NORMAL ,25.3'
list_a = data.split(",")
print(list_a[1].strip().lower())