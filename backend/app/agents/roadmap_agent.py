import json
import re
from app.utils.llm import call_llm
from app.models.agent_output import AgentOutput


def extract_json(text: str):
    """
    Extract valid JSON from LLM output
    """
    try:
        return json.loads(text)
    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
        raise Exception("No valid JSON found")


def roadmap_agent(user_input: str, user_profile: str):
    prompt = f"""

    You are a Roadmap Agent.

    Your goal is to ensure the user completes necessary learning before taking actions.

    ---

    User Profile:
    {user_profile}

    Situation:
    {user_input}

    ---

    IMPORTANT RULES:
    - You MUST choose ONLY ONE decision
    - Do NOT list multiple options
    - Do NOT include "|" symbol
    - Pick the SINGLE best option

    ---

    Allowed decisions:
    - continue_learning
    - ready_for_jobs
    - revise_basics

    ---

    Return ONLY valid JSON:

    {{
    "agent": "roadmap_agent",
    "decision": "one of the allowed values",
    "confidence": number between 0 and 1,
    "reasoning": "short explanation",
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

    raise Exception("Roadmap Agent failed after 3 attempts")
