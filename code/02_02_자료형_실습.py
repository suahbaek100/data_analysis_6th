#실습 1. 여러 자료형 변수 만들기
count = 1
temp = 3.5
name = "A"
is_ok = True 
print(count, temp, name, is_ok)

#실습 2. type()으로 자료형 확인하기
print(type(count))
print(type(temp))
print(type(name))
print(type(is_ok))

#실습 3. 자료형 맞히기 퀴즈
print(type(100)) #int
print(type(100.0)) #float
print(type("100")) #str

#실습 4. 문자열 숫자와 숫자 비교하기
print(13+11) #24
print("3"+"1") #31
print("13"+"11") #1311

#실습 5. bool 값 만들어 확인하기
print(3>2) #True
print(5==5) #True
print(type(3>2)) #bool

#실습 6. 변수의 자료형 변경하기
number = 3
print(type(number))
number = 3.0
print(type(number))
number = "3"
print(type(number))

#실습 7. 직접 자료형 표현하기
device_temp = float(36.5)
check_count = int(4)
device_name = str("deviceA")
is_normal = bool(True)
print(device_temp, check_count, device_name, is_normal)