from opencode import OpenCodeChatModel


llm = OpenCodeChatModel()

response = llm.invoke(
    "¿Quién es Ibai Llanos? Responde en una frase."
)

print(response.content)