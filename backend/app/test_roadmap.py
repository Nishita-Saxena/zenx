from app.agents.roadmap_agent import roadmap_agent

result = roadmap_agent(
    user_input="User missed 2 classes but got a job opportunity",
    user_profile="Beginner learning web development"
)

print(result)