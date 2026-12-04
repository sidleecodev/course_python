# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 13:23:47 2026

@author: user
"""

# 抓取Youbike 2.0資訊
# 需要自行開啟資料庫，可以用XAMPP啟動MySQL

import requests
import pymysql
import datetime
import time
import pandas as pd
import matplotlib.pyplot as plt

MYSQL_HOST = 'localhost'
MYSQL_DB = 'ubike'
MYSQL_USER = 'root'
MYSQL_PASS = ''  


def connect_mysql():  # 連線資料庫
    global connect, cursor

    connect = pymysql.connect(
        host=MYSQL_HOST,
        db=MYSQL_DB,
        user=MYSQL_USER,
        password=MYSQL_PASS,
        charset='utf8mb4'
    )

    cursor = connect.cursor()


def get_ubike_history():
    # 新版 YouBike 2.0 網址
    url = 'https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json'
    r = requests.get(url)
    data = r.json()

    return transform(data)  # 進行資料格式轉換


def transform_data(data):
    data2 = []

    # 對應 item[0] ~ item[8]，順序與資料表欄位完全一致
    data2.append(datetime.datetime.strptime(data['mday'], '%Y-%m-%d %H:%M:%S'))
    data2.append(data['sno'])                         # item[1]: sno 站點代號
    data2.append(data['sna'])                         # item[2]: sna 場站名稱（中文）
    data2.append(data['sarea'])                       # item[3]: sarea 場站區域（中文）
    data2.append(data['ar'])                          # item[4]: ar 地址（中文）
    data2.append(float(data['latitude']))             # item[5]: lat 緯度
    data2.append(float(data['longitude']))            # item[6]: lng 經度
    data2.append(int(data['available_rent_bikes']))   # item[7]: sbi 車輛數
    data2.append(int(data['available_return_bikes'])) # item[8]: bemp 空位數

    return data2


def transform(data):
    list1 = ['500101005', '500101006', '500101007']

    return [transform_data(d) for d in data if d['sno'] in list1]


def fetch_data():
    data = get_ubike_history()

    for item in data:  # 取出每一個測站的資料

        selectsql = "select * from ubike where datetime = '%s' and sno = '%s'" % (
            item[0], item[1]
        )

        print(selectsql)
        cursor.execute(selectsql)  # 執行查詢的 SQL
        ret = cursor.fetchone()    # 如果有取出第一筆資料

        if not ret:  # 不在資料庫

            # 防止站名或地址中出現單引號導致 SQL 語法錯誤
            sna = str(item[2]).replace("'", "''")
            sarea = str(item[3]).replace("'", "''")
            ar = str(item[4]).replace("'", "''")

            insertsql = "INSERT INTO ubike (datetime, sno, sna, sarea, ar, lat, lng, sbi, bemp) \
                VALUES ('%s', '%s', '%s', '%s', '%s', '%s', '%s', '%d', '%d')" % (
                item[0], item[1], sna, sarea, ar,
                item[5], item[6], item[7], item[8]
            )  # 插入資料庫的 SQL

            print(insertsql)
            cursor.execute(insertsql)  # 插入資料庫
            connect.commit()  # 插入時需要呼叫 commit，才會修改資料庫

    selectsql = "select sno, sna, sbi, bemp from ubike where sno = '500101006' order by datetime"
    cursor.execute(selectsql)
    ret = cursor.fetchall()
    s = pd.DataFrame(list(ret), columns=['編號','站名','剩餘車數','空位數'])
    s['流水號']=[x for x in range(len(s))]
    ax = s.plot.line(x='流水號', y='剩餘車數', color='DarkBlue', label='剩餘車數')
    s.plot.line(x='流水號', y='空位數', color='LightGreen', label='空位數', ax=ax)
    plt.show()

connect_mysql()

for i in range(10):

    print(f"\n=== 第 {i + 1} / 10 次執行 ({datetime.datetime.now().strftime('%H:%M:%S')}) ===")

    try:
        # 確保長時間等待時 MySQL 連線保持暢通
        connect.ping(reconnect=True)
        fetch_data()

    except Exception as e:
        print(f"執行發生錯誤: {e}")

    # 第 10 次執行完畢後直接結束，不需再等 3 分鐘
    if i < 9:
        print("等待 3 分鐘後執行下一次...")
        time.sleep(180)

cursor.close()
connect.close()

print("\n全部 10 次執行完成，已關閉資料庫連線！")

