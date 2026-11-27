from config.settings import Settings

settings = Settings()


def get_ollama_models_list() -> list[str]:
    models = settings.OLLAMA_MODELS

    return [
        model.strip()
        for model in models.split(",")
        if model.strip()
    ]