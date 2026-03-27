from app.agents.roadmap_agent import roadmap_agent
from app.agents.job_agent import job_agent
from app.orchestrator.judge import orchestrator


user_input = "User missed 2 classes but got a job opportunity"
user_profile = "Beginner learning web development"

roadmap = roadmap_agent(user_input, user_profile)
job = job_agent(user_input, user_profile)

agent_outputs = [roadmap, job]

result = orchestrator(agent_outputs, user_profile)

print("AGENTS:")
print(agent_outputs)

print("\nFINAL DECISION:")
print(result)