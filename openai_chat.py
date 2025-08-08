import openai
import os
from sqlalchemy.orm import Session
from models import Chat

openai.api_key = os.getenv("OPENAI_API_KEY", "")

def get_chat_history(db: Session, user_id: int, conversation_id: str, limit: int = 20):
    return (
        db.query(Chat)
        .filter(Chat.user_id == user_id, Chat.conversation_id == conversation_id)
        .order_by(Chat.timestamp.asc())
        .limit(limit)
        .all()
    )


def generate_response(history: list, user_input: str) -> str:
    # Convert chat history into messages for GPT-4
    messages = [{"role": "system", "content": "You are a helpful assistant."}]
    for chat in history:
        messages.append({"role": "user", "content": chat.message})
        messages.append({"role": "assistant", "content": chat.response})

    messages.append({"role": "user", "content": user_input})

    # Use GPT-4o
    response = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.7
    )
    return response.choices[0].message.content
