from llama_index.core.llms import ChatMessage, MessageRole

from llm_factory.get_llm import get_ollama_llm


SYSTEM_PROMPT = (
    "You are a helpful, accurate, and concise chat assistant."
)


def get_answer(
    model_name: str,
    chat_history: list[dict],
) -> str:

    # Get Ollama LLM instance
    llm = get_ollama_llm(model_name)

    # Always start with the system message
    messages = [
        ChatMessage(
            role=MessageRole.SYSTEM,
            content=SYSTEM_PROMPT,
        )
    ]

    # Convert application chat history
    # into LlamaIndex ChatMessage objects
    for message in chat_history:

        role = message["role"].lower()

        messages.append(
            ChatMessage(
                role=MessageRole[role.upper()],
                content=message["content"],
            )
        )

    # Send conversation to Ollama
    response = llm.chat(messages=messages)

    # Return assistant's text
    return response.message.content.strip()