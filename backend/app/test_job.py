from app.agents.job_agent import job_agent

result = job_agent(
    user_input="User missed 2 classes but got a job opportunity",
    user_profile="Beginner learning web development"
)

print(result)