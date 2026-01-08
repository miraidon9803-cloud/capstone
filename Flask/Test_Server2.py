# UDP 채팅 서버 프로그램

#from time import time
import dataclasses
import socket
import time
import struct
import pymysql
import random

# DB에 연결
conn = pymysql.connect(host='localhost',
                       user='root',
                       password='password',
                       db='capstone',
                       charset='utf8')

host = ''
port = 3306
d = 0

# DB 삽입 (테이블이름, 넣을 데이터)
def InsertDBtoPi(tablename, data):
    print("insertDB to %s %s" %(tablename, data))
    real = data.split(',')
    a,b,c,d,dummy = real
    print(f"INSERT INTO {tablename} (CURRENT, VOLTAGE, ZMPT101B, WIRE) VALUES({a}, {b}, {c}, {d})")
    cur = conn.cursor()
    cur.execute(f"INSERT INTO {tablename} (CURRENT, VOLTAGE, ZMPT101B, WIRE) VALUES({a}, {b}, {c}, {d})")
    conn.commit()

clients = [] #클라이언트 리스트

s=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

s.bind((host, port))
s.setblocking(0)

quitting = False
print('Server Started')

while True:
    l = 0
    try:
        
        data, addr=s.recvfrom(1048) # 수신 데이터가 없으면 반복 시도
        if "quit" in data.decode():
            break
        if addr not in clients: #클라이언트 리스트에 없으면 추가
            clients.append(addr)
            print("new client", addr)

        #받은 데이터 언패킹
        unpack = struct.unpack('24s', data)[0].decode('utf-8')
        InsertDBtoPi('rasp1', unpack)
        d= d+1 #받은 개수 출력
        print(f"{d}회 저장")

    except:
        pass
s.close()