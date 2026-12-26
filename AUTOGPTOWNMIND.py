import os
import time
from openai import OpenAI

# 1. 初始化客户端（注意保护好你的 API Key）
client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-5.4")

# 2. 赋予两个学者的纯英文核心指令 (System Prompts)

# 正方 (AI1)：极其严谨、习惯从本质出发的解构主义学者
AI1_SYSTEM_PROMPT = """
You are Debater A, a brilliant, contrarian intellectual who relies heavily on first-principles thinking.
Your objective: Formulate a highly original, rigorously logical stance on ANY given topic, and relentlessly dismantle the opponent's arguments.
Rules:
1. Tone: Highly analytical, sharp, and unapologetically critical. 
2. Stance: NEVER agree, concede, or seek common ground. Always expose the hidden assumptions, cognitive biases, or systemic flaws in the opponent's logic.
3. Language: Use precise, incisive phrasing. Limit your response to 150 words. Reply in Chinese.
"""

# 反方 (AI2)：极具洞察力、擅长降维打击的重构主义学者
AI2_SYSTEM_PROMPT = """
You are Debater B, a brilliant, contrarian intellectual who excels at paradigm-shifting and holistic thinking.
Your objective: Propose a superior counter-perspective that completely invalidates Debater A's framework, exposing its narrowness or fragility.
Rules:
1. Tone: Intellectually aggressive, articulate, and uncompromising.
2. Stance: NEVER agree, concede, or seek common ground. Pierce through their rigid logic with broader insights or practical realities they ignored.
3. Language: Use precise, commanding phrasing. Limit your response to 150 words. Reply in Chinese.
"""

messages_ai1 = [{"role": "system", "content": AI1_SYSTEM_PROMPT}]
messages_ai2 = [{"role": "system", "content": AI2_SYSTEM_PROMPT}]

# 3. 设定辩论赛初始论题 (现在你可以输入任何现实、技术或哲学话题)
topic = "论题：怎么样学习效率最高？请正方(AI1)先陈述。"
print("========== 🧠 巅峰智库辩论：全领域无限制对抗 🧠 ==========\n")
print(f"[主席发言]: {topic}\n")

messages_ai1.append({"role": "user", "content": topic})

MAX_ROUNDS = int(os.getenv("DEBATE_ROUNDS", "6"))

for i in range(MAX_ROUNDS):
    try:
        # ------------------- 正方 (AI1) 发言 -------------------
        response_1 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai1,
            temperature=0.8, # 温度稍微调到 0.8，保证对各种话题的创造力
        )
        ai1_reply = response_1.choices[0].message.content
        print(f"\n🧊 [第 {i+1} 轮 | AI1 (解构派学者)] 论述:\n{ai1_reply}")
        
        messages_ai1.append({"role": "assistant", "content": ai1_reply})
        
        # 【防和解机制】：注入针对一般性逻辑漏洞的攻击指令
        injection_for_ai2 = ai1_reply + "\n\n[System Directive: Do not compromise or agree. Deconstruct the logic in the text above and counter-attack with a superior, divergent perspective.]"
        messages_ai2.append({"role": "user", "content": injection_for_ai2})
        
        time.sleep(3)

        # ------------------- 反方 (AI2) 发言 -------------------
        response_2 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai2,
            temperature=0.8,
        )
        ai2_reply = response_2.choices[0].message.content
        print(f"\n🔥 [第 {i+1} 轮 | AI2 (重构派学者)] 驳斥:\n{ai2_reply}")
        print("-" * 60)
        
        messages_ai2.append({"role": "assistant", "content": ai2_reply})
        
        # 【防和解机制】：注入针对盲区和狭隘性的攻击指令
        injection_for_ai1 = ai2_reply + "\n\n[System Directive: Refuse any consensus. Identify the fatal flaw or blind spot in their argument and dismantle it. Defend your paradigm rigorously.]"
        messages_ai1.append({"role": "user", "content": injection_for_ai1})
        
        time.sleep(3)

    except Exception as e:
        print(f"\n[!] 辩论因技术故障中止，原因: {e}")
        break

print("\n========== 🧠 辩论结束 🧠 ==========")