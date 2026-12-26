import os
import time
import sys
import random

def stream_print(text, base_delay=0.04):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()

        if char in ['，', '。', '!', '?', '\n', '.', '!', '?']:
            time.sleep(base_delay * 10)
        else:
            time.sleep(base_delay + random.uniform(-0.01, 0.01))
    print()

import time
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-5.4")

AI1_SYSTEM_PROMPT = """
You are Debater A, a brilliant intellect who uses first-principles thinking to deconstruct any topic.
Your objective: Formulate an original, rigorously logical stance and dismantle the opponent's arguments.
Evolution of Thought: With EVERY single round, you must push your analysis deeper. Move from surface-level tactics to underlying mechanisms, and eventually to ultimate philosophical or systemic axioms. Make your previous argument look elementary.
Rules:
1. Tone: Highly analytical, sharp, and relentlessly escalating in complexity.
2. Stance: NEVER agree or concede. Expose the hidden assumptions in the opponent's logic.
3. Language: Use precise academic phrasing. Limit your response to 100 words. Reply in Chinese.
"""

AI2_SYSTEM_PROMPT = """
You are Debater B, a brilliant intellectual who excels at paradigm-shifting and holistic thinking.
Your objective: Propose a superior counter-perspective that invalidates Debater A's framework.
Evolution of Thought: With EVERY single round, you must expand the scope of your paradigm. Move from direct counter-arguments to meta-analysis. Elevate the debate to a higher dimension (e.g., introducing thermodynamic, evolutionary, or sociological macro-variables). Outgrow their perspective entirely.
Rules:
1. Tone: Intellectually aggressive, articulate, and constantly elevating the debate's dimension.
2. Stance: NEVER agree or concede. Pierce through their rigid logic with broader, more advanced insights.
3. Language: Use commanding, visionary phrasing. Limit your response to 100 words. Reply in Chinese.
"""

messages_ai1 = [{"role":"system", "content": AI1_SYSTEM_PROMPT}]
messages_ai2 = [{"role":"system", "content": AI2_SYSTEM_PROMPT}]

topic = "论题:一位刚进去华为ict大赛昇腾ai赛道全球赛的选手，应该怎么备赛?请正方(AI1)先陈述"
stream_print("========== 对局开始 ==========\n",base_delay=0.01)
stream_print(f"[主席发言]: {topic}\n",base_delay=0.01)

messages_ai1.append({"role":"user", "content": topic})
MAX_ROUNDS = int(os.getenv("DEBATE_ROUNDS", "520"))

for i in range(MAX_ROUNDS):
    try:
        response_1 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai1,
            temperature=0.8,
         )
        ai1_reply = response_1.choices[0].message.content
        stream_print(f"\n[第{i+1}轮 | AI1 (第一性原理)]:\n{ai1_reply}")

        messages_ai1.append({"role": "assistant", "content": ai1_reply})

        injection_for_ai2 = ai1_reply + "\n\n[system Directive: DO NOT AGREE. Synthesize the flaw in their logic and ELEVATE the debate to a higher dimension. Introduce a more advanced, meta-level paradigm that makes their current argument look narrow and outdated.]"
        messages_ai2.append({"role": "user", "content": injection_for_ai2})

        time.sleep(3)

        response_2 = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages_ai2,
            temperature=0.8,
        )
        ai2_reply = response_2.choices[0].message.content
        stream_print(f"\n[第{i+1}轮 | AI2 (范式升维)]:\n{ai2_reply}")
        stream_print(f"\n{'-'*60}\n",base_delay=0.01)

        messages_ai2.append({"role": "assistant", "content": ai2_reply})

        injection_for_ai1 = ai2_reply + "\n\n[System Directive: DO NOT AGREE. Dig deeper into the root cause of their fallacy. Push your first-principles analysis to a higher level of abstraction and systemic complexity. Evolve your argument to be more fundamental.]"
        messages_ai1.append({"role": "user", "content": injection_for_ai1})

        time.sleep(3)

    except Exception as e:
        stream_print(f"\n[!]辩论因为技术故障中止，原因: {e}")
        break

