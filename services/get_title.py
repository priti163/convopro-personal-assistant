
from llama_index.core import PromptTemplate

from llm_factory.get_llm import get_ollama_llm


def get_chat_title(model: str, user_query: str) -> str:

    # Get the selected Ollama LLM
    llm = get_ollama_llm(model)

    # Prompt template
    title_prompt_template = """
You are a helpful assistant that generates short, clear, and catchy titles.

Task:
- Read the given user query.
- Create a concise title of maximum 7 words.
- Avoid unnecessary words, punctuation, or filler.
- Keep it professional and easy to understand.
- Return ONLY the title.
- Do not include "Title:".

User Query:
{user_query}

Output:
"""

    # Create prompt
    title_prompt = PromptTemplate(
        title_prompt_template
    ).format(
        user_query=user_query
    )

    # Generate title
    response = llm.complete(
        prompt=title_prompt
    )

    # Clean response
    title = response.text.strip()

    # Remove accidental "Title:" prefix
    if title.lower().startswith("title:"):
        title = title[6:].strip()

    return title