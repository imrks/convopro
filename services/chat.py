from llama_index.core.llms import ChatMessage, MessageRole
from llm_factory.get_llm import get_model

def chat(model,chat_history):
    model=get_model(model)

    message = [
        ChatMessage(role=MessageRole.SYSTEM, content="You are a helpful chat assistant")
    ]

    message.extend(
        ChatMessage(role=MessageRole[msg["role"].upper()], content=msg["content"])
        for msg in chat_history
    )

    res = model.chat(messages=message)
    return res.message.content


# example usage
# model_name = "llama3:latest"
# chat_history = [
#     {"role": "user", "content": "What is Artificial Intelligence?"}
# ]
# response = chat("gemma2:2b", chat_history)
# print(response)