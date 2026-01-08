import pymysql
import random
import time

# DB에 연결
conn = pymysql.connect(host='localhost',
                       user='root',
                       password='password',
                       db='capstone',
                       charset='utf8')

# DB 삽입 (테이블이름, 넣을 데이터)
def InsertDBtoPi(tablename, data):
    print("insertDB to %s %s" %(tablename, data))  
    a, b, c, d = data
    print("%s is %s" %(a, type(a)))
    print("%s is %s" %(b, type(b)))
    print("%s is %s" %(c, type(c)))
    print("%s is %s" %(d, type(d)))
    cur = conn.cursor()
    cur.execute("INSERT INTO %s (CURRENT, VOLTAGE, ZMPT101B, WIRE) VALUES(%s, %s, %s, %s)" %(tablename, a, b, c, d))
    conn.commit()

# packing
def data(*args):
      #print(args)
      #print(type(args))
      return args

# 1~10 랜덤
def rand():
    randomInt = random.randint(1,11)
    #print(d)
    return randomInt

# 랜덤 4개를 Packing 이용해 datas로 묶음
def datas():
    datas = data(rand(),rand(),rand(),rand())
    return datas

# DB 삽입 반복할 횟수 i
i = 1000
print("여러 데이터 삽입 시작 (%d회)" %i)
while i > 0 :

    InsertDBtoPi('rasp1', datas())
    #InsertDBtoPi('rasp2', datas())
    #InsertDBtoPi('rasp3', datas())
    print("\n")
    i = i-1
    time.sleep(1) #딜레이 1초

print("종료")