# AI Engineering Learning Path

This repository contains practical implementations of

- Large Language Models (LLM)
- Retrieval-Augmented Generation (RAG)
- AI Agents
- Agentic AI

Each module builds on the previous one and follows production-quality Python practices.

## Repository Structure

01-LLM

02-RAG

03-AI-Agent

04-Agentic-AI

## Technologies

- Python
- Gemini API
- OpenAI API
- FAISS
- ChromaDB
- LangChain
- LangGraph

## Progress

- [x] Lesson 1
- [ ] Lesson 2

# Lesson 2

## Features

- Environment Variables
- Configuration Management
- Logging
- Prompt Templates
- Gemini API
- Clean Architecture

## Run
python app.py


app.py
│
│
├── User Interface
│
config.py
│
├── Configuration
│
logger.py
│
├── Logging
│
prompts.py
│
├── Prompt Templates
│
utils.py
│
├── Helper Functions
│
llm.py
│
└── AI Communication


This is called the Single Responsibility Principle (SRP). Each file has one clear purpose, making the project easier to maintain and test.



01-LLM/
│
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── config.py
│   ├── llm.py
│   ├── logger.py
│   ├── prompts.py
│   ├── chat.py
│   ├── utils.py
│   └── storage.py
│
├── chats/
│
├── .env
├── .env.example
├── requirements.txt
└── README.md


What we'll build

Instead of:

Start App

↓

Chat

↓

Exit

↓

Everything Lost

We'll build:

Start App

↓

Load Chat

↓

Continue Chat

↓

Save Chat

↓

Exit

↓

Open Again

↓

Continue Where You Left Off



-------------
They create a clean boundary:

             ChatSession
                  │
        ┌─────────┴─────────┐
        │                   │
    to_dict()          from_dict()
        │                   │
        ▼                   ▲
   dictionaries        dictionaries
        │                   ▲
        ▼                   │
      JSON  ───────────── JSON

So don't put JSON code inside ChatSession yet.

-----------------------

## Lesson 5

Implemented:

- System prompts
- User prompts
- Prompt templates
- Temperature control
- Top-P sampling
- Max tokens
- LLM configuration management
- Token usage monitoring

LLM Application

├── Environment management
├── Logging
├── Chat memory
├── Persistent storage
├── Prompt engineering
├── Generation control
├── Token monitoring
└── Clean architecture


User
 |
 v
LLM
 |
 v
Decide Tool Needed
 |
 v
Calculator Function
 |
 v
Result
 |
 v
LLM
 |
 v
Final Answer

