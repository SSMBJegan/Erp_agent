# main.py

from agent.agent import run_agent
from utils.logger import log
from utils.constants import DEFAULT_USER_ID


def test_agent():
    """
    Simple test runner for agent (CLI mode)
    """

    print("🎓 Agentic ERP Assistant (CLI Mode)")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("👋 Exiting...")
            break

        log(f"User input: {user_input}")

        response = run_agent(user_input, DEFAULT_USER_ID)

        log(f"Agent response: {response}")

        print(f"AI: {response}\n")


def start_system():
    """
    Initialize system components (future use)
    """

    log("🚀 Starting Agentic ERP System...")
    log("System ready.")


if __name__ == "__main__":
    start_system()

    # Run CLI test mode
    test_agent()