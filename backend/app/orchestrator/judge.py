import json
import re
from app.utils.llm import call_llm


def extract_json(text: str):
    try:
        return json.loads(text)
    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
        raise Exception("No valid JSON found")


def orchestrator(agent_outputs: list, user_profile: str):
    prompt = f"""
You are the Orchestrator Agent.

Your job is to resolve conflicts between multiple agents and choose the BEST action.

---

User Profile:
{user_profile}

---

Agent Outputs:
{agent_outputs}

---

Rules:
- Consider tradeoffs
- Consider urgency and confidence
- Balance short-term vs long-term benefit
- Choose ONE final decision

---

Return ONLY valid JSON:

{{
  "final_decision": "string",
  "chosen_agent": "agent_name",
  "confidence": number between 0 and 1,
  "reasoning": "string",
  "urgency": "low | medium | high"
}}
"""

    for attempt in range(3):
        response = call_llm(prompt)

        try:
            data = extract_json(response)
            return data
        except:
            print(f"[Retry {attempt+1}] Invalid output:\n{response}")

    raise Exception("Orchestrator failed after 3 attempts")