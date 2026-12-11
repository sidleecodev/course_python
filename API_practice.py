# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 09:05:23 2026

@author: user
"""

from io import BytesIO
from PIL import Image
import requests

try:
    choice = input('請輸入狗或貓: ').strip()

    # 1. 取得 API 回傳的圖片網址
    if choice == '狗':
        response = requests.get('https://dog.ceo/api/breeds/image/random')
        img_url = response.json()['message']
    elif choice == '貓':
        # 補上完整的 Cat API 路徑
        response = requests.get('https://api.thecatapi.com/v1/images/search')
        img_url = response.json()[0]['url']
    else:
        print('輸入錯誤，請輸入「狗」或「貓」')
        img_url = None  # 標記為無效網址，不強制結束程式

    # 2. 只有在成功取得網址時，才下載並顯示圖片
    if img_url:
        img_response = requests.get(img_url)
        img = Image.open(BytesIO(img_response.content))
        img.show()

except Exception as e:
    print(f'發生錯誤: {e}')