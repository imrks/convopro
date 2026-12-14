from config.settings import Settings
setting = Settings()

def get_all_models():
    return [model.strip() for model in setting.OLLAMA_MODELS.split(",") if model.strip()]

# print(get_all_models())
