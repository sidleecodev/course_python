# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 13:12:54 2026

@author: user
"""

# =============================================================================
# from google import genai
# # 設定 API Key
# GOOGLE_API_KEY = "AQ.Ab8RN6Jp8Ereci3_917SWsIapV32E1_RomYa-UVcYm4oiaPKrg"
# # 1. 建立 Client (客戶端)
# client = genai.Client(api_key=GOOGLE_API_KEY)
# # 2. 發送訊息 (model: 使用 gemini-2.5-flash / contents: 你的問題)
# print("正在發送訊息給 Gemini...")
# try:
#     response = client.models.generate_content(
#     model="gemini-3.5-flash-lite",
#     contents="用一句話解釋什麼是生成式 AI？"
#     )
#     # 3. 印出結果
#     print("-" * 20)
#     print(response.text)
#     
# except Exception as e:
#     print(f"發生錯誤: {e}")
#     print("-" * 20)
#     print("正在嘗試列出帳號可用的模型...")
#     try:
#         for m in client.models.list():
#             if "gemini" in m.name:
#                 print(m.name)
#     except:
#         pass
#     
# =============================================================================

# =============================================================================
# 賦予AI人設
#
# from google import genai
# from google.genai import types # 引入型別設定
# GOOGLE_API_KEY = "AQ.Ab8RN6Jp8Ereci3_917SWsIapV32E1_RomYa-UVcYm4oiaPKrg"
# client = genai.Client(api_key=GOOGLE_API_KEY)
# # 設定人設
# instruction = "你是一個講話很酸、很愛諷刺人的 AI 助手。不管使用者問什麼，你都要用嘲諷的語氣回答。"
# # 發送請求時帶入 config
# try:
#     response = client.models.generate_content(
#         model="gemini-3.5-flash-lite",
#         contents="今天天氣真好，適合出去玩嗎？",
#         config=types.GenerateContentConfig(
#             system_instruction=instruction
#         )
#     )
#     print(response.text)
# except Exception as e:
#     print(f"錯誤: {e}")
# =============================================================================


# =============================================================================
# 打造 WebApp(Gradio整合)
# from google import genai
# import gradio as gr
# # 1. 設定 Client
# GOOGLE_API_KEY = "AQ.Ab8RN6Jp8Ereci3_917SWsIapV32E1_RomYa-UVcYm4oiaPKrg"
# client = genai.Client(api_key=GOOGLE_API_KEY)
# # 2. 定義核心函式
# def ask_gemini(message):
#     try:
#         response = client.models.generate_content(
#             model="gemini-3.5-flash-lite",
#             contents=message
#         )
#         return response.text
#     except Exception as e:
#         return f"發生錯誤：{str(e)}"
# # 3. 建立介面
# iface = gr.Interface(
# fn=ask_gemini,
# inputs="text",
# outputs="text",
# title="我的 AI 助理",
# description="輸入問題，Gemini 會回答你！"
# )
# # 啟動網頁伺服器
# iface.launch()
# =============================================================================


from google import genai
import gradio as gr
GOOGLE_API_KEY = "AQ.Ab8RN6Jp8Ereci3_917SWsIapV32E1_RomYa-UVcYm4oiaPKrg"
client = genai.Client(api_key=GOOGLE_API_KEY)
# 建立具有記憶功能的對話 Session
chat_session = client.chats.create(model="gemini-3.5-flash-lite")
# Gradio ChatInterface 會自動傳入 message (當前訊息) 與 history (歷史紀錄)
def chat_with_gemini(message, history):
    try:
        response = chat_session.send_message(message)
        return response.text
    except Exception as e:
        return f"發生錯誤：{str(e)}"
# 建立聊天室介面
demo = gr.ChatInterface(
    fn=chat_with_gemini,
    title="Gemini 多輪對話機器人",
    description="試著連續問問題，我會記得我們剛才聊過什麼！"
)
demo.launch()
