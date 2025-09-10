# main.py (simple-agent)
from dotenv import load_dotenv
from agent import Agent, Runner

# Load variables from .env
load_dotenv()

agent = Agent(
    name="hello_agent",
    instructions="Explain in detail"
)

result = Runner.run_sync(agent, "Say hello")
print(result.final_output)
ask=input("How may I help you:")
print("\n")
result_1 = Runner.run_sync(agent, ask)
print(result_1.final_output)
