<div align="center">

# 🤖 AI Multi-Tool Agent

### Intelligent AI Agent with Tool Calling using OpenAI Agent SDK

Built with **Python**, **OpenAI Agent SDK**, **Google Gemini**, and **Function Calling**

An AI-powered assistant capable of autonomously selecting and executing tools such as calculations, weather lookup, web search, and order tracking through modern tool-calling workflows.

<p>

<img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>

<img src="https://img.shields.io/badge/OpenAI-Agent_SDK-412991?style=for-the-badge"/>

<img src="https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge"/>

<img src="https://img.shields.io/badge/Tool-Calling-success?style=for-the-badge"/>

<img src="https://img.shields.io/badge/Function-Calling-orange?style=for-the-badge"/>

</p>

</div>

---

# 🚀 Overview

AI Multi-Tool Agent is an intelligent assistant built using the **OpenAI Agent SDK** that can dynamically choose and execute the appropriate tool based on a user's request.

Instead of hardcoding workflows, the agent reasons about the user's intent, selects the most suitable tool, executes it, and generates a natural language response.

The project demonstrates practical implementation of **Tool Calling**, **Function Calling**, and **Agentic AI** concepts using Google's Gemini API through the OpenAI-compatible interface.

---

# ✨ Features

## 🧠 Intelligent Tool Selection

The AI automatically decides which tool should be used without requiring manual routing.

Supported tools include:

- Calculator
- Weather Lookup
- Web Search
- Order Status Lookup

---

## 🧮 Calculator Tool

Supports:

- Addition
- Subtraction
- Multiplication
- Division

Example:

```
What is 25 × 18?
```

---

## 🌤 Weather Tool

Retrieve weather information for supported cities.

Example:

```
What's the weather in Lahore?
```

---

## 🌐 Web Search Tool

Searches predefined knowledge and returns summarized answers.

Example:

```
What is Tool Calling?
```

---

## 📦 Order Status Tool

Looks up order information from a mock database.

Example:

```
Check order #1002
```

---

# ⚡ Tool Calling Workflow

```text
          User Request
                │
                ▼
        AI Agent (LLM)
                │
                ▼
      Tool Selection Engine
                │
        ┌───────┼────────┐
        │       │        │
 Calculator Weather Search Orders
        │       │        │
        └───────┼────────┘
                │
                ▼
         Tool Execution
                │
                ▼
       Natural Language Response
```

---

# 🏗 Architecture

```text
User

│

▼

OpenAI Agent SDK

│

▼

Gemini 2.5 Flash

│

▼

Function Calling

│

▼

Python Tools

│

▼

Final Response
```

---

# 🛠 Technology Stack

| Category | Technologies |
|-----------|--------------|
| Language | Python 3.12 |
| Agent Framework | OpenAI Agent SDK |
| AI Model | Google Gemini 2.5 Flash |
| Tool Calling | Function Tools |
| Environment | Python-dotenv |
| Interface | Streamlit / CLI |

---

# 📂 Project Structure

```bash
ai-multi-tool-agent/
│
├── main.py
├── demo_offline.py
├── tools.py
├── config.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/abizaid24/AI-Multi-Tool-Agent.git

cd AI-Multi-Tool-Agent
```

---

## Create Virtual Environment

### Windows

```powershell
python -m venv .venv

.\.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install --upgrade pip

pip install -r requirements.txt
```

---

# 🔐 Configure Environment

Create a `.env` file.

### Using Google Gemini (Recommended)

```env
GEMINI_API_KEY=your_api_key_here
```

---

### Using OpenAI

```env
OPENAI_API_KEY=your_api_key_here
```

---

# ▶️ Run Application

## Gemini

```bash
python main.py
```

---

## Offline Demo

```bash
python demo_offline.py
```

---

# 🤖 Available Tools

| Tool | Description |
|------|-------------|
| Calculator | Mathematical calculations |
| Weather | Weather lookup |
| Web Search | Information search |
| Order Status | Mock database lookup |

---

# 📸 Screenshots

Add screenshots here.

- Agent Chat
- Tool Selection
- Calculator
- Weather Lookup
- Search Results
- Order Status
- Terminal Output

---

# 🌟 Why This Project?

This project demonstrates the core principles of **Agentic AI** by combining autonomous decision-making with dynamic function execution.

Key engineering concepts include:

- OpenAI Agent SDK
- Function Calling
- Tool Calling
- Prompt Engineering
- LLM Orchestration
- AI Workflow Automation

It serves as a practical example of building intelligent assistants capable of interacting with external tools and structured business logic.

---

# 🚀 Future Improvements

- Real-Time Weather API
- Live Web Search
- SQL Database Integration
- Email Tool
- Calendar Scheduling Tool
- Memory Support
- Multi-Agent Collaboration
- Voice Assistant
- RAG Integration
- Web Interface

---

# 📄 License

Licensed under the MIT License.

---

# 👨‍💻 Author

## Hafiz Abi Zaid

**Python Backend Developer • FastAPI • Agentic AI**

📧 **hafizabizaid@gmail.com**

🌐 **https://github.com/abizaid24**

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star!

Building intelligent AI agents with Python, OpenAI Agent SDK & Google Gemini.

</div>
