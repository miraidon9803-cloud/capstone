import struct
import random

Sensor1 = round(random.random(),2) #round 함수를 이용해 소수점 2번째 자리에서 반올림
Sensor2 = round(random.uniform(1, 10),2) #round 함수를 이용해 소수점 2번째 자리에서 반올림
Sensor3 = random.randint(1, 10) #1~10 사이 무작위 정수
#Sensor4 = random.choice('abacde') #abcde중 하나의 문자

#Sensor 변수들의 값 출력
print(Sensor1)
print(Sensor2)
print(Sensor3)
#print(Sensor4)

#Sensor의 값을 갖는 list 선언
data_list = [Sensor1, Sensor2, Sensor3]

#선언한 data_list 출력
print("\n* Print data_list...")
print(data_list)

#data_list를 이용하여 pack한 buffer 생성
buffer = struct.pack('%sf' % len(data_list), *data_list)
print("\n* Print buffer...")
print(buffer)

#생성한 buffer를 unpack한 결과 출력
result = struct.unpack('fff', buffer)
print("\n* Print unpack result...")
print(result)
 
 
 
# floatlist = [random.random() for _ in range(5)]
# buf = struct.pack('%sf' % len(floatlist), *floatlist)
# print("\n* Print data...")
# print(floatlist)
# print("\n* Print buf...")
# print(buf)

# result = struct.unpack('fffff', buf)
# print("\n* Print example...")
# print(result)