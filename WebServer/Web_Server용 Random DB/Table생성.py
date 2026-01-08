import pymysql

#연결
conn = pymysql.connect(host='localhost',
                       user='root',
                       password='password',
                       db='capstone',
                       charset='utf8')


#테이블 안의 열(속성) 생성
maketable = '''CREATE TABLE rasp1 ( 
                ID INT NOT NULL AUTO_INCREMENT,
                DATE DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                CURRENT float NOT NULL,
                VOLTAGE float NOT NULL,
                ZMPT101B float NOT NULL,
                WIRE float NOT NULL,
                PRIMARY KEY(ID)
            )
            '''

with conn:
    with conn.cursor() as cur:
        cur.execute(maketable)
        conn.commit()