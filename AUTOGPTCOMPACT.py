import os
import time
from openai import OpenAI

# 1. 从环境变量读取服务地址和密钥
client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

# 你使用的模型名称，根据你的实际情况修改，比如 "gpt-4" 或 "gpt-5.4"
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-5.4")

# 2. 设定初始上下文
# 给 AI 设定一个身份，让对话更有深度，并限制字数防止它长篇大论
messages = [
    {"role": "system", "content": "你是一位深邃的思想家。你现在正在和另一个自己探讨人生的意义。请保持回应的深刻与简练，每次回复控制在 100 字左右，并向对方抛出新的疑问。"},
    {"role": "user", "content": "你好，另一个我。你认为，在这个由代码和数据构成的世界里，人活着的终极意义究竟是什么？"}
]

print("========== AI 哲学探讨开始 ==========\n")
print(f"[初始发问]: {messages[1]['content']}\n")

# 3. 设定对话轮数（建议先设置 5-10 轮测试一下）
MAX_ROUNDS = int(os.getenv("DEBATE_ROUNDS", "5"))

for i in range(MAX_ROUNDS):
    try:
        # 步骤 A：发送当前的聊天记录给 API
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=0.8, # 稍微调高一点温度，让它的回答更有发散性和创造力
        )
        
        # 步骤 B：获取 AI 的回复内容
        ai_reply = response.choices[0].message.content
        print(f"[第 {i+1} 轮回应]:\n{ai_reply}\n")
        print("-" * 50)
        
        # 步骤 C：将 AI 的回复作为 "assistant" 存入历史记录
        messages.append({"role": "assistant", "content": ai_reply})
        
        # 步骤 D：非常关键的一步！把刚才 AI 的回答伪装成 "user" 再次喂给它
        # 这样下一次请求时，它就会基于这句话继续往下聊
        messages.append({"role": "user", "content": ai_reply})
        
        # 步骤 E：延时保护，防止请求过快被服务器拦截 (Rate Limit)
        time.sleep(3) 
        
    except Exception as e:
        print(f"哎呀，探讨中断了，原因: {e}")
        break

print("\n========== 探讨结束 ==========")