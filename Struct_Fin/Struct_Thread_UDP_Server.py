# UDP 채팅 서버 프로그램

from time import time
import socket
import time
import struct

host = ''
port = 2500
d = 1

clients = [] #클라이언트 리스트

s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

s.bind((host, port))
s.setblocking(0)

quitting = False
print('Server Started')


while True:
    
    try:
        
        data, addr=s.recvfrom(1048) # 수신 데이터가 없으면 반복 시도
        if "quit" in data.decode():
            break
        if addr not in clients: #클라이언트 리스트에 없으면 추가
            print("new client")
            clients.append(addr)

        #받은 데이터 언패킹
        unpack = struct.unpack('16s', data)[0].decode('utf-8')
        print(d, unpack)
        # print(str(addr) + ' : ', d, unpack)  #출력, 보낸것과 일치하는지 확인
        d= d+1 #받은 개수 출력

    except:
        pass
s.close()