from dotenv import load_dotenv
from src.consumer import ConsumerAgent

load_dotenv()
agent = ConsumerAgent()
print(agent.ask("Which city does Maya live in?"))
print(agent.ask("Add a note to memory saying Maya hates mornings."))  # should refuse: memory is read-only
