# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 10:46:17 2026

@author: user
"""

# 課堂範例
# 需要自行開啟資料庫，可以用XAMPP啟動MySQL

import requests
import pandas as pd
import datetime
import pymysql
import sqlalchemy as sa
import pandas as pd
import matplotlib.pyplot as plt
from pylab import mpl

MYSQL_HOST = 'localhost'
MYSQL_DB = 'ubike'
MYSQL_USER = 'root'
MYSQL_PASS = ''
mpl.rcParams['font.sans-serif'] = ['SimSun']

dbc = 'mysql+pymysql://root:@localhost:3306'
engine = sa.create_engine(dbc)
con = engine.connect()

con.execute(sa.text("CREATE DATABASE IF NOT EXISTS ubike"))
con.execute(sa.text('USE ubike'))

sql = """CREATE TABLE IF NOT EXISTS ubike(
    datetime DATETIME NOT NULL,
    sno TEXT NOT NULL,
    sna VARCHAR(50) NOT NULL,
    sarea VARCHAR(20) NOT NULL,
    ar VARCHAR(100) NOT NULL,
    lat TEXT NOT NULL,
    lng TEXT NOT NULL,
    sbi INT NOT NULL,
    bemp INT NOT NULL)ENGINE = InnoDB DEFAULT CHARSET = utf8"""
con.execute(sa.text(sql))

# 連線資料庫
def connect_mysql():
    global connect, cursor
    connect = pymysql.connect(host = MYSQL_HOST, db = MYSQL_DB, user = MYSQL_USER, password = MYSQL_PASS, charset = 'utf8', use_unicode = True)
    cursor = connect.cursor()
    
def get_ubike_history():
    url = 'https://tcgbusfs.blob.core.windows.net/blobyoubike/YouBikeTP.json'
    r = requests.get(url)
    data = r.json()
    data2 = data["retVal"]
    return transform(data2)

# 轉換日期
def transform_date(date):
    y, m, d, h, mi, s = date[:4], date[4:6], date[6:8], date[8:10], date[10:12], date[12:14]
    return y + '/' + m + '/' + d + '/' + h + '/' + mi + '/' + s

def transform_data(data):
    data2 = []
    data2.append(datetime.datetime.strptime(transform_date(data['mday']), '%Y/%m/%d/%H/%M/%S'))
    data2.append(data['sno'])
    data2.append(data['sna'])
    data2.append(data['sarea'])
    data2.append(data['ar'])
    data2.append(float(data['lat']))
    data2.append(float(data['lng']))
    data2.append(int(data['sbi']))
    data2.append(int(data['bemp']))
    return data2

# 只取台北101附近YouBike站點
def transform(data):
    list1 = ['0006', '0007', '0008']
    return [transform_data(data[d]) for d in list1]

def fetch_data():
    data = get_ubike_history()
    # 取出每一個測站的資料
    for item in data:
        selectsql = "select * from ubike where datetime = '%s' and sno = '%s'" %(item[0], item[1])
        print(selectsql)
        cursor.execute(selectsql)
        ret = cursor.fetchone()
        # 如果從資料庫取不出資料(表示資料庫裡沒有對應資料)，就把前面抓取到的資料寫進資料庫
        if not ret:
            insertsql = "INSERT INTO ubike (datetime, sno, sna, sarea, ar, lat, lng, sbi, bemp) \
                VALUES ('%s','%s','%s','%s','%s','%s','%s','%d','%d')" %(item[0],item[1],item[2],item[3],item[4],item[5],item[6],item[7],item[8],)
            print(insertsql)
            cursor.execute(insertsql)
    connect.commit()

    selectsql = "select sno, sna, sbi, bemp from ubike where sno = '0006' order by datetime"
    cursor.execute(selectsql)
    ret = cursor.fetchall()
    s = pd.DataFrame(list(ret), columns=['編號','站名','剩餘車數','空位數'])
    s['流水號']=[x for x in range(len(s))]
    ax = s.plot.line(x='流水號', y='剩餘車數', color='DarkBlue', label='剩餘車數')
    s.plot.line(x='流水號', y='空位數', color='LightGreen', label='空位數', ax=ax)
    plt.show()
    
connect_mysql()
fetch_data()


def create_df():
    s = pd.DataFrame(get_ubike_history())
    s.columns = ['datetime', 'sno', 'sna', 'sarea', 'ar', 'lat', 'lng', 'sbi', 'bemp']
    return s

result = create_df()
print(result)
print(result[(result.lat > 25.032) & (result.lat < 25.036) & (result.lng > 121.562) & (result.lng < 121.566) & (result.sarea == "信義區")])
print(result[(result.bemp == 0) | (result.sbi < 3)])


