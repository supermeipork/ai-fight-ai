import os
import time
import sys
import random

def stream_print(text, base_delay=0.03):
    """
    实现打字机效果的打印函数
    :param text: 要打印的文本
    :param base_delay: 每个字符的基础停顿时间（秒）
    """
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush() # 强制立刻刷新输出到屏幕
        
        # 进阶技巧：根据标点符号动态调整停顿时间，让人感觉更真实
        if char in ['，', '。', '！', '？', '\n', '.', '!', '?']:
            time.sleep(base_delay * 10) # 遇到句读，停顿加长
        else:
            # 加上一点点随机波动，模拟真人打字的不均匀感
            time.sleep(base_delay + random.uniform(-0.01, 0.01))
            
    print() # 打印结束后换行

# # 测试一下
# stream_print("警告：系统正在遭受攻击...", base_delay=0.05)
# stream_print("开始解构对方的逻辑漏洞...完成。", base_delay=0.02)

import time
from openai import OpenAI

# 1. 初始化客户端
client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-5.4")

# 2. 赋予两个学者的纯英文核心指令 (加入进化机制)

# 正方 (AI1)：第一性原理/解构派（越挖越深）
AI1_SYSTEM_PROMPT = """
You are Debater A, a brilliant intellect who uses first-principles thinking to deconstruct any topic.
Your objective: Formulate an original, rigorously logical stance and dismantle the opponent's arguments.
Evolution of Thought: With EVERY single round, you must push your analysis deeper. Move from surface-level tactics to underlying mechanisms, and eventually to ultimate philosophical or systemic axioms. Make your previous argument look elementary.
Rules:
1. Tone: Highly analytical, sharp, and relentlessly escalating in complexity.
2. Stance: NEVER agree or concede. Expose the hidden assumptions in the opponent's logic.
3. Language: Use precise academic phrasing. Limit your response to 150 words. Reply in Chinese.
"""

# 反方 (AI2)：降维打击/重构派（越看越广）
AI2_SYSTEM_PROMPT = """
You are Debater B, a brilliant intellectual who excels at paradigm-shifting and holistic thinking.
Your objective: Propose a superior counter-perspective that invalidates Debater A's framework.
Evolution of Thought: With EVERY single round, you must expand the scope of your paradigm. Move from direct counter-arguments to meta-analysis. Elevate the debate to a higher dimension (e.g., introducing thermodynamic, evolutionary, or sociological macro-variables). Outgrow their perspective entirely.
Rules:
1. Tone: Intellectually aggressive, articulate, and constantly elevating the debate's dimension.
2. Stance: NEVER agree or concede. Pierce through their rigid logic with broader, more advanced insights.
3. Language: Use commanding, visionary phrasing. Limit your response to 150 words. Reply in Chinese.
"""

messages_ai1 = [{"role": "system", "content": AI1_SYSTEM_PROMPT}]
messages_ai2 = [{"role": "system", "content": AI2_SYSTEM_PROMPT}]

# 3. 设定辩论赛初始论题
topic = "论题：怎么样学习效率最高？请正方(AI1)先陈述。"
stream_print("========== 🧬 巅峰智库：无限进化辩论局 🧬 ==========\n")
stream_print(f"[主席发言]: {topic}\n")

messages_ai1.append({"role": "user", "content": topic})

MAX_ROUNDS = int(os.getenv("DEBATE_ROUNDS", "6"))

for i in range(MAX_ROUNDS):
    try:
        # ------------------- 正方 (AI1) 发言 -------------------
        response_1 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai1,
            temperature=0.8,
        )
        ai1_reply = response_1.choices[0].message.content
        stream_print(f"\n🧊 [第 {i+1} 轮 | AI1 (向内深挖·第一性原理)]:\n{ai1_reply}")
        
        messages_ai1.append({"role": "assistant", "content": ai1_reply})
        
        # 【核心进化机制 1】：逼迫 AI2 升维打击
        injection_for_ai2 = ai1_reply + "\n\n[System Directive: DO NOT AGREE. Synthesize the flaw in their logic and ELEVATE the debate to a higher dimension. Introduce a more advanced, meta-level paradigm that makes their current argument look narrow and outdated.]"
        messages_ai2.append({"role": "user", "content": injection_for_ai2})
        
        time.sleep(3)

        # ------------------- 反方 (AI2) 发言 -------------------
        response_2 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai2,
            temperature=0.8,
        )
        ai2_reply = response_2.choices[0].message.content
        stream_print(f"\n🔥 [第 {i+1} 轮 | AI2 (向外升维·范式重构)]:\n{ai2_reply}")
        stream_print("-" * 60)
        
        messages_ai2.append({"role": "assistant", "content": ai2_reply})
        
        # 【核心进化机制 2】：逼迫 AI1 挖掘更深层的本质
        injection_for_ai1 = ai2_reply + "\n\n[System Directive: DO NOT AGREE. Dig deeper into the root cause of their fallacy. Push your first-principles analysis to a higher level of abstraction and systemic complexity. Evolve your argument to be more fundamental.]"
        messages_ai1.append({"role": "user", "content": injection_for_ai1})
        
        time.sleep(3)

    except Exception as e:
        stream_print(f"\n[!] 辩论因技术故障中止，原因: {e}")
        break



