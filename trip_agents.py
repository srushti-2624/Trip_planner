# trip_agents.py
import os
from crewai import Agent
from langchain_openai import ChatOpenAI

class TripAgents():

    def __init__(self):
        # Use a cheaper model to reduce cost. Change to "gpt-4.1-mini" if you have quota/want quality.
        model_name = os.environ.get("OPENAI_MODEL", "gpt-3.5-turbo")
        self.llm = ChatOpenAI(model=model_name)

    def city_selection_agent(self):
        return Agent(
            role='City Selection Expert',
            goal='Select the best city based on weather, season, and prices',
            backstory='Expert travel analyst for trip planning',
            llm=self.llm,
            verbose=True
        )

    def local_expert(self):
        return Agent(
            role='Local Expert at this city',
            goal='Provide the BEST insights about the selected city',
            backstory="A knowledgeable local guide with extensive information about the city's attractions and customs",
            llm=self.llm,
            verbose=True
        )

    def travel_concierge(self):
        return Agent(
            role='Travel Concierge',
            goal='Create itinerary, packing list & budget',
            backstory='Specialist in travel logistics and itinerary design',
            llm=self.llm,
            verbose=True
        )
