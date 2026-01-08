# threading 모듈을 이용한 UDP 클라이언트 프로그램

import socket
import threading

def handler(sock): #스레드로 실행할 함수
    while True:
        try:
            msg, addr = sock.recvfrom(1024)
        except:
            continue
        else:
            print(msg.decode())

conn = ("192.168.50.13", 20001)
svr = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

my_id = input("ID를 입력하세요: ")
svr.sendto(('['+my_id+'] ').encode(), conn)

cThread = threading.Thread(target=handler, args=(svr,)) #스레드 생성
cThread.daemon = True
cThread.start() #스레드 시작
while True:
    msg = '['+my_id+'] '+input()
    svr.sendto(msg.encode(), conn)