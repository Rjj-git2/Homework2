# Assignment 2 - Direct LLM

本项目用于生成 **Hotel Pricing System** 的软件架构设计报告。程序基于 **ADD 3.0（Attribute-Driven Design）方法**，通过 OpenAI-compatible API 调用阿里云 DashScope 的 `qwen3-32b` 模型，按照 4 个固定迭代步骤生成 Markdown 格式的架构设计输出。

## 项目功能

程序会自动完成以下工作：

1. 读取 `prompts/prior_knowledge.md` 中的课程/作业先验知识。
2. 将该文件内容作为系统提示词，限制模型只使用提供的材料。
3. 按顺序执行 4 个 ADD 3.0 设计迭代。
4. 为每个迭代生成一份 Markdown 输出文件。
5. 将完整对话过程保存到 `logs/conversation_log.json`。

4 个迭代分别是：

| 迭代 | 主题 |
|---|---|
| Iteration 1 | Establishing an Overall System Structure |
| Iteration 2 | Identifying Structures to Support Primary Functionality |
| Iteration 3 | Addressing Reliability and Availability Quality Attributes |
| Iteration 4 | Addressing Development and Operations |

## 目录结构

```text
assignment2-direct-llm 2/
├── main.py                         # 主程序入口
├── requirements.txt                # Python 依赖
├── prompts/
│   └── prior_knowledge.md          # 作业 PDF 中整理出的先验知识
├── outputs/
│   ├── iteration_1_output.md       # 第 1 次迭代输出
│   ├── iteration_2_output.md       # 第 2 次迭代输出
│   ├── iteration_3_output.md       # 第 3 次迭代输出
│   └── iteration_4_output.md       # 第 4 次迭代输出
└── logs/
    └── conversation_log.json       # 模型交互日志
```

压缩包中还包含 `.venv/`、`.idea/`、`.DS_Store`、`__MACOSX/` 等本地环境或系统文件。这些文件通常不需要提交到版本库。

## 环境要求

建议使用：

- Python 3.9 或更高版本
- 可访问阿里云 DashScope OpenAI-compatible API 的 API Key
- 稳定的网络连接

Python 依赖见 `requirements.txt`：

```text
openai>=1.0.0
python-dotenv>=1.0.0
tqdm>=4.65.0
```

## 安装步骤

进入项目目录后，建议重新创建虚拟环境：

```bash
python -m venv .venv
```

macOS / Linux：

```bash
source .venv/bin/activate
```

Windows PowerShell：

```powershell
.venv\Scripts\Activate.ps1
```

安装依赖：

```bash
pip install -r requirements.txt
```

## 配置 API

当前程序在 `main.py` 顶部配置模型调用参数：

```python
API_KEY = "your_api_key_here"
BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
MODEL_NAME = "qwen3-32b"
TEMPERATURE = 0.0
```

出于安全考虑，不建议把真实 API Key 直接写入代码或提交到 Git 仓库。更推荐改为从环境变量读取，例如：

```python
API_KEY = os.getenv("DASHSCOPE_API_KEY")
```

然后在本地设置环境变量：

macOS / Linux：

```bash
export DASHSCOPE_API_KEY="your_api_key_here"
```

Windows PowerShell：

```powershell
$env:DASHSCOPE_API_KEY="your_api_key_here"
```

## 运行方法

在项目根目录执行：

```bash
python main.py
```

程序会依次运行 4 个迭代，并在终端输出当前进度。

运行完成后，可以在 `outputs/` 目录中查看生成结果：

```text
outputs/
├── iteration_1_output.md
├── iteration_2_output.md
├── iteration_3_output.md
└── iteration_4_output.md
```

完整对话日志会保存在：

```text
logs/conversation_log.json
```

## 输出说明

每个迭代输出文件都遵循 ADD 3.0 的 7 个步骤：

1. Review Inputs
2. Establish the Iteration Goal by Selecting Drivers
3. Choose One or More Elements of the System to Refine
4. Choose One or More Design Concepts That Satisfy the Selected Drivers
5. Instantiate Architectural Elements, Allocate Responsibilities, and Define Interfaces
6. Sketch Views and Record Design Decisions
7. Perform Analysis of Current Design and Review Iteration Goal and Achievement of Design Purpose

输出内容中包含架构说明、设计决策表，以及 Mermaid 架构图。

## 重新生成结果

如果希望清空旧结果后重新运行，可以删除以下文件：

```bash
rm -f logs/conversation_log.json
rm -f outputs/iteration_*_output.md
```

然后重新执行：

```bash
python main.py
```

注意：再次运行时，`outputs/iteration_*_output.md` 会被覆盖；`logs/conversation_log.json` 如果不删除，则会继续追加新的交互记录。

## 项目实现逻辑

`main.py` 的主要流程如下：

1. 创建 `logs/` 和 `outputs/` 目录。
2. 读取 `prompts/prior_knowledge.md`。
3. 初始化 OpenAI-compatible 客户端。
4. 为每个迭代构造固定用户提示词。
5. 调用 `qwen3-32b` 模型生成内容。
6. 保存每个迭代的 Markdown 输出。
7. 保存完整 conversation log。
8. 将前一轮迭代结果作为上下文传入下一轮。

模型调用时使用：

```python
temperature=0.0
extra_body={"enable_thinking": False}
```

这表示程序尽量使用稳定、确定性的生成方式，并关闭模型的 thinking 模式。

## 注意事项

- `prior_knowledge.md` 是本项目的核心输入，程序要求模型严格基于该文件内容生成结果。
- 如果修改 `prior_knowledge.md`，后续输出内容也会随之变化。
- 如果 API Key 无效、额度不足或网络不可用，程序会在模型调用阶段失败。
- 建议不要把 `.venv/`、`.idea/`、`__MACOSX/`、`.DS_Store` 提交到代码仓库。
- 建议新增 `.gitignore` 来排除本地环境、缓存和系统文件。

推荐 `.gitignore` 示例：

```gitignore
.venv/
.idea/
__MACOSX/
.DS_Store
__pycache__/
*.pyc
.env
logs/conversation_log.json
```

## 常见问题

### 1. 运行时报 `ModuleNotFoundError: No module named 'openai'`

说明依赖未安装。请先执行：

```bash
pip install -r requirements.txt
```

### 2. 运行时报认证失败

请检查 API Key 是否正确、是否已开通 DashScope 服务，以及 `BASE_URL` 是否保持为：

```text
https://dashscope.aliyuncs.com/compatible-mode/v1
```

### 3. 想重新开始一次干净的生成

删除 `logs/conversation_log.json` 和 `outputs/iteration_*_output.md` 后重新运行。

### 4. Mermaid 图无法显示

Markdown 文件中的 Mermaid 图需要在支持 Mermaid 的 Markdown 查看器中打开，例如 VS Code 插件、Typora、Obsidian 或 GitHub/GitLab 的 Mermaid 渲染环境。

## 许可证

本项目未声明许可证。如需公开发布或共享，请先根据课程/作业要求补充合适的 License。
