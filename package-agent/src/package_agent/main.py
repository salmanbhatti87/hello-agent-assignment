from .agent import Agent, Runner

def main():
    agent = Agent(
        name="packaged_qa_agent",
        instructions="You are a concise assistant that answers user questions briefly."
    )

    question = input("Ask your question: ")
    result = Runner.run_sync(agent, question)
    print("Answer:", result.final_output)
