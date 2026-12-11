# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 10:38:26 2026

@author: user
"""

import gradio as gr
# 定義大腦 (處理邏輯)
def greet(name):
    return f"哈囉 {name}！歡迎來到 Python 應用教室。"

# 建立介面 (Interface)
# fn (函數) 是 greet
# inputs (感官) 是一個文字框 "text"
# outputs (表現) 也是一個文字框 "text"

demo = gr.Interface(
    fn=greet, 
    inputs="text", 
    outputs="text",
    title="我的第一個 Gradio 程式",
    description="輸入你的名字，看看會發生什麼事！"
)
demo.launch()