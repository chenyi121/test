import os
import openai
from linebot import LineBotApi
from linebot.models import TextSendMessage

# -------------------------------
# 讀取環境變數
# -------------------------------
LINE_CHANNEL_ACCESS_TOKEN = os.getenv('LINE_CHANNEL_ACCESS_TOKEN')
USER_ID = os.getenv('USER_ID')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

print('LINE_CHANNEL_ACCESS_TOKEN:', '已設定' if LINE_CHANNEL_ACCESS_TOKEN else '未設定')
print('USER_ID:', USER_ID if USER_ID else '未設定')
print('OPENAI_API_KEY:', '已設定' if OPENAI_API_KEY else '未設定')

# -------------------------------
# 測試 LINE 推播
# -------------------------------
if LINE_CHANNEL_ACCESS_TOKEN and USER_ID:
    line_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
    try:
        line_api.push_message(USER_ID, TextSendMessage(text="✅ LINE 推播測試成功！"))
        print("LINE 推播成功")
    except Exception as e:
        print("LINE 推播失敗:", e)
else:
    print("LINE 測試跳過，請先設定 TOKEN 與 USER_ID")

# -------------------------------
# 測試 OpenAI API
# -------------------------------
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role":"user","content":"請簡單說『HELLO WORLD』"}],
            max_tokens=20
        )
        print("OpenAI 測試成功:", response.choices[0].message['content'].strip())
    except Exception as e:
        print("OpenAI API 呼叫失敗:", e)
else:
    print("OpenAI 測試跳過，請先設定 OPENAI_API_KEY")