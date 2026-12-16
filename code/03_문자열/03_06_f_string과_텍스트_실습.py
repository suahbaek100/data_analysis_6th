#실습 1. f-string으로 변수 끼워 출력하기
op = "PUMP_A"
temp = 87
print(f'설비 {op}, 온도{temp}도')

#실습 2. f-string 안에서 계산하기
a=30
b=87
c=98
print(f'평균 {a+b+c/3}')

#실습 3. 소수점 자릿수 지정하기
rate = 87.456
print(f'측정값 {rate:.1f}')
print(f'측정값 {rate:.2f}')

#실습 4. 센서 로그 한 줄 정리 리포트 만들기
#[센서 sensor_2] 상태 warning, 측정값 0.79
data =  " 5 , sensor_2 , WARNING , 0.78912 "
data_list = data.strip().split(" , ")
print(data_list)
data_log = f'센서 {data_list[1]} 상태 {str(data_list[2]).lower()}, 측정값 {float(data_list[3]):.2f}'
print(data_log)


