import pymysql

#MYSQL연결
conn = pymysql.connect(host='localhost',
                       port=3306,
                       user='root',
                       password='password',
                       charset='utf8')

with conn:
    with conn.cursor() as cur: #연결한 DB와 상호작용 하기 위한 커서 생성
        
        # excute 메서드를 이용해 capstone 데이터베이스 생성
        cur.execute('CREATE DATABASE capstone') 
        conn.commit()