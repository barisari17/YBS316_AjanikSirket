from datetime import datetime
from agents import (
    QueueBotAnalystAgent,
    ComplianceFinanceAgent,
    StadiumOpsAgent,
    FanRelationsAgent,
    CEOOrchestratorAgent,
    Company,
)

MODEL_ANALYTIC = ("gemini", "gemini-2.5-flash")
MODEL_CREATIVE = ("groq", "llama-3.3-70b-versatile")


def main():
    specialists = [
        QueueBotAnalystAgent(
            name="DataBot",
            role="Queue & Bot Analyst",
            provider=MODEL_ANALYTIC[0],
            model=MODEL_ANALYTIC[1],
            prompt_path="prompts/queue_bot_analyst.txt",
            temperature=0.2,
        ),
        ComplianceFinanceAgent(
            name="ShieldLegal",
            role="Transfer, Price-Cap & Compliance Specialist",
            provider=MODEL_ANALYTIC[0],
            model=MODEL_ANALYTIC[1],
            prompt_path="prompts/compliance_finance.txt",
            temperature=0.1,
        ),
        StadiumOpsAgent(
            name="GateLead",
            role="Stadium & Turnstile Operations Lead",
            provider=MODEL_ANALYTIC[0],
            model=MODEL_ANALYTIC[1],
            prompt_path="prompts/stadium_ops.txt",
            temperature=0.2,
        ),
        FanRelationsAgent(
            name="FanVoice",
            role="Fan Relations & Loyalty Specialist",
            provider=MODEL_CREATIVE[0],
            model=MODEL_CREATIVE[1],
            prompt_path="prompts/fan_relations.txt",
            temperature=0.6,
        ),
    ]

    ceo = CEOOrchestratorAgent(
        name="ExecCore",
        role="CEO / Orchestrator",
        provider=MODEL_CREATIVE[0],
        model=MODEL_CREATIVE[1],
        prompt_path="prompts/ceo.txt",
        temperature=0.3,
    )

    company = Company("KoltukAdalet Inc.", specialists, ceo)

    scenario = (
        "Only 1,800 single tickets were released for tomorrow's 20:00 critical derby match. "
        "During priority sales, traffic spiked to 4,200 requests per second, and 190 accounts "
        "were flagged for attempting automated multi-ticket purchases. Additionally, 450 season-ticket "
        "holders reported they cannot attend, risking empty seats. Meanwhile, unauthorized resale "
        "listings appeared on social media at 4x the official price cap."
    )

    result = company.handle_crisis(scenario)
    print("\n" + result)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("run_log.txt", "w", encoding="utf-8") as f:
        f.write(f"Run Timestamp: {timestamp}\n\n")
        f.write(result)
    print("Log saved: run_log.txt")


if __name__ == "__main__":
    main()
