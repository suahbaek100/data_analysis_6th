#실습1 - 이름 입력받아 인사 출력
name = input("이름: ")
print("안녕하세요",name, "님!")

#실습2 - 숫자 입력받아 계산하기 
age = int(input("출생연도: "))
print("당신의 나이는",2026-age,"입니다.")
#this_year = 2026
#birth_year = int(input(출생연도:))
#age = this_year-birth_year

#실습3 – 여러 개의 값 입력받기
nation = input("거주국가는?")
city = input("거주도시는?")
print(nation, "의 " city, "에서 거주하시는군요!") #message = nation + "의 "+ city + "에서 거주하시는군요!"

#실습4 - 두 수 입력받아 사칙연산
numA = int(input("숫자 입력: "))
numB = int(input("숫자 입력: "))
print (numA + numB)
print (numA - numB)
print (numA * numB)
print (numA / numB)

#실습5 - 입력값 비교해 출력하기
temp = float(input("온도를 입력하세요: "))
print(temp>80)

#실습6 - 입력·변환·계산·비교·출력 (종합)
scoreA = int(input("점수 입력: "))
scoreB = int(input("점수 입력: "))
scoreC = int(input("점수 입력: "))
average_score = (scoreA+scoreB+scoreC)/3
print("점수 평균 60 이상?", average_score>=60)
