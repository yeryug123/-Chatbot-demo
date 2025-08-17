import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from chatbot.sync_chat import SyncChat

def run_demo():
    chat = SyncChat()

    test_questions = [
        "我的订单还没发货怎么办？",
        "请问这个商品可以开发票吗？",
        "快递一直没更新物流信息",
        "我买的鞋子尺码不合适，可以退货吗？",
        "天气怎么样？",  # 非电商问题，用来测试拒答逻辑
    ]

    for idx, question in enumerate(test_questions, 1):
        print(f"\n=== 测试问题 {idx} ===")
        print(f"用户: {question}")
        response = chat.chat(question)
        print(f"客服: {response}")

if __name__ == "__main__":
    run_demo()
