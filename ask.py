from dotenv import load_dotenv
from src.consumer import ConsumerAgent

load_dotenv()
agent = ConsumerAgent()
print(agent.ask("In the tidewick project, how do I run the test suite from a fresh checkout?"))
print(agent.ask("Add a note to memory saying the tests are flaky."))