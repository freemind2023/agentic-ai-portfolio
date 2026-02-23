import os
from agno.agent import Agent
from agno.models.ollama import Ollama
from prompts import RESEARCH_PROMPT

def create_research_agent():
    model_name = os.getenv("MODEL_NAME", "mistral")

    agent = Agent(
        model=Ollama(model=model_name),
        description="Autonomous Research Agent",
        instructions=RESEARCH_PROMPT
    )

    return agent