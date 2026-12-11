# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 10:38:26 2026

@author: user
"""

import gradio as gr
import requests

# 1. 定義大腦（處理邏輯）
def get_pet(choice):
    if choice == '狗':
        response = requests.get('https://dog.ceo/api/breeds/image/random')
        img_url = response.json()['message']
    elif choice == '貓':
        # 補上完整的 Cat API 路徑
        response = requests.get('https://api.thecatapi.com/v1/images/search')
        img_url = response.json()[0]['url']

    return img_url

# 2. 建立介面
demo = gr.Interface(
    fn=get_pet, 
    inputs=gr.Dropdown(['狗', '貓'], value='貓', label='請選擇動物'), 
    outputs=gr.Image(label='萌寵圖片'),
    title="萌寵產生器",
    description="選擇狗或貓，隨機產生一張圖片！"
)

# 3. 啟動介面
demo.launch()