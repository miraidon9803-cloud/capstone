import random
import struct


Sensor1 = str(round(random.random(),2)) #round 함수를 이용해 소수점 2번째 자리에서 반올림
Sensor2 = str(random.uniform(1, 10)) #round 함수를 이용해 소수점 2번째 자리에서 반올림
Sensor3 = str(random.randint(1, 10)) #1~10 사이 무작위 정수
Sensor4 = str(random.choice('abacde')) #abcde중 하나의 문자

#Sensor 변수들의 값 출력
print(Sensor1)
print(type(Sensor1))

print(Sensor2)
print(type(Sensor2))

print(Sensor3)
print(type(Sensor3))

print(Sensor4)
print(type(Sensor4))

#Sensor의 값을 갖는 list 선언
data_list = [Sensor1, Sensor2, Sensor3, Sensor4]

#선언한 data_list 출력
print("\n* Print data_list...")
print(data_list)

#data_list를 이용하여 pack한 buffer 생성
#buffer = struct.pack('ssss', Sensor1, Sensor2, Sensor3, Sensor4)
buffer_s = struct.Struct('4s')

buffer = buffer_s.pack(Sensor1.encode('utf-8'))

print("\n* Print buffer...")
print(buffer)

#생성한 buffer를 unpack한 결과 출력
#result = struct.unpack('ssss', buffer)
result = buffer_s.unpack(buffer)


print("\n* Print unpack buffer...")
print(result)