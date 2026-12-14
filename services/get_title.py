from llama_index.core import PromptTemplate
from llm_factory.get_llm import get_model

def get_title(model,user_query):
    llm_model_instance = get_model(model)
    prompt_str = """ You are a helpful assistant that helps with short, clear and catchy titles.
    Task:
    - Read the user query carefully.
    - Create a concise Title for that query.
    - The title should be less than 7 words.
    - The title should contain the intent of the query.
    - Avoid unnecessary words or puntuations.
    - Keep it professional and easy to understand.
    - Return ONLY the title text without labels, prefixes, or explanations.
    User Query: {user_query}
    """
    template = PromptTemplate(prompt_str)
    prompt = template.format(
        user_query= user_query
    )
    title = llm_model_instance.complete(prompt=prompt).text
    return title

# print(get_title("gemma2:2b","What is reinforcement learning?"))