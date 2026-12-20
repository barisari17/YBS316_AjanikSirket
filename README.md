Repository: [https://github.com/barisari17/YBS316_AjanikSirket](https://github.com/barisari17/YBS316_AjanikSirket)
# KoltukAdalet Inc. - YBS316 Agentic Company Project

Course: YBS316 Object-Oriented Programming (Piri Reis University, 2026-2027 Fall)
Instructor: Asst. Prof. Dr. Elyase Iskender
Student: Baris Ari | Student ID: 20220305049

KoltukAdalet Inc. is a fictional multi-agent sports-tech company that manages limited match-day ticket drops and released season-ticket seats while preventing bot traffic and scalping.

## Files
- agents.py: ModelProvider, abstract Agent base class, specialist subclasses, CEOOrchestratorAgent, and Company orchestrator
- main.py: End-to-end derby crisis scenario runner and run_log.txt generator
- prompts/: Separate system prompt files for all 5 agents
- .env.example: Keyless environment variable template
- .gitignore: Excludes .env and cache files
- run_log.txt: Traceable console execution output
- KoltukAdalet_Report.docx: Short project report

## Setup & Run
1. Install packages: pip install google-genai openai python-dotenv python-docx
2. Copy .env.example to .env and enter GEMINI_API_KEY and GROQ_API_KEY (or use Colab Secrets).
3. Run: python main.py

## Model Selection
- Analytical/rule-based agents (DataBot, ShieldLegal, GateLead): gemini:gemini-2.5-flash
- Communication/synthesis agents (FanVoice, ExecCore): groq:llama-3.3-70b-versatile

API keys are never hard-coded or shared in the repository.
