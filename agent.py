from langchain_community.tools import Tool
from llm import get_llm
from langchain.agents import initialize_agent, AgentType

from tools.city import city_info
from tools.weather import weather_checker
from tools.budget import budget_checker


tools = [
    Tool(
        name="City Information",
        func=city_info,
        description="Input must be a valid city name like Ooty, Coorg, Munnar, Goa. Returns travel distance, time, and crowd level."
    ),
    Tool(
        name="Weather Checker",
        func=weather_checker,
        description="Input must be a valid city name. Returns weather conditions."
    ),
    Tool(
        name="Budget Checker",
        func=budget_checker,
        description="Input must be a city name. Returns estimated cost and whether it fits within the given budget."
    )
]


def create_agent(memory):
    llm = get_llm()

    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True,
        memory=memory,
        handle_parsing_errors=True,
        max_iterations=5,
        agent_kwargs={
            "prefix": "You are a helpful travel assistant. Use previous conversation context. Use 2-3 best options to answer "
            "the user's query."
        }
    )

    return agent

