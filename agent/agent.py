from agent.planner import create_plan
from agent.executor import execute_plan
from agent.memory import save_memory, get_memory

def run_agent(user_input, user_id="student_1"):
    """
    Main entry point for the AI Agent
    """

    # Save user query in memory
    save_memory(user_id, {"last_query": user_input})

    # Step 1: Create execution plana
    plan = create_plan(user_input)

    # Step 2: Execute plan
    result = execute_plan(plan, user_id)

    # Save result in memory
    save_memory(user_id, {"last_response": result})

    return result