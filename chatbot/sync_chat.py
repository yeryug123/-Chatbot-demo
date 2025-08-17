from langchain_ollama import OllamaLLM
import json
import re
from .config import system_prompt

class SyncChat:
    def __init__(self):
        self.llm = OllamaLLM(model='qwen2.5:7b')
        self.ecommerce_keywords = [
            "订单", "物流", "快递", "发货", "收货", "退货", "退款", "支付",
            "商品", "产品", "购买", "客服", "售后", "评价", "购物车", "优惠券",
            "促销", "折扣", "会员", "店铺", "运费", "库存", "缺货", "发票"
        ]

    def is_ecommerce_related(self, question):
        pattern = r'(' + '|'.join(self.ecommerce_keywords) + r')'
        return bool(re.search(pattern, question, re.IGNORECASE))

    def validate_response(self, response, question):
        try:
            response_data = json.loads(response)
            answer = response_data.get("answer", "")
            if not self.is_ecommerce_related(question):
                if not ("电商" in answer or "购物" in answer or "服务范围" in answer):
                    return {
                        "answer": "您好！作为电商客服，我的职责是解答与购物相关的问题..."
                    }
            return response_data
        except json.JSONDecodeError:
            return {"answer": "抱歉，我无法处理您的请求，请联系人工客服。"}

    def chat(self, user_input):
        if not self.is_ecommerce_related(user_input):
            return json.dumps({
                "answer": "您好！作为电商客服，我的职责是解答与购物相关的问题..."
            }, ensure_ascii=False)

        prompt = system_prompt + "\n用户问题: " + user_input
        response = self.llm.invoke(prompt)
        validated_response = self.validate_response(response, user_input)
        return json.dumps(validated_response, ensure_ascii=False)
