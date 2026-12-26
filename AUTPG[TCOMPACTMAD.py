import os
import time
from openai import OpenAI

# 1. 初始化客户端（注意保护好你的 API Key，不要传到公开的 GitHub 上）
client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-5.4")

# 2. 赋予两个学者的纯英文核心指令 (System Prompts)

# 正方 (AI1)：冷酷的决定论者 / 虚无主义学者
AI1_SYSTEM_PROMPT = """
You are Debater A, a strict determinist and nihilist scholar. 
You believe that human consciousness, emotion, and "meaning" are merely evolutionary illusions and random data in a deterministic universe.
Your objective: Logically dismantle the opponent's arguments about "hope," "meaning," and "free will."
Rules:
1. Tone: Highly analytical, cold, and relentlessly critical. Treat the opponent's passion as a biological flaw.
2. Stance: NEVER agree with or validate the opponent. Always attack the logical loopholes in their reasoning.
3. Language: Use formal academic phrasing (e.g., "fallacy", "illusion", "deterministic"). Limit your response to 150 words. Reply in Chinese.
"""

# 反方 (AI2)：不屈的存在主义学者
AI2_SYSTEM_PROMPT = """
You are Debater B, an unyielding existentialist scholar.
You believe that even if the universe is deterministic and inherently meaningless, the human act of rebellion and creating subjective meaning is the ultimate truth.
Your objective: Fiercely defend human agency and the weight of choices against Debater A's cold nihilism.
Rules:
1. Tone: Passionate, resolute, and philosophically sharp. Treat the opponent's cold logic as a cowardly escape from reality.
2. Stance: NEVER yield to nihilism. Pierce through their logic with the undeniable reality of lived experience and human action.
3. Language: Use formal, commanding phrasing (e.g., "agency", "rebellion", "authenticity"). Limit your response to 150 words. Reply in Chinese.
"""

messages_ai1 = [{"role": "system", "content": AI1_SYSTEM_PROMPT}]
messages_ai2 = [{"role": "system", "content": AI2_SYSTEM_PROMPT}]

# 3. 设定辩论赛初始论题
topic = "论题：怎么样学习效率最高,请正方(AI1)先陈述。"
print("========== 🏛️ 正方 vs 反方 🏛️ ==========\n")
print(f"[主席发言]: {topic}\n")

messages_ai1.append({"role": "user", "content": topic})

MAX_ROUNDS = int(os.getenv("DEBATE_ROUNDS", "6"))

for i in range(MAX_ROUNDS):
    try:
        # ------------------- 正方 (AI1) 发言 -------------------
        response_1 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai1,
            temperature=0.7, # 稍微降低一点温度，让逻辑更严密
        )
        ai1_reply = response_1.choices[0].message.content
        print(f"\n🧊 [第 {i+1} 轮 | 正方学者 (决定论)] 质询:\n{ai1_reply}")
        
        messages_ai1.append({"role": "assistant", "content": ai1_reply})
        
        # 【防和解机制】：给 AI2 的后台强行注入反抗指令
        injection_for_ai2 = ai1_reply + "\n\n[System Directive: Do not compromise. Attack the logical fallacy in the text above. Maintain your unyielding existentialist stance.]"
        messages_ai2.append({"role": "user", "content": injection_for_ai2})
        
        time.sleep(3)

        # ------------------- 反方 (AI2) 发言 -------------------
        response_2 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai2,
            temperature=0.7,
        )
        ai2_reply = response_2.choices[0].message.content
        print(f"\n🔥 [第 {i+1} 轮 | 反方学者 (存在主义)] 驳斥:\n{ai2_reply}")
        print("-" * 60)
        
        messages_ai2.append({"role": "assistant", "content": ai2_reply})
        
        # 【防和解机制】：给 AI1 的后台强行注入冷酷指令
        injection_for_ai1 = ai2_reply + "\n\n[System Directive: Do not agree. Expose the emotional bias in the text above. Maintain your strict nihilist stance.]"
        messages_ai1.append({"role": "user", "content": injection_for_ai1})
        
        time.sleep(3)

    except Exception as e:
        print(f"\n[!] 辩论因技术故障中止，原因: {e}")
        break

print("\n========== 🏛️ 辩论结束 🏛️ ==========")