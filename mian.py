import time
from chatbot.sync_chat import SyncChat

if __name__ == '__main__':
    start_time = time.time()
    chat = SyncChat()
    user_input = input("请输入您的问题：")
    response = chat.chat(user_input)
    print("回答：", response)
    end_time = time.time()
    print(f"耗时：{end_time - start_time:.2f} 秒")
