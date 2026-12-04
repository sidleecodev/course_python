# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 09:02:03 2026

@author: user
"""

# =============================================================================
# import sqlalchemy as sa
# dbc = 'mysql+pymysql://root:@localhost:3306'
# engine = sa.create_engine(dbc)
# con = engine.connect()
# con.execute(sa.text('CREATE DATABASE school'))
# con.execute('USE school')
# 
# sql = """CREATE TABLE stu(
#     stuid INTEGER PRIMARY KEY,
#     name VARCHAR(50) not null,
#     pid VARCHAR(20) not null,
#     phone VARCHAR(20) not null)"""
# con.execute(sa.text(sql))
# 
# sql = "INSERT INTO stu VALUES (104001, 'Claire', 'B342222','1245667')"
# con.execute(sa.text(sql))
# con.commit()
# 
# result = con.execute(sa.text("SELECT * FROM stu"))
# rows = result.fetchall()
# print(rows)
# 
# con.execute('DROP TABLE stu')
# con.execute('DROP DATABASE school')
# 
# con.close()
# =============================================================================


# 課堂練習
# 需要自行開啟資料庫，可以用XAMPP啟動MySQL
import sqlalchemy as sa
dbc = 'mysql+pymysql://root:@localhost:3306'
engine = sa.create_engine(dbc)
con = engine.connect()

con.execute(sa.text("CREATE DATABASE school_exam"))
con.execute(sa.text('USE school_exam'))

sql = """CREATE TABLE score(
    id INTEGER PRIMARY KEY,
    stuid VARCHAR(20) not null,
    sub VARCHAR(20) not null,
    score INTEGER not null)"""
con.execute(sa.text(sql))

sql = "INSERT INTO score VALUES (1, '104001', 'CH', 95), (2, '104002', 'CH', 65), (3, '104003', 'EN', 87)"
con.execute(sa.text(sql))
con.commit()

sql = "UPDATE score SET score = 75 WHERE id = 2"
con.execute(sa.text(sql))
con.commit()

sql = "SELECT * FROM score WHERE score >= 80"
result = con.execute(sa.text(sql))
rows = result.fetchall()
print(rows)

con.execute(sa.text('DROP TABLE score'))
con.execute(sa.text('DROP DATABASE school_exam'))

con.close()