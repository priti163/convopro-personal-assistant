from llama_index.llms.ollama import Ollama

from config.settings import Settings


settings = Settings()

OLLAMA_URL = settings.OLLAMA_URL


# Module-level cache
_current_model_name = None
_current_llm_instance = None


def get_ollama_llm(model_name: str) -> Ollama:
    global _current_model_name
    global _current_llm_instance

    # Return cached instance if the same model is requested
    if (
        _current_model_name == model_name
        and _current_llm_instance is not None
    ):
        return _current_llm_instance

    # Create a new LLM instance
    llm = Ollama(
        base_url=OLLAMA_URL,
        model=model_name,
    )

    # Update cache
    _current_model_name = model_name
    _current_llm_instance = llm

    return llm


# ---------------- Testing ----------------

# llm = get_ollama_llm("llama3:latest")
# print(llm)
# print(type(llm))