#실습 1. 양수 인덱스로 글자 꺼내기
sig = "SIGNAL"
print(sig[0],sig[2],sig[5])

#실습 2. 음수 인덱스로 뒤에서 꺼내기
print(sig[-1],sig[-2])

#실습 3. 구간 자르기
print(sig[:3], sig[2:5])

#실습 4. 앞부분 가져오기
temp = "temp_sensor"
print(temp[:4])

#실습 5. 뒤쪽 전체 가져오기
print(temp[5:])

#실습 6. 뒤 n글자 가져오기
sensor = "sensor_01"
print(sensor[-2:])

#실습 7. 건너뛰며 가져오기
print(sig[::2])

#실습 8. 문자열 뒤집기
print(sig[::-1])