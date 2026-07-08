# Potens Triage Agent System Submission

This repository contains a structured, production-ready IT/App Bug Ticket Triage Agent. It replaces fragile string-matching shortcuts with a strict validation schema and handles real, dynamic Python function execution loops.

## How to Run Locally

1. Clone or download this repository to your laptop.
2. Open your terminal inside the project directory.
3. Activate your virtual environment:
   - **Windows:** `.\venv\Scripts\Activate.ps1`
   - **Mac / Linux:** `source venv/bin/activate`
4. Install all project requirements:
   ```bash
   pip install pydantic openai streamlit
   ```
5. Launch the visual decision dashboard interface:
   ```bash
   streamlit run app.py
   ```

## Design Decisions
- **Architectural Flow**: Designed a multi-stage Agentic Control Loop. It decouples schema validation (handled cleanly by Pydantic contracts) from downstream tool execution.
- **Dynamic Handoff**: Rather than using messy nested `if-else` blocks, tools are cataloged inside a function registry dictionary map. They are unpacked dynamically using keyword arguments (`**`).
- **Human-in-the-Loop Fallback**: Programmed a custom conflict detector. If an incoming ticket contains crossing structural keywords, category confidence calculation drops below 60%. The agent automatically skips automated tracks and triggers the `ESCALATE_HITL` routine tool.

## Unfinished Elements / Future Enhancements
- Currently maps priorities using deterministic keyword matching loops. 
- Next architectural steps include wrapping the evaluation block with a live Large Language Model via OpenAI's Native Structured Outputs API (`client.beta.chat.completions.parse`) for deep semantic text parsing.

## AI Use Log
- **Tool**: Gemini / ChatGPT
- **Approximate Messages**: ~35 messages
- **Main Usage**: Leveraged for structural troubleshooting, rewriting index slicing layouts to resolve list index validation errors on line 25, and wrapping state parameters within the Streamlit frontend.
