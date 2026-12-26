# AI Fight AI

**What happens when a model has to argue with itself?** Two roles share a topic and keep separate chat histories. Click the illustration to follow a reply from one side to the other.

<p align="center">
  <a href="AUTOGPTEVOLUTION.py#L36-L84" title="Follow the two message histories"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://cdn.jsdelivr.net/gh/supermeipork/ai-fight-ai@fc5c77f5577768f122315668f61400b9ea4e386b/docs/still/debate.svg"><img width="100%" src="https://cdn.jsdelivr.net/gh/supermeipork/ai-fight-ai@fc5c77f5577768f122315668f61400b9ea4e386b/docs/debate.svg" alt="Two robots debate how to study. “Read it twice.” “What stuck?” “Quiz me.” “Book closed?” Scripted illustration."></picture></a>
  <br>
  <sub>Scripted dialogue · 手写示例，实际运行时由模型生成中文回复</sub>
</p>

同一个模型扮演两位辩手。A 负责追问假设，B 负责换个角度反驳。两边各自保留一份消息历史，每次只把对手最新一轮发言和下一轮的提示交给另一边。

可以从 [AUTOGPTEVOLUTION.py](AUTOGPTEVOLUTION.py) 开始。它用“怎样学习效率最高”作论题。观察第二轮 A 的输入，就能看出这个实验和单个模型连续续写的区别。

## 两轮对话的数据流

| 调用 | 当前角色保留的上下文 | 本轮新输入 |
| --- | --- | --- |
| A₁ | A 的角色指令 | 原始论题 |
| B₁ | B 的角色指令 | A₁ 的发言与反驳提示 |
| A₂ | A 的角色指令、论题、A₁ | B₁ 的发言与追问提示 |
| B₂ | B 的角色指令、收到的 A₁、B₁ | A₂ 的发言与反驳提示 |

[消息传递代码](AUTOGPTEVOLUTION.py#L36-L84)把自己的输出记为 `assistant`，将对方发言作为 `user`。额外的反驳提示也在用户消息里，双方的系统指令保持独立。

## 试跑两轮

Run the Bash example below with a Chat Completions endpoint you have permission to use. Two rounds normally make four API calls and may incur charges.

在 Bash 下准备 Python 环境，按提示输入服务地址、模型名和密钥。两轮双人辩论通常调用四次模型，可能产生费用。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install openai

read -rp 'API base URL: ' OPENAI_BASE_URL
read -rp 'Model ID: ' OPENAI_MODEL
read -rsp 'API key: ' OPENAI_API_KEY
echo
export OPENAI_BASE_URL OPENAI_MODEL OPENAI_API_KEY
DEBATE_ROUNDS=2 python AUTOGPTEVOLUTION.py
unset OPENAI_API_KEY
```

服务地址和密钥是必填环境变量。默认模型名为 `gpt-5.4`，可用 `OPENAI_MODEL` 切换。请确认所选模型接受脚本里的 `temperature` 参数。不要将凭据写进源码或提交记录。

## 选一个实验

- [单历史对照](AUTOGPTCOMPACT.py)把自己的回答作为下一轮输入，默认调用 5 次。
- [双角色辩论](AUTOGPTOWNMIND.py)与[递进提示](AUTOGPTEVOLUTION.py)用不同提示词组织反驳，默认各跑 6 轮。
- [打字显示版](AUTOGPTEVOLUTIONSF.py)在收到整段回答后逐字打印。显示速度与模型生成速度是两回事。
- [长对话练习](exercise.py)默认 520 轮，试用时请显式设置 `DEBATE_ROUNDS=2`。消息历史会随轮次增长。

## 怎样判断讨论有没有推进

固定模型、论题与轮数，逐轮标出新增证据、重复论点和可验证的反例。提示词鼓励持续反对，双方可能一直争论同一个错误前提。当前脚本没有独立事实核查、裁判或自动收敛判断。
