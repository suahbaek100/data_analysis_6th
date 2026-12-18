#실습 1. range로 숫자 흐름 출력하기
N = int(input("정수 입력: "))
for i in range(1, N+1, -1):
    print(i)

# 짝수
# for i in range(2, N+1,2):
#     print(i)

# 역순 
# for i in range(N, 0, -1):
#     print(i)


#실습 2. 반복으로 1부터 N까지 합계 구하기
total = 0
N = int(input("정수 입력: "))
for i in range(1,N+1):
    total += i
print(total)

#실습 3. 중첩 반복으로 구구단 출력하기
for dan in range(2,10):
    for su in range(1,10):
        print(dan, "x", su, "=", dan*su)
    print("===")


#실습 4. 기준을 초과하는 값 개수 세기
count = (int(input("측정 횟수 입력: ")))
num = 0
for i in range(count):
    measure = int(input("측정값 입력: "))
    if measure > 80:
        num +=1
print(f'({count}개 중 {num}개가 80 초과) 초과 개수:{num}')