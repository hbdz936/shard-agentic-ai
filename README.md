# 🪨 Shard

> Breaking prompts into components - An agentic AI builder. Describe what you want — Shard plans, architects, and codes it.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-latest-green?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-purple?style=flat-square)

---

## How it works

```
Prompt → Planner → Architect → Coder (loop) → Generated Project
```

Three LangGraph nodes act like a software team — planner scopes the project, architect writes implementation instructions per file, coder writes the actual code using file tools.

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/shard.git
cd shard
uv sync
cp .env.example .env  # add your GROQ_API_KEY
```

## Run

```bash
python main.py "Build a modern todo app in HTML CSS and JS"
```

Output lands in `generated_project/`. Open `index.html` in your browser.

## Example prompts

```
"Create a calculator web application"
"Build a responsive portfolio landing page"
"Make a quiz app with score tracking"
```

## Stack

LangGraph · LangChain · Groq (LLaMA 3.3 70B) · Pydantic