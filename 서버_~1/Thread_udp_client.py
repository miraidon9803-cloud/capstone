# threading 모듈을 이용한 UDP 클라이언트 프로그램

import socket
import threading

def handler(sock): #스레드로 실행할 함수
    while True:
        msg, addr = sock.recvfrom(1024)
        print(msg.decode())

conn = ('localhost', 2500)
svr = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

my_id = input("ID를 입력하세요: ")
svr.sendto(('['+my_id+'] ').encode(), conn)

cThread = threading.Thread(target=handler, args=(svr,)) #스레드 생성
cThread.daemon = True
cThread.start() #스레드 시작
while True:
    msg = '['+my_id+'] '+input()
    svr.sendto(msg.encode(), conn)