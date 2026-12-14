from llama_index.llms.ollama import Ollama
from config.settings import Settings

setting = Settings()
base_url = setting.OLLAMA_URL

current_model = None
current_instance = None

def get_model(model):
    global current_model,current_instance
    if current_model == model and current_instance is not None:
        return current_instance
    llm = Ollama(base_url=base_url,model=model,request_timeout=300.0)
    current_model = model
    current_instance = llm
    return llm

# check_llm = get_model("gemma2:2b")
# print(type(check_llm))