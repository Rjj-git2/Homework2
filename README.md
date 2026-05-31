# Assignment 2 - Direct LLM Interaction for Software Architecture Design

This repository contains the source code and generated artifacts for **Software Architecture (2026) Assignment 2**.

The assignment objective is to evaluate how different AI paradigms support software architecture design. This project uses the following configuration:

* **AI paradigm:** Direct LLM interaction
* **LLM:** Qwen3-32B
* **Design method:** ADD 3.0, Attribute-Driven Design
* **Case study:** Hotel Pricing System
* **Output format:** Markdown files with Mermaid architecture views

The system performs four ADD 3.0 design iterations and generates architectural design outputs for the Hotel Pricing System based only on the provided prior knowledge.

## Assignment Alignment

This project follows **Option 1: Direct LLM interaction**, which means the architecture design is produced by directly interacting with the LLM using system instructions and user prompts.

The implementation follows the required iteration plan:

| Iteration   | Goal                                                       |
| ----------- | ---------------------------------------------------------- |
| Iteration 1 | Establishing an Overall System Structure                   |
| Iteration 2 | Identifying Structures to Support Primary Functionality    |
| Iteration 3 | Addressing Reliability and Availability Quality Attributes |
| Iteration 4 | Addressing Development and Operations                      |

The project also follows the restrictions for the direct LLM interaction option:

1. Architecture views are generated using Mermaid code.
2. No external domain knowledge beyond the provided prior knowledge is used.
3. No few-shot examples or handcrafted demonstration outputs are included in the prompt.
4. No additional task reinterpretation or requirement augmentation is added beyond the unified prior knowledge.
5. Decision rules are derived from the provided system instructions and prior knowledge.

## Repository Structure

```text
assignment2-direct-llm/
├── main.py
├── requirements.txt
├── prompts/
│   └── prior_knowledge.md
├── outputs/
│   ├── iteration_1_output.md
│   ├── iteration_2_output.md
│   ├── iteration_3_output.md
│   └── iteration_4_output.md
└── logs/
    └── conversation_log.json
```

### File Descriptions

| Path                            | Description                                                                                            |
| ------------------------------- | ------------------------------------------------------------------------------------------------------ |
| `main.py`                       | Main program that calls the LLM and runs the four ADD 3.0 iterations                                   |
| `requirements.txt`              | Python dependencies required to run the program                                                        |
| `prompts/prior_knowledge.md`    | Unified prior knowledge provided to the LLM, including ADD 3.0 and the Hotel Pricing System case study |
| `outputs/iteration_1_output.md` | Output of Iteration 1                                                                                  |
| `outputs/iteration_2_output.md` | Output of Iteration 2                                                                                  |
| `outputs/iteration_3_output.md` | Output of Iteration 3                                                                                  |
| `outputs/iteration_4_output.md` | Output of Iteration 4                                                                                  |
| `logs/conversation_log.json`    | Complete LLM interaction log with timestamps                                                           |

## Deliverables Covered by This Repository

The assignment requires three main deliverables:

| Deliverable                               | Location in This Repository                                        |
| ----------------------------------------- | ------------------------------------------------------------------ |
| Source code                               | `main.py`, `requirements.txt`, `prompts/prior_knowledge.md`        |
| Complete conversation log with timestamps | `logs/conversation_log.json`                                       |
| ADD output materials for the report       | `outputs/iteration_1_output.md` to `outputs/iteration_4_output.md` |

Please note that this repository provides the code, logs, and generated ADD outputs. The final assignment report should still be compiled separately according to the report template.

## Environment Requirements

Recommended environment:

* Python 3.9 or later
* Access to DashScope OpenAI-compatible API
* Valid API key for the selected model
* Internet connection

Install
