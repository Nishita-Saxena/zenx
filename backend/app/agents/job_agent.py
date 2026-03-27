import json
import re
from app.utils.llm import call_llm
from app.models.agent_output import AgentOutput


def extract_json(text: str):
    try:
        return json.loads(text)
    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
        raise Exception("No valid JSON found")


def job_agent(user_input: str, user_profile: str):
    prompt = f"""
You are a Job Hunter Agent.

Your goal is to get the user job opportunities as quickly as possible.

Return ONLY valid JSON. No explanation. No extra text.

STRICT RULES:
- Must start with {{
- Must end with }}
- No trailing commas
- No text outside JSON

---

User Profile:
{user_profile}

Situation:
{user_input}

---

Output format:

{{
  "agent": "job_agent",
  "decision": "apply_now | apply_with_caution | wait",
  "confidence": 0.0,
  "reasoning": "string",
  "urgency": "low | medium | high"
}}
"""

    for attempt in range(3):
        response = call_llm(prompt)

        try:
            data = extract_json(response)
            validated = AgentOutput(**data)
            return validated.dict()

        except Exception:
            print(f"[Retry {attempt+1}] Invalid output:\n{response}")

    raise Exception("Job Agent failed after 3 attempts")