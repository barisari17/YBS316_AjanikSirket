import os
from abc import ABC, abstractmethod
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class ModelProvider:
    @staticmethod
    def generate(provider, model, system_prompt, user_prompt, temperature=0.3):
        provider = provider.lower()
        if provider == "gemini":
            from google import genai
            from google.genai import types
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("GEMINI_API_KEY not found.")
            client = genai.Client(api_key=api_key)
            resp = client.models.generate_content(
                model=model,
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=temperature,
                ),
            )
            return (resp.text or "").strip()
        elif provider == "groq":
            from openai import OpenAI
            api_key = os.getenv("GROQ_API_KEY")
            if not api_key:
                raise ValueError("GROQ_API_KEY not found.")
            client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
            resp = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
            )
            return (resp.choices[0].message.content or "").strip()
        raise ValueError(f"Unsupported provider: {provider}")


class Agent(ABC):
    def __init__(self, name, role, provider, model, prompt_path, temperature=0.3):
        self._name = name
        self._role = role
        self._provider = provider
        self._model = model
        self._system_prompt = Path(prompt_path).read_text(encoding="utf-8").strip()
        self.temperature = temperature

    @property
    def name(self):
        return self._name

    @property
    def role(self):
        return self._role

    @property
    def model_info(self):
        return f"{self._provider}:{self._model}"

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if not 0.0 <= value <= 1.0:
            raise ValueError("temperature must be between 0.0 and 1.0.")
        self._temperature = value

    def _call_llm(self, user_prompt):
        return ModelProvider.generate(
            self._provider, self._model, self._system_prompt, user_prompt, self._temperature
        )

    @abstractmethod
    def respond(self, scenario):
        pass


class QueueBotAnalystAgent(Agent):
    def respond(self, scenario):
        return self._call_llm(f"Analyze data, quotas, and bot traffic for:\n{scenario}")


class ComplianceFinanceAgent(Agent):
    def respond(self, scenario):
        return self._call_llm(f"Audit anti-scalping, price caps, and compliance for:\n{scenario}")


class StadiumOpsAgent(Agent):
    def respond(self, scenario):
        return self._call_llm(f"Create block plan, turnstile checks, and timeline for:\n{scenario}")


class FanRelationsAgent(Agent):
    def respond(self, scenario):
        return self._call_llm(f"Draft messages for season-ticket holders and waiting fans:\n{scenario}")


class CEOOrchestratorAgent(Agent):
    def respond(self, scenario):
        return self._call_llm(f"Synthesize all reports and issue the final decision:\n{scenario}")


class Company:
    def __init__(self, company_name, specialists, ceo):
        self.company_name = company_name
        self._specialists = specialists
        self._ceo = ceo

    def handle_crisis(self, scenario):
        logs = [f"=== {self.company_name} CRISIS SESSION ===\n", f"SCENARIO:\n{scenario}\n" + "-" * 50 + "\n"]
        reports = []
        for agent in self._specialists:
            header = f"[{agent.role} | {agent.name} | {agent.model_info}]"
            print(f"Running -> {header}")
            out = agent.respond(scenario)
            logs.append(f"{header}\n{out}\n" + "-" * 50 + "\n")
            reports.append(f"{agent.role}:\n{out}")

        combined = f"Scenario:\n{scenario}\n\n" + "\n\n".join(reports)
        ceo_header = f"[{self._ceo.role} | {self._ceo.name} | {self._ceo.model_info}]"
        print(f"Running -> {ceo_header}")
        final = self._ceo.respond(combined)
        logs.append(f"{ceo_header}\n{final}\n" + "=" * 50 + "\n")
        return "\n".join(logs)
