# threading 모듈을 이용한 UDP 클라이언트 프로그램

import socket
import threading
import random
import time
import struct

def handler(sock): #스레드로 실행할 함수
    while True:
        msg, addr = sock.recvfrom(1048)
        print(msg, addr)

def rand():
    d = round(random.uniform(1, 10), 2)
    return d

# 3개 묶어서 패킹
def randtostr():
    str = "%s,%s,%s,%s,%s" %(rand(), rand(), rand(), rand(), rand())
    return str

s = struct.Struct('24s')

conn = ('localhost', 3306)
svr = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

cThread = threading.Thread(target=handler, args=(svr,)) #스레드 생성
cThread.daemon = True
cThread.start() #스레드 시작
d = 0

i = 1000 #보낼 개수
# t_end = time.time() + 1
print("* sending server to random number")
while True:
    
    while i > 0 :
    # while time.time() < t_end :
        pak = s.pack(randtostr().encode("utf-8"))
        #print (pak)
        
        unpack = struct.unpack('24s', pak)[0].decode('utf-8')
        print(unpack)

        #보냄
        svr.sendto(pak, conn)
        i = i-1
        time.sleep(1)
        d = d+1

    break
print(f"{d}회 전송")