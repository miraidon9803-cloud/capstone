import struct
import random
import socket
import threading

# ------------------- Struct모듈을 이용한 Buffer 생성 -------------------
Sensor1 = str(random.random()) #round 함수를 이용해 소수점 2번째 자리에서 반올림
Sensor2 = str(random.uniform(1, 10)) #round 함수를 이용해 소수점 2번째 자리에서 반올림
Sensor3 = str(random.randint(1, 10)) #1~10 사이 무작위 정수
Sensor4 = random.choice('abacde') #abcde중 하나의 문자

#Sensor 변수들의 값 출력
print(Sensor1)
print(type(Sensor1))
print(Sensor2)
print(Sensor3)
print(Sensor4)

#Sensor의 값을 갖는 list 선언
data_list = [Sensor1, Sensor2, Sensor3, Sensor4]

#선언한 data_list 출력
print("\n* Print data_list...")
print(data_list)

#data_list를 이용하여 pack한 buffer 생성
#buffer = struct.pack('fffc', Sensor1, Sensor2, Sensor3, bytes(Sensor4,"utf-8"))
buffer = struct.pack('ssss', Sensor1, Sensor2, Sensor3, Sensor4)
print("\n* Print buffer...")
print(buffer)

#생성한 buffer를 unpack한 결과 출력
result = struct.unpack('ssss', buffer)
#result = struct.unpack('fffc', buffer)

print("\n* Print unpack result...")
print(result)



# threading 모듈을 이용한 UDP 클라이언트 프로그램


def handler(sock): #스레드로 실행할 함수
    while True:
        try:
            msg, addr = sock.recvfrom(1024)
        except:
            continue
        #else:
            #print(struct.unpack('fff', msg))
            #print(struct.unpack('fffc', msg))

conn = ("127.0.0.1", 20001)
svr = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

my_id = input("Client ID를 입력하세요: ")
svr.sendto(('['+my_id+'] ').encode(), conn)

cThread = threading.Thread(target=handler, args=(svr,)) #스레드 생성
cThread.daemon = True
cThread.start() #스레드 시작

while True:
    #user_msg = '[' + my_id + '] : ' + input()
    sensor_data = buffer
    #svr.sendto(user_msg.encode(), conn)
    svr.sendto(sensor_data, conn)