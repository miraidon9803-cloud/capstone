# UDP 채팅 서버 프로그램

from time import time
import socket
import time

host = "127.0.0.1"
port = 20001


clients = [] #클라이언트 리스트

s=socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
s.bind((host, port))
s.setblocking(0)

quitting = False
print('Server Started')


while(True):
    try:
        data, addr=s.recvfrom(1024) # 수신 데이터가 없으면 반복 시도
        if "quit" in data.decode():
            break
        if addr not in clients: #클라이언트 리스트에 없으면 추가
            print("new client")
            clients.append(addr)
            print(clients)
        print(time.ctime(time.time()) + str(addr) + ' : :' + data.decode())
        #for client in clients:
        #    if client != addr:
        #        s.sendto(data, client)
        s.sendto(data, addr)
    except:
        pass
s.close()