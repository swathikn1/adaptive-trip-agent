from langchain.memory import ConversationBufferMemory
from agent import create_agent

sessions = {}

def get_agent(session_id: str):
    if session_id not in sessions:
        memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

        sessions[session_id] = create_agent(memory)

    return sessions[session_id]