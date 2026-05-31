
import os
import json
import time
from datetime import datetime
from pathlib import Path
from openai import OpenAI

# ========== 配置 (不用改) ==========
API_KEY = "sk-1c5af06e4a284b8cb442fe8e5072ae9d"
BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
MODEL_NAME = "qwen3-32b"
# 严格设为0，禁止模型自由发挥、脑补外部知识
TEMPERATURE = 0.0

# ========== 路径配置 ==========
PROJECT_DIR = Path(__file__).parent
PROMPT_FILE = PROJECT_DIR / "prompts" / "prior_knowledge.md"
LOGS_DIR = PROJECT_DIR / "logs"
OUTPUTS_DIR = PROJECT_DIR / "outputs"
CONVERSATION_LOG_FILE = LOGS_DIR / "conversation_log.json"

# 4个迭代固定名称（严格按PDF）
ITERATION_TITLES = [
    "Establishing an Overall System Structure",
    "Identifying Structures to Support Primary Functionality",
    "Addressing Reliability and Availability Quality Attributes",
    "Addressing Development and Operations"
]

# 每个迭代固定用户提示词（严格按PDF，无自编任务）
ITERATION_PROMPT_TPL = """Please complete Iteration {num}: {title} for Hotel Pricing System using ADD 3.0 methodology.

Rules:
1. Strictly only use the provided prior knowledge, no external knowledge.
2. Do not add extra requirements, do not make up examples.
3. Follow ADD 3.0 seven steps strictly.
4. Use Mermaid for all architecture diagrams.
5. Output all content in English following the assignment report structure."""

# ========== 工具函数 ==========
def load_prior_knowledge() -> str:
    with open(PROMPT_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()

def load_conversation_log() -> list:
    if CONVERSATION_LOG_FILE.exists():
        with open(CONVERSATION_LOG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_conversation_log(log: list):
    with open(CONVERSATION_LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

def save_iteration_output(iteration_num: int, output: str):
    OUTPUTS_DIR.mkdir(exist_ok=True)
    out_file = OUTPUTS_DIR / f"iteration_{iteration_num}_output.md"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(output)

def log_interaction(log: list, role: str, content: str, timestamp: str = None):
    if timestamp is None:
        timestamp = datetime.now().isoformat()
    log.append({
        "timestamp": timestamp,
        "role": role,
        "content": content
    })

def call_qwen(client: OpenAI, system_content: str, messages: list, user_prompt: str) -> str:
    full_messages = [{"role": "system", "content": system_content}]
    full_messages.extend(messages)
    full_messages.append({"role": "user", "content": user_prompt})

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=full_messages,
        temperature=TEMPERATURE,
        max_tokens=16000,
        # 👇 核心修复：用 extra_body 包裹专属参数
        extra_body={"enable_thinking": False}
    )
    return response.choices[0].message.content

def main():
    # 创建文件夹
    LOGS_DIR.mkdir(exist_ok=True)
    OUTPUTS_DIR.mkdir(exist_ok=True)

    print("=" * 60)
    print("Assignment 2 - Direct LLM (PDF Full Compliance)")
    print("Hotel Pricing System ADD 3.0 Design")
    print("=" * 60)

    # 初始化客户端
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    print(f"Model: {MODEL_NAME}, Temperature: {TEMPERATURE} (strict mode)")

    # 加载PDF先验知识作为系统提示
    system_content = load_prior_knowledge()
    print("Loaded official prior knowledge from PDF successfully")

    # 加载对话日志
    conversation_log = load_conversation_log()
    log_interaction(conversation_log, "system", system_content)

    # 历史对话上下文
    messages = []

    # 运行4个迭代
    for idx, title in enumerate(ITERATION_TITLES, 1):
        print(f"\n===== Start Iteration {idx}: {title} =====")
        user_prompt = ITERATION_PROMPT_TPL.format(num=idx, title=title)

        # 记录用户prompt
        ts = datetime.now().isoformat()
        log_interaction(conversation_log, "user", user_prompt, ts)

        # 调用模型
        start = time.time()
        resp = call_qwen(client, system_content, messages, user_prompt)
        cost = time.time() - start

        print(f"Iteration {idx} finished, time cost: {cost:.2f}s")

        # 记录模型回复
        log_interaction(conversation_log, "assistant", resp)
        # 保存迭代输出
        save_iteration_output(idx, resp)
        # 保存对话日志
        save_conversation_log(conversation_log)
        # 维护上下文
        messages.append({"role": "user", "content": user_prompt})
        messages.append({"role": "assistant", "content": resp})

    print("\n" + "=" * 60)
    print("All 4 iterations completed! Fully compliant with PDF rules.")
    print("=" * 60)

if __name__ == "__main__":
    main()