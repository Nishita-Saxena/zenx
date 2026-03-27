from models.agent_output import AgentOutput

data = {
    "agent": "test_agent",
    "decision": "do_something",
    "confidence": 0.9,
    "reasoning": "Testing structure",
    "urgency": "medium"
}

obj = AgentOutput(**data)

print(obj)