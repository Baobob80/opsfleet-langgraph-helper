# Opsfleet LangGraph Helper Agent

## Overview

This project implements a helper agent for **LangGraph** and **LangChain** developers.  
The agent is designed to answer practical questions about LangGraph usage, patterns, and best practices, supporting both **offline** and **online** operating modes.

A strong emphasis is placed on **offline-first reliability**, reproducibility, and transparent design decisions.

---

## Architecture

The agent is implemented as a modular LangGraph-inspired workflow with:

- Explicit state management
- Mode-based execution (offline / online)
- Pluggable data sources
- Persistent interaction memory

Core components:

- `agent.py` – main agent logic
- `retriever.py` – document retrieval logic
- `storage.py` – persistent memory (SQLite)
- `loader.py` – local documentation loading
- `modes.py` – execution mode handling

---

## Operating Modes

### Offline Mode (Required)

- Uses **locally downloaded documentation** (`llms.txt`, `llms-full.txt`)
- No external web access
- Fully deterministic and reproducible
- Designed for environments without internet connectivity

Offline mode answers are generated **exclusively from local documentation**.

---

### Online Mode (Required)

- Allows internet access for real-time information
- Can be extended with external APIs (search, tools, etc.)
- Intended for up-to-date or dynamic queries

---

## Data Sources

Local documentation used in offline mode:

- `data/docs/langgraph_llms.txt`
- `data/docs/langgraph_llms_full.txt`
- `data/docs/langchain_llms.txt`

These files are downloaded in advance and stored locally to comply with offline requirements.

---

## Memory & Persistence

The agent stores interactions using a lightweight **SQLite** database:

- File: `data/memory.sqlite3`
- Each question/answer pair is persisted
- Recent interactions can be retrieved to provide context

This enables continuity across sessions without relying on external services.

---

## How to Run

### 1. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
2. Install dependencies
pip install -e .

3. Run in offline mode
opsfleet --mode offline "What is LangGraph?"

4. Run in online mode
opsfleet --mode online "What is LangGraph?"
Design Decisions
Offline-first approach

Offline mode was treated as a first-class requirement, not a fallback.
All logic paths were designed to work without internet access.

Simple retrieval strategy

Instead of complex vector databases, a lightweight text-based retrieval was used to:

Reduce dependencies

Improve transparency

Keep the system easy to reason about

SQLite for memory

SQLite was chosen for:

Zero configuration

Local persistence

Cross-platform reliability

CLI-based interface

A CLI interface was implemented for:

Easy testing

Automation

Clear separation from UI concerns

Limitations

Retrieval is currently keyword-based, not embedding-based

No advanced ranking or semantic search

Online mode integrations are minimal by design

Not optimized for very large document corpora

These limitations were accepted intentionally to keep the system simple, reliable, and aligned with the assignment scope.

Future Improvements

Add embedding-based retrieval for semantic search

Improve document chunking and ranking

Add configurable memory strategies

Introduce evaluation and logging metrics

Expand online mode with additional tools and APIs

Summary

This project demonstrates a clean, reliable implementation of a LangGraph helper agent with:

Dual operating modes (offline & online)

Local documentation usage

Persistent memory

Clear architectural and design rationale

The solution prioritizes correctness, transparency, and maintainability.