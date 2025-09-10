# agents.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("⚠️ GEMINI_API_KEY not found in .env file!")

genai.configure(api_key=api_key)

class Agent:
    def __init__(self, name, instructions):
        self.name = name
        self.instructions = instructions
        self.model = genai.GenerativeModel("gemini-1.5-flash")

    def respond(self, message: str) -> str:
        prompt = f"{self.instructions}\nUser: {message}"
        response = self.model.generate_content(prompt)
        return response.text.strip()

class Runner:
    @staticmethod
    def run_sync(agent: Agent, message: str):
        class Result:
            def __init__(self, final_output):
                self.final_output = final_output
        return Result(agent.respond(message))
