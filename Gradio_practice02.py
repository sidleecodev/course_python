# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 11:07:49 2026

@author: user
"""

import gradio as gr
import pyttsx3  # 用於將文字轉換為語音

def text_to_speech(text):
    engine = pyttsx3.init()
    engine.save_to_file(text, 'output.mp3')  # 儲存語音為 mp3 檔
    engine.runAndWait()
    return 'output.mp3'  # 回傳 mp3 檔案路徑

# 創建 Gradio 介面，設置輸入為文字，輸出為語音檔案
iface = gr.Interface(fn=text_to_speech, inputs="text", outputs="audio")

# 啟動介面
iface.launch(share=True)
