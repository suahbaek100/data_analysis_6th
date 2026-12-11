#실습 1. 사칙연산 계산기
a = 17
b = 5
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

#실습 2. 평균과 도형 계산
score_a = 100
score_b = 98
score_c = 73
print((score_a + score_b + score_c)/3)

print("넓이", 30**2, "부피", 10*5*19)

#실습 3. 비교 연산 출력
print(5==5)
print(5!=5)
print(5>5)
print(5<5)
print(5>=5)
print(5<=5)

#실습 4. 정상범위와 다중센서 판정 
print("실습4")
dev_temp1 = 85
dev_temp2 = dev_temp1 >= 60 and dev_temp1 <= 90 # 60<=dev_temp1<=90 
print("온도정상", dev_temp2)
dev_press1 = 5
dev_press2 = dev_press1>=3 and dev_press1<=7
print("압력정상", dev_press2)
print("모두정상", dev_temp2 and dev_press2)

#실습 5. 복합 할당으로 재고 추적
stock = 100
print(stock)
stock +=50
print(stock)
stock -=30
print(stock)
stock +=5
print(stock)

#실습 6. 설비 지표 계산 
print("불량률", 23/500*100, "%")
print("가동률", 21/24*100, "%")

#실습 7. 시간 변환
print(500//60, "시간", 500%60, "분") #변수 할당하는게 좋음(이름 짓는 사고과정)
