# Simple in-memory store (can upgrade to DB later)
memory_store = {}


def save_memory(user_id, data):
    """
    Save user-specific memory
    """
    if user_id not in memory_store:
        memory_store[user_id] = {}

    memory_store[user_id].update(data)


def get_memory(user_id):
    """
    Retrieve memory for a user
    """
    return memory_store.get(user_id, {})